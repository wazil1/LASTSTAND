--!strict
-- Monte une arme importee : matieres, transparence, reglages, points d'attache, articulations.
-- ModuleScript a lancer DANS L'EDITEUR (barre de commande ou extension) : Roblox interdit aux scripts du jeu de changer les images.
--   local M = require(game.ServerStorage.Import.Montage)
--   M.monter(workspace["58A-gyroscope"], require(game.ServerStorage.Import["58A-gyroscope"]), require(game.ServerStorage.Import.identifiants))
-- Peut etre relance : tout ce qu'il a cree est retrouve et mis a jour, jamais double.
-- Repere : arme centree sur Racine, X droite, Y haut, bouche vers -Z.

local MARQUE = "LS_Montage" -- attribut pose sur tout ce que ce script cree
local RACINE = "Racine"

type Vec = { number }
type Emission = { force: number, teinte: Vec, forceCompensee: number, teinteCompensee: Vec }
type Image = { empreinte: string, fichier: string }
type Atlas = { images: { [string]: Image }, emission: Emission? }
type Piece = {
	atlas: string,
	type: string, -- texture | alpha | verre | uni
	pivot: Vec,
	centre: Vec,
	taille: Vec,
	mobile: boolean,
	doubleFace: boolean,
	uni: { couleur: Vec, force: number, transparence: number }?,
	verre: { couleur: Vec, transparence: number }?,
}
export type Manifeste = {
	arme: string,
	dimensions: Vec,
	pieces: { [string]: Piece },
	attaches: { [string]: Vec },
	atlas: { [string]: Atlas },
}
export type Options = {
	echelle: number?, -- taille de l'arme, 1 = 1 unite Blender pour 1 stud
	emission: string?, -- "compensee" (defaut) : corrige la multiplication par la couleur ; "brute" : valeurs de Blender
	gainLumiere: number?, -- multiplie toutes les forces, a regler avec essai-lumiere.luau
	forceMax: number?, -- plafond de EmissiveStrength
	verre: Enum.Material?, -- SmoothPlastic par defaut : a travers Glass, les pieces transparentes se voient mal
	ombres: boolean?, -- true par defaut
	ancrer: boolean?, -- Racine ancree, true par defaut
}
export type Rapport = { pieces: number, mobiles: number, attaches: number, imagesPosees: number, imagesManquantes: { string }, avertissements: { string } }

local function v3(v: Vec): Vector3
	return Vector3.new(v[1], v[2], v[3])
end

local function rvb(v: Vec): Color3
	return Color3.fromRGB(v[1], v[2], v[3])
end

-- Mesure dans Studio le 27/12 : EmissiveTint est lu en LINEAIRE (128/255 donne le meme eclat que force 0,5). Aucune conversion.
local function deLineaire(v: Vec): Color3
	return Color3.new(math.clamp(v[1], 0, 1), math.clamp(v[2], 0, 1), math.clamp(v[3], 0, 1))
end

-- Les 24 facons de poser un objet droit sur ses axes. Aucun miroir.
local function rotations(): { CFrame }
	local axes = { Vector3.xAxis, -Vector3.xAxis, Vector3.yAxis, -Vector3.yAxis, Vector3.zAxis, -Vector3.zAxis }
	local liste: { CFrame } = {}
	for _, x in axes do
		for _, y in axes do
			if math.abs(x:Dot(y)) < 0.5 then
				table.insert(liste, CFrame.fromMatrix(Vector3.zero, x, y, x:Cross(y)))
			end
		end
	end
	return liste
end

