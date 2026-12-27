--!strict
-- 58A Gyroscope (gravité) : lueurs violettes, halo du trou noir tourné vers le joueur, départ du tir.
-- Le même module sert à la version normale et à l'améliorée (mêmes pièces).
-- Côté client seulement : ni dégâts, ni RemoteEvent.
--
--   local Gyroscope = require(chemin["58A-gyroscope"])
--   local effet = Gyroscope.creer(modele)       -- lueurs éteintes
--   effet:repos()                               -- lueurs allumées, halo face au joueur
--   effet:tirer()                               -- un tir
--   effet:arreter()                             -- coupe les effets de tir en cours, garde les lueurs
--   effet:detruire()                            -- retire tout
--
-- L'aspect du tir n'a jamais été montré à l'utilisateur : À VALIDER.

-- Identifiants des images de effets/textures/ ("rbxassetid://...").
local TEXTURES: { [string]: string } = {
	lueur = "", -- lueur.png
	anneau = "", -- anneau.png
	spirale = "", -- spirale.png
	etincelle = "", -- etincelle.png
}
local PLANCHES: { [string]: boolean } = {}
local SECOURS: { [string]: string } = {
	lueur = "rbxasset://textures/particles/explosion01_implosion_main.dds",
	anneau = "rbxasset://textures/particles/explosion01_shockwave_main.dds",
	spirale = "rbxasset://textures/particles/explosion01_shockwave_main.dds",
	etincelle = "rbxasset://textures/particles/explosion01_implosion_main.dds",
}

-- ===== BLOC COMMUN (le même dans 54B, 54C, 55C, 57B et 58A) =====

local RunService = game:GetService("RunService")

type Cles = { { number } }
type Couleurs = { { any } }
type Ancre = { piece: string, centre: Vector3, taille: Vector3 }
type OptionsCommunes = {
	echelle: number?, -- studs par unité Blender ; sans valeur : mesurée sur la pièce de référence
	densite: number?, -- 1 = complet ; 0.5 conseillé sur mobile
	correction: CFrame?, -- sans pièce « Racine » seulement : si l'import a tourné les pièces
	manuel: boolean?, -- true : pas de connexion, appeler soi-même effet:avancer(dt)
}
type Mobile = { piece: BasePart, mouvement: CFrame, poser: (mouvement: CFrame) -> () }

-- Montage.luau donne à chaque liaison le nom de sa pièce : on ne garde que les vraies pièces.
local function trouverPiece(modele: Instance, nom: string): BasePart?
	for _, x in modele:GetDescendants() do
		if x.Name == nom and x:IsA("BasePart") then
			return x
		end
	end
	return nil
end

-- Couleur de Blender (linéaire) vers Color3 (sRGB).
local function teinte(r: number, g: number, b: number): Color3
	local function c(v: number): number
		return if v <= 0.0031308 then v * 12.92 else 1.055 * v ^ (1 / 2.4) - 0.055
	end
	return Color3.new(c(r), c(g), c(b))
end

local function suite(cles: Cles, facteur: number?): NumberSequence
	local f = facteur or 1
	local points: { NumberSequenceKeypoint } = {}
	for _, c in cles do
		table.insert(points, NumberSequenceKeypoint.new(c[1], c[2] * f, (c[3] or 0) * f))
	end
	return NumberSequence.new(points)
end

local function couleurs(cles: Couleurs): ColorSequence
	local points: { ColorSequenceKeypoint } = {}
	for _, c in cles do
		table.insert(points, ColorSequenceKeypoint.new(c[1], c[2]))
	end
	return ColorSequence.new(points)
end

-- Valeur d'une courbe {{position, valeur}, ...} à la position u.
local function courbe(cles: Cles, u: number): number
	if u <= cles[1][1] then
		return cles[1][2]
	end
	for i = 2, #cles do
		local a, b = cles[i - 1], cles[i]
		if u <= b[1] then
			return a[2] + (b[2] - a[2]) * (u - a[1]) / (b[1] - a[1])
		end
	end
	return cles[#cles][2]
end

-- Tout ce qu'un effet crée passe par ici : fermer() rend l'arme comme avant.
local function ouvrirChantier(modele: Instance, ancre: Ancre, options: OptionsCommunes)
	if RunService:IsRunning() and not RunService:IsClient() then
		error("Effets d'arme : à lancer côté client seulement")
	end
	local trouvee = trouverPiece(modele, ancre.piece)
	if trouvee == nil then
		error("Effets d'arme : pièce de référence absente : " .. ancre.piece)
	end
	local reference = trouvee :: BasePart
	local echelle = options.echelle or reference.Size.Magnitude / ancre.taille.Magnitude
	local densite = options.densite or 1
	-- « Racine » (posée par Montage.luau) donne le repère, même si l'import a tourné les pièces.
	local racine = modele:FindFirstChild("Racine", true)
	local base = reference
	local correction = options.correction or CFrame.identity
	if racine and racine:IsA("BasePart") then
		base = racine :: BasePart
		correction = CFrame.identity
	end
	local origine = (base.CFrame * correction):PointToObjectSpace(reference.Position)

	local vivant = true
	local emises = 0
	local attentes: { { reste: number, faire: () -> () } } = {}
	local instances: { Instance } = {}
	local retours: { () -> () } = {}
	local taches: { [string]: (dt: number) -> boolean } = {}
	local liaison: RBXScriptConnection? = nil
	local surveillance: RBXScriptConnection? = nil

	-- Repère de l'arme : X = droite, Y = haut, -Z = bouche.
	local function monde(): CFrame
		return base.CFrame * correction
	end
	local function direction(x: number, y: number, z: number): Vector3
		return Vector3.new(-y, z, -x)
	end
	local function point(x: number, y: number, z: number): Vector3
		local c = ancre.centre
		return origine + direction(x - c.X, y - c.Y, z - c.Z) * echelle
	end

	local function garder(objet: Instance): ()
		table.insert(instances, objet)
	end

	-- Attache dont l'avant (-Z) regarde `avant` (direction Blender).
	local function attache(nom: string, position: Vector3, avant: Vector3?): Attachment
		local d = if avant then direction(avant.X, avant.Y, avant.Z).Unit else Vector3.new(0, 0, -1)
		local haut = if math.abs(d.Y) > 0.99 then Vector3.xAxis else Vector3.yAxis
		local a = Instance.new("Attachment")
		a.Name = nom
		a.CFrame = correction * CFrame.lookAt(position, position + d, haut)
		a.Parent = base
		garder(a)
		return a
	end

	local function regler(objet: Instance, props: { [string]: any }): ()
		local o = objet :: any
		for nom, valeur in props do
			o[nom] = valeur
		end
	end

	-- Particules éteintes à la création. Sans identifiant : image fournie avec Roblox.
	local function particules(parent: Attachment, nom: string, cle: string, props: { [string]: any }): ParticleEmitter
		local e = Instance.new("ParticleEmitter")
		e.Name = nom
		e.Enabled = false
		e.LightInfluence = 0
		e.EmissionDirection = Enum.NormalId.Front
		local id = TEXTURES[cle] or ""
		if id ~= "" then
			e.Texture = id
			if PLANCHES[cle] then
				e.FlipbookLayout = Enum.ParticleFlipbookLayout.Grid4x4
				e.FlipbookMode = Enum.ParticleFlipbookMode.OneShot
			end
		else
			e.Texture = SECOURS[cle] or "rbxasset://textures/particles/explosion01_implosion_main.dds"
		end
		regler(e, props)
		e.Rate *= densite
		e.Parent = parent
		return e
	end

	local function emettre(e: ParticleEmitter, nombre: number): ()
		local n = math.max(1, math.round(nombre * densite))
		emises += n
		e:Emit(n)
	end

	-- Bande lumineuse entre deux attaches. Sans identifiant : bande unie, toujours correcte.
	local function faisceau(a0: Attachment, a1: Attachment, nom: string, cle: string, props: { [string]: any }): Beam
		local b = Instance.new("Beam")
		b.Name = nom
		b.Enabled = false
		b.Attachment0 = a0
		b.Attachment1 = a1
		b.FaceCamera = true
		b.LightInfluence = 0
		b.TextureMode = Enum.TextureMode.Stretch
		b.Texture = TEXTURES[cle] or ""
		regler(b, props)
		b.Parent = a0
		return b
	end

	local function lumiere(parent: Attachment, nom: string, couleur: Color3, force: number, portee: number): PointLight
		local l = Instance.new("PointLight")
		l.Name = nom
		l.Color = couleur
		l.Brightness = force
		l.Range = portee * echelle
		l.Shadows = false
		l.Enabled = false
		l.Parent = parent
		return l
	end

	local function dormir(): ()
		local l = liaison
		if l then
			l:Disconnect()
		end
		liaison = nil
	end

	local function avancer(dt: number): ()
		for i = #attentes, 1, -1 do
			local a = attentes[i]
			a.reste -= dt
			if a.reste <= 0 then
				table.remove(attentes, i)
				a.faire()
			end
		end
		local actifs = 0
		for cle, f in table.clone(taches) do
			if f(dt) then
				actifs += 1
			elseif taches[cle] == f then
				taches[cle] = nil
			end
		end
		if actifs == 0 and next(taches) == nil then
			dormir()
		end
	end

	-- particules : émises d'un coup depuis le début ; continues : présentes en moyenne avec les débits en cours.
	local function compter(): { beams: number, lumieres: number, emetteurs: number, particules: number, continues: number }
		local r = { beams = 0, lumieres = 0, emetteurs = 0, particules = emises, continues = 0 }
		for _, objet in instances do
			for _, d in objet:GetDescendants() do
				if d:IsA("Beam") then
					r.beams += 1
				elseif d:IsA("Light") then
					r.lumieres += 1
				elseif d:IsA("ParticleEmitter") then
					r.emetteurs += 1
					if d.Enabled then
						r.continues += d.Rate * (d.Lifetime.Min + d.Lifetime.Max) / 2
					end
				end
			end
		end
		return r
	end

	-- Une seule connexion pour toutes les animations ; elle se coupe quand plus rien ne bouge.
	-- La fonction rend true tant qu'elle veut continuer.
	local function animer(nom: string, pas: (dt: number) -> boolean): ()
		if not vivant then
			return
		end
		taches[nom] = pas
		if liaison == nil and not options.manuel then
			liaison = RunService.PreSimulation:Connect(avancer)
		end
	end

	local function apres(delai: number, f: () -> ()): ()
		if options.manuel then
			table.insert(attentes, { reste = delai, faire = f })
			return
		end
		task.delay(delai, function()
			if vivant then
				f()
			end
		end)
	end

	-- Prépare une pièce mobile. poser(m) la place à m x sa position de repos, dans le repère de l'arme.
	-- Utilise le Motor6D du montage s'il existe, en crée un sinon ; une pièce ancrée est déplacée directement.
	local function articuler(nom: string, parent: Mobile?): Mobile?
		local p = trouverPiece(modele, nom)
		if p == nil then
			warn("Effets d'arme : pièce mobile absente : " .. nom)
			return nil
		end
		local piece = p :: BasePart
		local repos = monde():Inverse() * piece.CFrame
		local mobile: Mobile = { piece = piece, mouvement = CFrame.identity, poser = function(_: CFrame) end }
		if piece.Anchored then
			mobile.poser = function(m: CFrame)
				mobile.mouvement = m
				piece.CFrame = monde() * m * repos
			end
			table.insert(retours, function()
				mobile.poser(CFrame.identity)
			end)
		else
			local moteur: Motor6D? = nil
			for _, j in modele:GetDescendants() do
				if j:IsA("Motor6D") and j.Part1 == piece then
					moteur = j
				end
			end
			if moteur == nil then
				for _, j in piece:GetJoints() do
					if j:IsA("WeldConstraint") and j.Enabled then
						local soudure = j :: WeldConstraint
						soudure.Enabled = false
						table.insert(retours, function()
							soudure.Enabled = true
						end)
					end
				end
				local neuf = Instance.new("Motor6D")
				neuf.Name = "Effet_" .. nom
				neuf.Part0 = base
				neuf.Part1 = piece
				neuf.C0 = base.CFrame:Inverse() * piece.CFrame
				neuf.Parent = base
				garder(neuf)
				moteur = neuf
			end
			local m6 = moteur :: Motor6D
			local support = m6.Part0 :: BasePart
			local joint = monde():Inverse() * support.CFrame * m6.C0
			local suit = parent ~= nil and parent.piece == support
			mobile.poser = function(m: CFrame)
				mobile.mouvement = m
				local entraine = if suit and parent then parent.mouvement:Inverse() * m else m
				m6.Transform = joint:Inverse() * entraine * joint
			end
			table.insert(retours, function()
				m6.Transform = CFrame.identity -- directement : une pièce portée ne dépend pas de l'ordre
			end)
		end
		return mobile
	end

	-- Rotation d'angle `radians` autour d'un axe passant par `pivot` (repère de l'arme, en studs).
	local function pivoter(pivot: Vector3, axe: Vector3, radians: number): CFrame
		return CFrame.new(pivot) * CFrame.fromAxisAngle(axe, radians) * CFrame.new(-pivot)
	end

	local function fermer(): ()
		if not vivant then
			return
		end
		vivant = false
		dormir()
		table.clear(taches)
		local s = surveillance
		if s then
			s:Disconnect()
		end
		for i = #retours, 1, -1 do
			retours[i]()
		end
		for _, objet in instances do
			objet:Destroy()
		end
		table.clear(retours)
		table.clear(instances)
	end
	surveillance = modele.Destroying:Connect(fermer)
	task.defer(function() -- après creer() : tous les effets existent
		local vues: { [string]: boolean } = {}
		local liste: { Instance } = {}
		for _, objet in instances do
			for _, d in objet:GetDescendants() do
				if (d:IsA("Beam") or d:IsA("ParticleEmitter")) and d.Texture ~= "" and not vues[d.Texture] then
					vues[d.Texture] = true
					table.insert(liste, d)
				end
			end
		end
		if #liste > 0 then
			game:GetService("ContentProvider"):PreloadAsync(liste)
		end
	end)

	return {
		base = base,
		echelle = echelle,
		correction = correction,
		monde = monde,
		direction = direction,
		point = point,
		garder = garder,
		attache = attache,
		particules = particules,
		emettre = emettre,
		faisceau = faisceau,
		lumiere = lumiere,
		animer = animer,
		apres = apres,
		avancer = avancer,
		compter = compter,
		articuler = articuler,
		pivoter = pivoter,
		fermer = fermer,
		vivant = function(): boolean
			return vivant
		end,
		retour = function(f: () -> ())
			table.insert(retours, f)
		end,
	}
end

-- ===== FIN DU BLOC COMMUN =====

export type Options = OptionsCommunes & {
	-- PROPOSÉ, PAS VALIDÉ par l'utilisateur : tout est à false par défaut.
	anneaux: boolean?, -- les deux anneaux tournent, plus vite au tir
	disque: boolean?, -- le disque de matière et les débris tournent
	courant: boolean?, -- la matière tourne dans le tube
	bagues: boolean?, -- les bagues de cuivre tournent en sens inverse au tir
	detente: boolean?, -- la détente recule
	charge: boolean?, -- 0,35 s de matière aspirée avant le départ
	bille: boolean?, -- petite bille noire cerclée de violet, pour l'image seulement
	porteeBille: number?, -- en studs (60 par défaut)
	-- Réglages de lumière, pas des idées :
	forceTube: number?, -- lampe du tube (1,2 par défaut) ; plus faible sur l'améliorée, dont le cuivre rosit
	forceLampesTrou: number?, -- deux lampes du trou noir, si l'arme n'a pas la sienne (1,6 par défaut)
	forceVoyant: number?, -- lampes rouges des voyants (0,5 par défaut) ; 0 : aucune
}
export type Effet = {
	repos: (self: Effet) -> (),
	tirer: (self: Effet) -> (),
	arreter: (self: Effet) -> (),
	eteindre: (self: Effet) -> (),
	avancer: (self: Effet, dt: number) -> (),
	compter: (self: Effet) -> any,
	detruire: (self: Effet) -> (),
}

local ANCRE: Ancre = { piece = "Jante", centre = Vector3.new(2.75, 0, 0.10), taille = Vector3.new(0.48, 2.64, 2.64) }
local NORMALE_HALO = Vector3.new(0.40, -0.89, 0.18) -- coeurs.py, VC : le halo a été modelé face à cette direction
local NORMALE_BOUCHE = Vector3.new(0.50, -0.85, 0.17) -- bouches.py : même chose pour le halo de la bouche
local AXE_ANNEAU_INT = Vector3.new(0.81, 0.58, 0)
local NORMALE_DISQUE = Vector3.new(0.2042, -0.3523, 0.9133) -- inclinaison du disque : coeurs.py, rot = (0,36 ; 0,22 ; 0)

local VIOLET = teinte(0.35, 0.12, 1)
local VIOLET_HALO = teinte(0.62, 0.35, 1)
local VIOLET_SOMBRE = teinte(0.10, 0.02, 0.45)
local PRESQUE_BLANC = teinte(0.80, 0.68, 1)
local VITESSE_BILLE = 45 -- studs par seconde

local Gyroscope = {}

function Gyroscope.creer(modele: Instance, reglages: Options?): Effet
	local options: Options = reglages or {}
	local ch = ouvrirChantier(modele, ANCRE, options)
	local s = ch.echelle
	local C = ch.point(2.75, 0, 0.10)
	local B = ch.point(7.40, 0, 0.05)
	local AVANT = ch.direction(1, 0, 0)

	-- 1. Halo toujours face au joueur (demandé par la fiche de l'arme) ----
	local normaleTrou = ch.direction(NORMALE_HALO.X, NORMALE_HALO.Y, NORMALE_HALO.Z).Unit
	local normaleBouche = ch.direction(NORMALE_BOUCHE.X, NORMALE_BOUCHE.Y, NORMALE_BOUCHE.Z).Unit
	local function faceCamera(piece: Mobile?, centre: Vector3, n0: Vector3): ()
		local camera = workspace.CurrentCamera
		if piece == nil or camera == nil then
			return
		end
		local v = ch.monde():PointToObjectSpace(camera.CFrame.Position) - centre
		if v.Magnitude < 1e-3 then
			return
		end
		local vers = v.Unit
		if vers:Dot(n0) < 0 then
			vers = -vers -- un anneau est le même des deux côtés : on prend le plus petit angle
		end
		local axe = n0:Cross(vers)
		if axe.Magnitude < 1e-4 then
			piece.poser(CFrame.identity)
		else
			piece.poser(ch.pivoter(centre, axe.Unit, math.acos(math.clamp(n0:Dot(vers), -1, 1))))
		end
	end
	local halo = ch.articuler("Halo")
	local haloBouche = ch.articuler("Bouche_Halo")

	-- 2. Lueurs du modèle -------------------------------------------------
	local lampes: { { lampe: PointLight, force: number } } = {}
	local function lampe(nom: string, p: Vector3, force: number, portee: number): ()
		table.insert(lampes, { lampe = ch.lumiere(ch.attache(nom, p), nom, VIOLET, force, portee), force = force })
	end
	local lampeTrou: PointLight? = nil
	local trou = ch.base:FindFirstChild("TrouNoir")
	local posee = trou and trou:FindFirstChildOfClass("PointLight")
	local forceTrou = 0
	if posee then
		lampeTrou = posee
		forceTrou = posee.Brightness
		ch.retour(function()
			posee.Brightness = forceTrou
		end)
	else
		lampe("Lueur_Trou_D", ch.point(2.80, -0.32, 0.28), options.forceLampesTrou or 1.6, 3)
		lampe("Lueur_Trou_G", ch.point(2.75, 0.30, -0.10), options.forceLampesTrou or 1.6, 3)
	end
	lampe("Lueur_Tube", ch.point(4.95, 0, 0.05), options.forceTube or 1.2, 3)
	local voyants: { PointLight } = {} -- fixes : elles ne suivent pas le tir
	local forceVoyant = options.forceVoyant or 0.5
	if forceVoyant > 0 then
		for nom, y in { Lueur_Voyant_D = -0.52, Lueur_Voyant_G = 0.52 } do
			table.insert(voyants, ch.lumiere(ch.attache(nom, ch.point(1.27, y, -0.42)), nom, Color3.fromRGB(255, 60, 35), forceVoyant, 1.1))
		end
	end
	local flash = ch.lumiere(ch.attache("Lueur_Tir", B), "Lueur_Tir", VIOLET, 0, 14)

	-- 3. Départ du tir : À VALIDER ----------------------------------------
	local sortie = ch.attache("Sortie", B)
	local fixe = { LockedToPart = true, Speed = NumberRange.new(0.01), LightEmission = 1 }
	local function couche(nom: string, cle: string, props: { [string]: any }): ParticleEmitter
		local p: { [string]: any } = table.clone(fixe)
		for cleProp, valeur in props do
			p[cleProp] = valeur
		end
		return ch.particules(sortie, nom, cle, p)
	end
	-- Matière aspirée vers la bouche (option charge).
	local aspire = couche("Aspire", "spirale", {
		Color = couleurs({ { 0, VIOLET_SOMBRE }, { 1, VIOLET_HALO } }), Brightness = 3, Lifetime = NumberRange.new(0.32),
		Orientation = Enum.ParticleOrientation.VelocityPerpendicular, RotSpeed = NumberRange.new(700, 900), Rotation = NumberRange.new(0, 360),
		Size = suite({ { 0, 2.4 }, { 1, 0.1 } }, s), Transparency = suite({ { 0, 1 }, { 0.3, 0.3 }, { 1, 0 } }),
	})
	local eclair = couche("Eclair", "lueur", {
		Color = couleurs({ { 0, VIOLET_HALO }, { 1, VIOLET } }), Brightness = 2, Lifetime = NumberRange.new(0.08), ZOffset = 0.2 * s,
		Size = suite({ { 0, 1.2 }, { 0.3, 1.6 }, { 1, 0 } }, s), Transparency = suite({ { 0, 0.1 }, { 1, 0.5 } }),
	})
	local onde = couche("Onde", "anneau", {
		Color = couleurs({ { 0, PRESQUE_BLANC }, { 0.4, VIOLET_HALO }, { 1, VIOLET } }), Brightness = 4, Lifetime = NumberRange.new(0.28),
		Orientation = Enum.ParticleOrientation.VelocityPerpendicular,
		Size = suite({ { 0, 0.4 }, { 0.4, 2.6 }, { 1, 3.4 } }, s), Transparency = suite({ { 0, 0 }, { 0.5, 0.3 }, { 1, 1 } }),
	})
	-- Un cœur sombre devant l'éclair : le noir fait lire le violet.
	local noir = couche("Coeur_Noir", "lueur", {
		Color = ColorSequence.new(Color3.new(0, 0, 0)), LightEmission = 0, Lifetime = NumberRange.new(0.2), ZOffset = 0.3 * s,
		Size = suite({ { 0, 0.2 }, { 0.3, 0.9 }, { 1, 0 } }, s), Transparency = suite({ { 0, 0 }, { 1, 0.2 } }),
	})
	local filets = ch.particules(sortie, "Filets", "etincelle", {
		Color = couleurs({ { 0, PRESQUE_BLANC }, { 1, VIOLET } }), LightEmission = 1, Brightness = 2.5, Lifetime = NumberRange.new(0.12, 0.26),
		Speed = NumberRange.new(10 * s, 26 * s), Drag = 6, SpreadAngle = Vector2.new(24, 24), Orientation = Enum.ParticleOrientation.VelocityParallel,
		Rotation = NumberRange.new(-90), Squash = NumberSequence.new(if TEXTURES.etincelle ~= "" then 0 else 2.5),
		Size = suite({ { 0, 0.5, 0.2 }, { 1, 0 } }, s), Transparency = suite({ { 0, 0 }, { 1, 0.6 } }),
	})

	-- 4. PROPOSÉ, pas validé : pièces qui tournent ------------------------
	local anneauExt: Mobile? = nil
	local anneauInt: Mobile? = nil
	if options.anneaux then
		anneauExt = ch.articuler("Anneau_Ext")
		anneauInt = ch.articuler("Anneau_Int", anneauExt)
	end
	local disque = if options.disque then ch.articuler("Disque") else nil
	local debris = if options.disque then ch.articuler("Debris") else nil
	local courants: { { mobile: Mobile, pivot: Vector3, sens: number } } = {}
	local function tournant(nom: string, x: number, z: number, sens: number): ()
		local m = ch.articuler(nom)
		if m then
			table.insert(courants, { mobile = m, pivot = ch.point(x, 0, z), sens = sens })
		end
	end
	if options.courant then
		tournant("Courant_Entree", 3.31, 0.10, 1)
		for i = 1, 5 do
			tournant("Courant_" .. i, if i <= 3 then 4.96 else 6.68, 0.05, 1 + 0.25 * (i % 3))
		end
	end
	local bague1 = if options.bagues then ch.articuler("Bague_1") else nil
	local bague2 = if options.bagues then ch.articuler("Bague_2") else nil
	local detente = if options.detente then ch.articuler("Detente") else nil
	local axeInt = ch.direction(AXE_ANNEAU_INT.X, AXE_ANNEAU_INT.Y, AXE_ANNEAU_INT.Z).Unit
	local axeDisque = ch.direction(NORMALE_DISQUE.X, NORMALE_DISQUE.Y, NORMALE_DISQUE.Z).Unit

	-- 5. Conduite ---------------------------------------------------------
	local allume = false
	local elan = 0 -- 1 juste après un tir, puis retombe à 0
	local horloge = 0
	local angles = { ext = 0, int = 0, disque = 0, courant = 0, bague = 0 }
	local numeroTir = 0

	local function appliquerLampes(): ()
		for _, l in lampes do
			l.lampe.Enabled = allume
			l.lampe.Brightness = l.force * (1 + 1.5 * elan)
		end
		if lampeTrou then
			lampeTrou.Brightness = forceTrou * (1 + 0.8 * elan)
		end
		for _, l in voyants do
			l.Enabled = allume
		end
		flash.Brightness = 7 * elan
		flash.Enabled = elan > 0.01
	end

	local function tourner(dt: number): ()
		local vite = 1 + 7 * elan
		angles.ext += dt * 0.5 * vite
		angles.int += dt * 0.8 * vite
		angles.disque += dt * 1.6 * vite
		angles.courant += dt * 1.8 * vite
		angles.bague += dt * 9 * elan
		if anneauExt then
			local m = ch.pivoter(C, Vector3.yAxis, angles.ext)
			anneauExt.poser(m)
			if anneauInt then
				anneauInt.poser(m * ch.pivoter(C, axeInt, angles.int)) -- son axe est porté par l'anneau extérieur
			end
		end
		if disque then
			disque.poser(ch.pivoter(C, axeDisque, angles.disque))
		end
		if debris then
			debris.poser(ch.pivoter(C, axeDisque, angles.disque * 0.5))
		end
		for _, c in courants do
			c.mobile.poser(ch.pivoter(c.pivot, AVANT, angles.courant * c.sens))
		end
		if bague1 then
			bague1.poser(ch.pivoter(ch.point(6.55, 0, 0.05), AVANT, angles.bague))
		end
		if bague2 then
			bague2.poser(ch.pivoter(ch.point(6.92, 0, 0.05), AVANT, -angles.bague))
		end
		if detente then
			detente.poser(ch.pivoter(ch.point(3.02, 0, -1.34), Vector3.xAxis, math.rad(-12) * math.min(1, elan * 2)))
		end
	end

	local function pas(dt: number): boolean
		horloge += dt
		if elan > 0 then
			elan = math.max(0, elan - dt / 0.45)
			appliquerLampes()
		end
		if allume then
			faceCamera(halo, C, normaleTrou)
			faceCamera(haloBouche, B, normaleBouche)
		end
		tourner(dt)
		return allume or elan > 0
	end

	-- Bille noire : copie des pièces de la bouche. Image seulement, la touche se décide ailleurs.
	local billes: { Instance } = {}
	local function lancerBille(): ()
		local boule = trouverPiece(modele, "Bouche_Noire")
		if boule == nil then
			return
		end
		local depart = ch.monde() * CFrame.new(B)
		local copie = (boule :: BasePart):Clone()
		for _, enfant in copie:GetChildren() do
			if not enfant:IsA("SurfaceAppearance") then
				enfant:Destroy()
			end
		end
		copie.Name = "Bille"
		copie.Anchored = true
		copie.CanCollide = false
		copie.CanQuery = false
		copie.CanTouch = false
		copie.CastShadow = false
		copie.Size *= 3
		copie.CFrame = depart
		local attache = Instance.new("Attachment")
		attache.Parent = copie
		local cercle = ch.particules(attache, "Cercle", "anneau", {
			Color = ColorSequence.new(VIOLET_HALO), LightEmission = 1, Brightness = 4, Rate = 20, Lifetime = NumberRange.new(0.12),
			Speed = NumberRange.new(0.01), LockedToPart = true, Size = NumberSequence.new(0.62 * s), Transparency = suite({ { 0, 0.5 }, { 0.5, 0 }, { 1, 0.5 } }),
		})
		cercle.Enabled = true
		ch.lumiere(attache, "Lueur", VIOLET, 3, 8).Enabled = true
		copie.Parent = workspace
		table.insert(billes, copie)
		local parcours = 0
		local portee = options.porteeBille or 60
		local taille = copie.Size
		ch.animer("bille" .. numeroTir, function(dt: number): boolean
			if copie.Parent == nil then
				return false
			end
			parcours += dt * VITESSE_BILLE
			copie.CFrame = depart * CFrame.new(0, 0, -math.min(parcours, portee))
			local reste = 1 - math.clamp((parcours - portee) / (0.2 * VITESSE_BILLE), 0, 1)
			copie.Size = taille * math.max(0.05, reste) -- arrivée : elle se referme
			if reste <= 0 then
				local i = table.find(billes, copie)
				if i then
					table.remove(billes, i)
				end
				copie:Destroy()
				return false
			end
			return true
		end)
	end
	local function retirerBilles(): ()
		for _, b in billes do
			b:Destroy()
		end
		table.clear(billes)
	end
	ch.retour(retirerBilles)

	local function partir(): ()
		elan = 1
		ch.emettre(eclair, 1)
		ch.emettre(onde, 1)
		ch.emettre(noir, 1)
		ch.emettre(filets, 14)
		appliquerLampes()
		if options.bille then
			lancerBille()
		end
		ch.animer("gyroscope", pas)
	end

	local effet = {} :: Effet
	function effet:repos(): ()
		if not ch.vivant() then
			return
		end
		allume = true
		appliquerLampes()
		ch.animer("gyroscope", pas)
	end
	function effet:tirer(): ()
		if not ch.vivant() then
			return
		end
		effet:repos()
		numeroTir += 1
		if options.charge then
			local ce = numeroTir
			ch.emettre(aspire, 2)
			ch.apres(0.35, function()
				if ce == numeroTir then
					partir()
				end
			end)
		else
			partir()
		end
	end
	function effet:arreter(): ()
		numeroTir += 1 -- annule une charge en cours
		if not ch.vivant() then
			return
		end
		elan = 0
		appliquerLampes()
		for _, e in { aspire, eclair, onde, noir, filets } do
			e:Clear()
		end
		retirerBilles()
	end
	function effet:eteindre(): ()
		if ch.vivant() then
			effet:arreter()
			allume = false
			appliquerLampes()
		end
	end
	function effet:avancer(dt: number): ()
		ch.avancer(dt)
	end
	function effet:compter(): any
		return ch.compter()
	end
	function effet:detruire(): ()
		ch.fermer()
	end
	return effet
end

return Gyroscope