-- Retrouve ou est l'arme, comment elle est tournee et a quelle taille, en comparant le centre des pieces au manifeste.
local function reperer(parts: { [string]: MeshPart }, m: Manifeste, ref: CFrame): (CFrame, number, number)
	local E: { Vector3 }, P: { Vector3 } = {}, {}
	local ec, pc = Vector3.zero, Vector3.zero
	for nom, part in parts do
		local e, p = v3(m.pieces[nom].centre), ref:PointToObjectSpace(part.Position)
		table.insert(E, e)
		table.insert(P, p)
		ec += e
		pc += p
	end
	ec /= #E
	pc /= #P
	local se, sp = 0, 0
	for i, e in E do
		se += (e - ec):Dot(e - ec)
		sp += (P[i] - pc):Dot(P[i] - pc)
	end
	local s = math.sqrt(sp / math.max(se, 1e-9))
	local meilleur, erreur = CFrame.identity, math.huge
	for _, r in rotations() do
		local somme = 0
		for i, e in E do
			local d = P[i] - pc - r * ((e - ec) * s)
			somme += d:Dot(d)
		end
		local err = math.sqrt(somme / #E) / (s * v3(m.dimensions).Magnitude)
		if err < erreur then
			meilleur, erreur = r, err
		end
	end
	return ref * CFrame.new(pc - meilleur * (ec * s)) * meilleur, s, erreur
end

-- Retrouve l'objet deja cree par ce script, ou le cree.
local function obtenir(parent: Instance, classe: string, nom: string): Instance
	for _, x in parent:GetChildren() do
		if x.Name == nom and x.ClassName == classe and x:GetAttribute(MARQUE) then
			return x
		end
	end
	local neuf = Instance.new(classe :: any) :: Instance
	neuf.Name = nom
	neuf:SetAttribute(MARQUE, true)
	neuf.Parent = parent
	return neuf
end

local function contenu(ids: { [string]: number }, atlas: Atlas, carte: string, manque: { [string]: boolean }): Content?
	local image = atlas.images[carte]
	if not image then
		return nil
	end
	local id = ids[image.empreinte]
	if not id or id == 0 then
		manque[image.fichier] = true
		return nil
	end
	return Content.fromAssetId(id)
end

local Montage = {}

function Montage.monter(modele: Model, manifeste: Manifeste, identifiants: { [string]: number }?, options: Options?): Rapport
	local m, ids, o = manifeste, identifiants or {}, options or {} :: Options
	local avert: { string } = {}
	local echelle = o.echelle or 1

	-- 1. les pieces
	local parts: { [string]: MeshPart } = {}
	for _, x in modele:GetDescendants() do
		if x:IsA("MeshPart") then
			if not m.pieces[x.Name] then
				table.insert(avert, "piece inconnue, laissee telle quelle : " .. x:GetFullName())
			elseif parts[x.Name] then
				error(`{m.arme} : deux pieces s'appellent {x.Name}. Un seul exemplaire de l'arme par modele.`)
			else
				parts[x.Name] = x
			end
		end
	end
	local absentes: { string } = {}
	for nom in m.pieces do
		if not parts[nom] then
			table.insert(absentes, nom)
		end
	end
	if #absentes > 0 then
		table.sort(absentes)
		error(`{m.arme} : pieces absentes du modele : {table.concat(absentes, ", ")}`)
	end

	-- 2. place, sens et taille. Rien n'est modifie si la forme ne correspond pas.
	local vieille = modele:FindFirstChild(RACINE)
	local connue = vieille ~= nil and vieille:IsA("BasePart") and vieille:GetAttribute(MARQUE) == true
	local ref = if connue then (vieille :: BasePart).CFrame else CFrame.identity
	local cadre, s, erreur = reperer(parts, m, ref)
	if erreur > 0.003 then -- une arme presque symetrique, retournee en miroir, ne s'ecarte que de 1 a 2 %
		error(`{m.arme} : la forme ne correspond pas au manifeste (ecart {math.round(erreur * 1000) / 10} %). Miroir, ou .fbx et manifeste de deux versions.`)
	end

	-- on defait nos anciennes liaisons avant de bouger quoi que ce soit
	for _, x in modele:GetDescendants() do
		if (x:IsA("Motor6D") or x:IsA("WeldConstraint")) and x:GetAttribute(MARQUE) then
			x:Destroy()
		end
	end
	if math.abs(s / echelle - 1) > 1e-3 then
		if not connue and echelle == 1 then
			table.insert(avert, `arrivee a l'echelle x{math.round(s * 1000) / 1000}, remise a 1. Regler « Scale Unit » sur Stud a l'import.`)
		end
		modele:ScaleTo(modele:GetScale() * echelle / s)
		cadre, s, erreur = reperer(parts, m, if connue then (vieille :: BasePart).CFrame else CFrame.identity)
	end

	-- 3. la racine invisible, au centre de l'arme
	local racine = obtenir(modele, "Part", RACINE) :: Part
	racine.Size = Vector3.new(0.2, 0.2, 0.2) * echelle
	racine.Transparency = 1
	racine.CFrame = cadre
	racine.PivotOffset = CFrame.identity
	racine.Anchored = o.ancrer ~= false
	racine.CanCollide = false
	racine.CanQuery = false
	racine.CanTouch = false
	racine.CastShadow = false
	modele.PrimaryPart = racine
	if not connue and cadre.Rotation ~= CFrame.identity then
		modele:PivotTo(CFrame.new(cadre.Position)) -- premiere fois : l'arme est remise droite, bouche vers -Z
	end
	cadre = racine.CFrame

	-- 4. chaque piece
	local manque: { [string]: boolean } = {}
	local pieces, mobiles, posees = 0, 0, 0
	for nom, p in m.pieces do
		local part = parts[nom]
		pieces += 1
		part.Anchored = false
		part.CanCollide = false
		part.CanQuery = false
		part.CanTouch = false
		part.Massless = true
		part.EnableFluidForces = false
		part.DoubleSided = p.doubleFace
		part.CastShadow = p.type == "texture" and o.ombres ~= false
		part.Reflectance = 0
		part.TextureContent = Content.none
		pcall(function()
			part.CollisionFidelity = Enum.CollisionFidelity.Box -- sans collision, autant garder la forme la moins chere
		end)

		local pivot = CFrame.new(v3(p.pivot) * echelle)
		local decalage = part.CFrame:ToObjectSpace(cadre * pivot)
		part.PivotOffset = decalage

		if p.type == "uni" and p.uni then
			part.Material = Enum.Material.Neon
			part.Color = rvb(p.uni.couleur)
			part.Transparency = p.uni.transparence
			part:SetAttribute("LS_Force", p.uni.force) -- Neon n'a pas de force : gardee pour les effets
		elseif p.type == "verre" and p.verre then
			part.Material = o.verre or Enum.Material.SmoothPlastic
			part.Color = rvb(p.verre.couleur)
			part.Transparency = p.verre.transparence
		else
			part.Material = Enum.Material.SmoothPlastic
			part.Color = Color3.new(1, 1, 1)
			part.Transparency = if p.type == "alpha" then 0.02 else 0 -- 0,02 : fondu doux (doc AlphaMode)
		end

		local atlas = m.atlas[p.atlas]
		if atlas and (p.type == "texture" or p.type == "alpha") then
			local sa = obtenir(part, "SurfaceAppearance", "Matiere") :: SurfaceAppearance
			sa.AlphaMode = if p.type == "alpha" then Enum.AlphaMode.Transparency else Enum.AlphaMode.Overlay
			sa.Color = Color3.new(1, 1, 1)
			local couleur, normale = contenu(ids, atlas, "couleur", manque), contenu(ids, atlas, "normale", manque)
			local rugosite, metal, lumiere = contenu(ids, atlas, "rugosite", manque), contenu(ids, atlas, "metal", manque), contenu(ids, atlas, "lumiere", manque)
			local ok, pourquoi = pcall(function()
				sa.ColorMapContent = couleur or Content.none
				sa.NormalMapContent = normale or Content.none
				sa.RoughnessMapContent = rugosite or Content.none
				sa.MetalnessMapContent = metal or Content.none
				sa.EmissiveMaskContent = lumiere or Content.none
			end)
			if not ok then
				error(`Images refusees : {pourquoi}. A lancer depuis la barre de commande de Studio, pas depuis un script du jeu.`)
			end
			for _, x in { couleur or false, normale or false, rugosite or false, metal or false, lumiere or false } do
				posees += if x then 1 else 0
			end
			local e = atlas.emission
			if e then
				local compensee = o.emission ~= "brute"
				local force = (if compensee then e.forceCompensee else e.force) * (o.gainLumiere or 1)
				sa.EmissiveStrength = math.min(force, o.forceMax or 60)
				sa.EmissiveTint = deLineaire(if compensee then e.teinteCompensee else e.teinte)
			end
			for _, x in part:GetChildren() do
				if x:IsA("SurfaceAppearance") and x ~= sa then
					table.insert(avert, `{nom} a une autre SurfaceAppearance ({x.Name}) : une seule compte, l'enlever a la main`)
				end
			end
		end

		-- 5. liaison : Motor6D pour ce qui bouge (animer Transform), soudure pour le reste
		if p.mobile then
			mobiles += 1
			local j = obtenir(racine, "Motor6D", nom) :: Motor6D
			j.C0 = pivot
			j.C1 = decalage
			j.Part0 = racine
			j.Part1 = part
		else
			local w = obtenir(racine, "WeldConstraint", nom) :: WeldConstraint
			w.Part0 = racine
			w.Part1 = part
		end
	end

	-- 6. points d'attache : ceux de l'importeur sont remplaces par les notres, poses sur Racine
	local attaches = 0
	for _, x in modele:GetDescendants() do
		if x:IsA("Attachment") then
			local nom = string.match(x.Name, "^(.+)_Att$")
			if nom and m.attaches[nom] and not x:GetAttribute(MARQUE) then
				x:Destroy()
			elseif x.Parent == racine and x:GetAttribute(MARQUE) and not m.attaches[x.Name] then
				table.insert(avert, `point d'attache {x.Name} absent du manifeste, laisse en place`)
			end
		end
	end
	for nom, p in m.attaches do
		attaches += 1
		local a = obtenir(racine, "Attachment", nom) :: Attachment
		a.CFrame = CFrame.new(v3(p) * echelle)
	end

	local manquantes: { string } = {}
	for fichier in manque do
		table.insert(manquantes, fichier)
	end
	table.sort(manquantes)
	print(`[Montage] {m.arme} : {pieces} pieces, {mobiles} mobiles, {attaches} points d'attache, {posees} images posees, {#manquantes} fichiers d'image sans numero`)
	for _, a in avert do
		warn("[Montage] " .. a)
	end
	return { pieces = pieces, mobiles = mobiles, attaches = attaches, imagesPosees = posees, imagesManquantes = manquantes, avertissements = avert }
end

-- Verifie une arme montee, sans rien changer. Rend la liste des ecarts (vide = tout va bien).
function Montage.verifier(modele: Model, manifeste: Manifeste): { string }
	local ecarts: { string } = {}
	local racine = modele:FindFirstChild(RACINE)
	if not (racine and racine:IsA("BasePart")) then
		return { "pas de Racine : arme pas encore montee" }
	end
	local s = racine.Size.X / 0.2
	local function verifie(vrai: boolean, texte: string)
		if not vrai then
			table.insert(ecarts, texte)
		end
	end
	local vues: { [string]: number } = {}
	for _, x in modele:GetDescendants() do
		if x:IsA("MeshPart") and manifeste.pieces[x.Name] then
			vues[x.Name] = (vues[x.Name] or 0) + 1
			local p = manifeste.pieces[x.Name]
			verifie((racine.CFrame:PointToObjectSpace(x.Position) - v3(p.centre) * s).Magnitude < 0.02 * s, x.Name .. " : mal placee")
			local t, u = x.Size, v3(p.taille) * s
			-- la piece peut garder d'autres axes : on compare les trois mesures triees
			local a, b = { t.X, t.Y, t.Z }, { u.X, u.Y, u.Z }
			table.sort(a)
			table.sort(b)
			verifie(math.abs(a[1] - b[1]) + math.abs(a[2] - b[2]) + math.abs(a[3] - b[3]) < 0.03 * s, x.Name .. " : mauvaise taille")
			local liens = 0
			for _, c in racine:GetChildren() do
				if (c:IsA("Motor6D") or c:IsA("WeldConstraint")) and c.Name == x.Name then
					liens += 1
				end
			end
			verifie(liens == 1, `{x.Name} : {liens} liaison au lieu de 1`)
			local n = 0
			for _, c in x:GetChildren() do
				n += if c:IsA("SurfaceAppearance") then 1 else 0
			end
			local attendu = if p.type == "texture" or p.type == "alpha" then 1 else 0
			verifie(n == attendu, `{x.Name} : {n} SurfaceAppearance au lieu de {attendu}`)
		end
	end
	for nom in manifeste.pieces do
		verifie(vues[nom] == 1, `{nom} : {vues[nom] or 0} exemplaire`)
	end
	for nom, p in manifeste.attaches do
		local n = 0
		for _, a in racine:GetChildren() do
			if a:IsA("Attachment") and a.Name == nom then
				n += 1
				verifie((a.Position - v3(p) * s).Magnitude < 0.01 * s, nom .. " : point d'attache deplace")
			end
		end
		verifie(n == 1, `{nom} : {n} point d'attache`)
	end
	return ecarts
end

return Montage
