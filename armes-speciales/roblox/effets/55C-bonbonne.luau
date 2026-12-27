--!strict
-- 55C Bonbonne (acide), la sarbacane à la vipère : venin au repos, souffle, fléchette, flaque d'acide.
-- Côté client seulement : ni dégâts, ni munitions, ni RemoteEvent. Rien ici ne décide d'une touche.
--
--   local Bonbonne = require(chemin["55C-bonbonne"])
--   local effet = Bonbonne.creer(modele)        -- lueurs éteintes
--   effet:repos()                               -- lueur de la gueule, écailles qui respirent, gouttes rares
--   effet:tirer()                               -- un souffle, sans projectile
--   effet:tirer(cible, normale)                 -- en plus : la fléchette vole jusqu'à `cible`, puis impact()
--   effet:impact(position, normale)             -- éclat et flaque seuls, si le jeu gère son propre projectile
--   effet:recharger()                           -- les 16 fléchettes reviennent ; recharger(5) : cinq seulement
--   effet:arreter()                             -- coupe les effets de tir, retire flaques et fléchettes en vol
--   effet:detruire()                            -- retire tout
--
-- Seule la lampe de la gueule vient du modèle validé. Tout le reste est À VALIDER : jamais montré en image.

-- À VALIDER, effet par effet : mettre false ici l'éteint partout ; creer(modele, { brume = false }) pour une seule arme.
local ACTIF = {
	pulsation = false, -- repos : les écailles du tube et la gueule respirent
	gouttes = false, -- repos : une goutte de venin tombe de temps en temps
	souffle = false, -- tir : la lumière court de l'embouchure à la gueule
	fleches = false, -- tir : une fléchette disparaît du chargeur
	chargeur = false, -- tir : le chargeur tourne d'un cran
	brume = false, -- tir : petite brume verte à la gueule
	vol = false, -- tir avec cible : la fléchette vole
	eclats = false, -- impact : la fléchette éclate
	flaque = false, -- impact : flaque d'acide au sol
	machoire = false, -- tir : sursaut de la mâchoire du bas (facultatif dans la fiche de l'arme)
}

-- Identifiants des images de effets/textures/ ("rbxassetid://...").
local TEXTURES: { [string]: string } = {
	vapeur = "", -- vapeur.flipbook.png
	eclat_1 = "", -- eclat_1.png
	eclat_2 = "", -- eclat_2.png
	goutte = "", -- venin_goutte.png
}
local PLANCHES: { [string]: boolean } = { vapeur = true }
local SECOURS: { [string]: string } = {
	vapeur = "rbxasset://textures/particles/smoke_main.dds",
	eclat_1 = "rbxasset://textures/particles/sparkles_main.dds",
	eclat_2 = "rbxasset://textures/particles/sparkles_main.dds",
	goutte = "rbxasset://textures/particles/explosion01_implosion_main.dds",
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
	-- À VALIDER : sans valeur, c'est la table ACTIF en haut du fichier qui décide.
	pulsation: boolean?,
	gouttes: boolean?,
	souffle: boolean?,
	fleches: boolean?,
	chargeur: boolean?,
	brume: boolean?,
	vol: boolean?,
	eclats: boolean?,
	flaque: boolean?,
	machoire: boolean?,
	tailleFlaque: number?, -- largeur en studs, environ (2 par défaut)
	ignorer: { Instance }?, -- ce que la recherche du sol traverse : dossier des zombies, personnages
}
export type Effet = {
	repos: (self: Effet) -> (),
	tirer: (self: Effet, cible: Vector3?, normale: Vector3?) -> (),
	impact: (self: Effet, position: Vector3, normale: Vector3?) -> (),
	recharger: (self: Effet, nombre: number?) -> (),
	arreter: (self: Effet) -> (),
	eteindre: (self: Effet) -> (),
	avancer: (self: Effet, dt: number) -> (),
	compter: (self: Effet) -> any,
	detruire: (self: Effet) -> (),
}

-- Cotes relevées dans arme.py (unités Blender) ---------------------------
local ANCRE: Ancre = { piece = "Tube", centre = Vector3.new(2.70, 0, 0), taille = Vector3.new(0.23, 0.23, 4.40) }
local CHARGEUR = Vector3.new(5.20, 0, 0) -- pivot XC de recette.py
local MACHOIRE = Vector3.new(5.75, 0, 0.02) -- pivot XM
local GOUTTES = { Vector3.new(6.235, 0, -0.76), Vector3.new(6.165, 0.095, -0.59), Vector3.new(6.055, -0.135, -0.55) }
local NOMBRE = 16
local CRAN = 2 * math.pi / NOMBRE -- 22,5°
local INCLINAISON = 0.108 -- PF : les fléchettes s'ouvrent vers l'avant
local DEPART = 4 -- Fleche_04, tout en haut du chargeur : c'est toujours là que part la fléchette

-- Réglages choisis, à juger dans Studio ----------------------------------
local DUREE_SOUFFLE = 0.10 -- s entre l'appel et le départ ; trop long, le tir paraîtrait en retard
local DUREE_CRAN = 0.15
local DUREE_RETOUR = 0.035 -- s entre deux fléchettes qui reviennent
local PERIODE = 3.2 -- s, respiration des écailles
local VITESSE_VOL = 90 -- studs/s, pour l'image seulement
local MAX_VOLS = 6
local MAX_FLAQUES = 5
local DUREE_FLAQUE = 4 -- s, apparition et disparition comprises
local HAUTEUR_FLAQUE = 0.04
local DISTANCE_SOL = 10 -- studs sous l'impact ; plus loin, pas de flaque

local VERT_LAMPE = teinte(0.30, 1, 0.06) -- lampe « lueur »
local VERT_ECAILLES = teinte(0.24, 0.85, 0.03)
local VERT_ACIDE = teinte(0.30, 0.78, 0.04) -- TEINTE['C']
local VERT_SOMBRE = teinte(0.06, 0.20, 0.02)
local VERT_PALE = teinte(0.62, 0.92, 0.40)

-- Regarde de a vers b, même à la verticale.
local function viser(a: Vector3, b: Vector3): CFrame
	local haut = if math.abs((b - a).Unit.Y) > 0.99 then Vector3.xAxis else Vector3.yAxis
	return CFrame.lookAt(a, b, haut)
end

local Bonbonne = {}

function Bonbonne.creer(modele: Instance, reglages: Options?): Effet
	local options: Options = reglages or {}
	local function veut(nom: string): boolean
		local choix = (options :: any)[nom]
		if choix == nil then
			return (ACTIF :: any)[nom] == true
		end
		return choix == true
	end
	local ch = ouvrirChantier(modele, ANCRE, options)
	local s = ch.echelle
	local hasard = Random.new()

	-- Place d'un point d'attache de Montage.luau ; sans lui, la cote du modèle.
	local function place(nom: string, x: number, y: number, z: number): Vector3
		local a = ch.base:FindFirstChild(nom)
		return if a and a:IsA("Attachment") then a.Position else ch.point(x, y, z)
	end
	local SORTIE = place("Bouche", 6.2, 0, 0)
	local GUEULE = place("Lueur", 6.08, 0, -0.01)
	local SOUFFLE = place("Souffle", 0, 0, 0)

	-- 1. Repos ------------------------------------------------------------
	local lueur = ch.lumiere(ch.attache("Lueur_Gueule", GUEULE), "Lueur_Gueule", VERT_LAMPE, 1.2, 1.8)
	lueur.Shadows = true
	-- Le masque des écailles est dans l'image du tube : on ne touche qu'à sa force.
	local ecailles: SurfaceAppearance? = nil
	local tube = trouverPiece(modele, ANCRE.piece)
	if tube then
		ecailles = tube:FindFirstChildOfClass("SurfaceAppearance")
	end
	local forceRepos = if ecailles then ecailles.EmissiveStrength else 0
	if ecailles then
		local e = ecailles
		ch.retour(function()
			e.EmissiveStrength = forceRepos
		end)
	end
	local gouttes: { ParticleEmitter } = {}
	if veut("gouttes") then
		for i, g in GOUTTES do
			gouttes[i] = ch.particules(ch.attache("Goutte_" .. i, ch.point(g.X, g.Y, g.Z), Vector3.new(0, 0, -1)), "Goutte", "goutte", {
				Color = ColorSequence.new(VERT_ACIDE), LightEmission = 0.3, LightInfluence = 0.2, Brightness = 1.5,
				Lifetime = NumberRange.new(0.7), Speed = NumberRange.new(0.05 * s), Acceleration = Vector3.new(0, -9 * s, 0),
				Size = suite({ { 0, 0.02 }, { 0.15, 0.075 }, { 1, 0.065 } }, s), Transparency = suite({ { 0, 0 }, { 0.85, 0 }, { 1, 1 } }),
			})
		end
	end

	-- 2. Tir --------------------------------------------------------------
	-- Bande verte ajoutée à la couleur du tube, un peu devant lui ; le serpent, plus épais, la cache.
	local bande: Beam? = nil
	local course: PointLight? = nil
	local rail = ch.attache("Souffle_Effet", SOUFFLE)
	if veut("souffle") then
		bande = ch.faisceau(ch.attache("Tube_Debut", ch.point(0.5, 0, 0)), ch.attache("Tube_Fin", ch.point(4.9, 0, 0)), "Souffle", "souffle", {
			Color = ColorSequence.new(VERT_ECAILLES), LightEmission = 1, Brightness = 2, Width0 = 0.23 * s, Width1 = 0.23 * s,
			ZOffset = 0.13 * s, Segments = 20, Transparency = NumberSequence.new(1),
		})
		course = ch.lumiere(rail, "Lueur_Souffle", VERT_LAMPE, 3, 1.6)
	end
	local sortie = ch.attache("Sortie_Effet", SORTIE)
	local brume: ParticleEmitter? = nil
	local postillons: ParticleEmitter? = nil
	if veut("brume") then
		brume = ch.particules(sortie, "Brume", "vapeur", {
			Color = couleurs({ { 0, VERT_PALE }, { 0.35, VERT_ACIDE }, { 1, VERT_SOMBRE } }), LightEmission = 0.15, LightInfluence = 0.5, Brightness = 1.2,
			Lifetime = NumberRange.new(0.35, 0.7), Speed = NumberRange.new(2 * s, 9 * s), Drag = 5, SpreadAngle = Vector2.new(10, 10),
			Rotation = NumberRange.new(0, 360), RotSpeed = NumberRange.new(-40, 40), Acceleration = Vector3.new(0, -0.6 * s, 0),
			Size = suite({ { 0, 0.18 }, { 0.3, 0.6, 0.1 }, { 1, 1.1, 0.2 } }, s), Transparency = suite({ { 0, 0.45 }, { 0.4, 0.65 }, { 1, 1 } }),
		})
		postillons = ch.particules(sortie, "Postillons", "goutte", {
			Color = ColorSequence.new(VERT_ACIDE), LightEmission = 0.3, LightInfluence = 0.2, Brightness = 1.5,
			Lifetime = NumberRange.new(0.25, 0.45), Speed = NumberRange.new(5 * s, 13 * s), Drag = 1, SpreadAngle = Vector2.new(9, 9),
			Acceleration = Vector3.new(0, -14 * s, 0), Size = suite({ { 0, 0.07, 0.03 }, { 1, 0.02 } }, s), Transparency = NumberSequence.new(0), Orientation = Enum.ParticleOrientation.VelocityParallel, Squash = NumberSequence.new(-0.9),
		})
	end

	-- 3. Chargeur et fléchettes -------------------------------------------
	type Fleche = { piece: BasePart, transparence: number, tete: CFrame }
	local fleches: { [number]: Fleche } = {}
	local tournants: { Mobile } = {}
	local cache = veut("fleches")
	local tourne = veut("chargeur")
	local pivotChargeur = ch.point(CHARGEUR.X, CHARGEUR.Y, CHARGEUR.Z)
	local AVANT = ch.direction(1, 0, 0)
	if cache or tourne or veut("vol") then
		for i = 1, NOMBRE do
			local piece = trouverPiece(modele, string.format("Fleche_%02d", i))
			if piece then
				local a = CRAN * (i - 0.5)
				local axe = ch.direction(math.cos(INCLINAISON), math.sin(INCLINAISON) * math.cos(a), math.sin(INCLINAISON) * math.sin(a))
				local repos = ch.monde():Inverse() * piece.CFrame
				fleches[i] = {
					piece = piece,
					transparence = piece.Transparency,
					tete = CFrame.lookAt(Vector3.zero, axe):Inverse() * repos.Rotation, -- la pièce, aiguille vers -Z
				}
			else
				warn("Effets d'arme : fléchette absente : " .. i)
			end
		end
	end
	if cache then
		ch.retour(function()
			for _, f in fleches do
				f.piece.Transparency = f.transparence
			end
		end)
	end
	if tourne then
		local noms = { "Chargeur" }
		for i in fleches do
			table.insert(noms, string.format("Fleche_%02d", i))
		end
		for _, nom in noms do
			local m = ch.articuler(nom)
			if m then
				table.insert(tournants, m)
			end
		end
	end
	local machoire = if veut("machoire") then ch.articuler("Machoire") else nil
	local pivotMachoire = ch.point(MACHOIRE.X, MACHOIRE.Y, MACHOIRE.Z)

	local cran = 0 -- crans demandés depuis le début
	local position = 0 -- crans déjà tournés à l'écran
	local reste = NOMBRE -- fléchettes que le chargeur doit montrer
	local montrees = NOMBRE -- fléchettes montrées pour l'instant
	-- La première est toujours celle du haut, les suivantes arrivent dans l'ordre.
	local function montrerFleches(): ()
		if not cache then
			return
		end
		for i, f in fleches do
			local visible = (i - DEPART - cran) % NOMBRE < montrees
			f.piece.Transparency = if visible then f.transparence else 1
		end
	end
	local function placerChargeur(): ()
		local m = ch.pivoter(pivotChargeur, AVANT, -CRAN * position)
		for _, t in tournants do
			t.poser(m)
		end
	end

	-- 4. Ce qui reste dans le monde : tout dans un dossier, retiré avec l'arme --
	local dossier = Instance.new("Folder")
	dossier.Name = "Bonbonne_Effets"
	dossier.Parent = workspace
	ch.garder(dossier)
	local function inerte(p: BasePart): ()
		p.Anchored = true
		p.CanCollide = false
		p.CanQuery = false
		p.CanTouch = false
		p.CastShadow = false
	end

	-- Deux supports qui se relaient : deux impacts dans la même image gardent chacun leur place.
	type Support = { piece: Part, emetteurs: { { e: ParticleEmitter, nombre: number } }, lampe: PointLight, force: number }
	local supports: { Support } = {}
	local prochainSupport = 1
	if veut("eclats") then
		for i = 1, 2 do
			local p = Instance.new("Part")
			p.Name = "Impact_" .. i
			p.Size = Vector3.new(0.05, 0.05, 0.05)
			p.Transparency = 1
			inerte(p)
			local a = Instance.new("Attachment")
			a.Parent = p
			local emetteurs: { { e: ParticleEmitter, nombre: number } } = {}
			for k = 1, 2 do
				table.insert(emetteurs, { nombre = 4, e = ch.particules(a, "Verre_" .. k, "eclat_" .. k, {
					Color = couleurs({ { 0, VERT_PALE }, { 1, VERT_ACIDE } }), LightEmission = 0.2, LightInfluence = 0.4, Brightness = 1.5,
					Lifetime = NumberRange.new(0.3, 0.55), Speed = NumberRange.new(5, 14), Drag = 1.5, SpreadAngle = Vector2.new(55, 55),
					Acceleration = Vector3.new(0, -26, 0), Rotation = NumberRange.new(0, 360), RotSpeed = NumberRange.new(-500, 500),
					Size = suite({ { 0, 0.16, 0.06 }, { 0.8, 0.14, 0.06 }, { 1, 0 } }), Transparency = NumberSequence.new(0),
				}) })
			end
			table.insert(emetteurs, { nombre = 9, e = ch.particules(a, "Venin", "goutte", {
				Color = ColorSequence.new(VERT_ACIDE), LightEmission = 0.3, LightInfluence = 0.2, Brightness = 1.5,
				Lifetime = NumberRange.new(0.3, 0.6), Speed = NumberRange.new(4, 11), Drag = 1, SpreadAngle = Vector2.new(65, 65),
				Acceleration = Vector3.new(0, -26, 0), Size = suite({ { 0, 0.18, 0.07 }, { 1, 0.05 } }), Transparency = NumberSequence.new(0), Orientation = Enum.ParticleOrientation.VelocityParallel, Squash = NumberSequence.new(-0.9),
			}) })
			table.insert(emetteurs, { nombre = 4, e = ch.particules(a, "Brume", "vapeur", {
				Color = couleurs({ { 0, VERT_ACIDE }, { 1, VERT_SOMBRE } }), LightEmission = 0.1, LightInfluence = 0.6, Brightness = 1.2,
				Lifetime = NumberRange.new(0.5, 0.9), Speed = NumberRange.new(0.8, 2.5), Drag = 3, SpreadAngle = Vector2.new(50, 50),
				Rotation = NumberRange.new(0, 360), RotSpeed = NumberRange.new(-30, 30),
				Size = suite({ { 0, 0.4 }, { 1, 1.5, 0.3 } }), Transparency = suite({ { 0, 0.5 }, { 0.4, 0.7 }, { 1, 1 } }),
			}) })
			supports[i] = { piece = p, emetteurs = emetteurs, lampe = ch.lumiere(a, "Lueur", VERT_LAMPE, 0, 6 / s), force = 0 }
			p.Parent = dossier
		end
	end

	-- Flaque : un disque et quatre lobes opaques de la même couleur, sans image. Elle rétrécit au lieu de pâlir.
	type Lobe = { piece: Part, d: number, y: number, z: number, h: number }
	type Flaque = { lobes: { Lobe }, repere: CFrame, age: number, taille: number, lampe: PointLight, fumee: ParticleEmitter }
	local flaques: { Flaque } = {}
	local diametre = (options.tailleFlaque or 2) / 1.25 -- les lobes dépassent d'un quart
	local function etalerFlaque(f: Flaque): ()
		local grandit = math.min(1, f.age / 0.25)
		local fond = math.clamp((DUREE_FLAQUE - f.age) / 1.2, 0, 1)
		local t = math.max(0.02, (1 - (1 - grandit) ^ 2) * fond)
		if t == f.taille then
			return
		end
		f.taille = t
		for _, l in f.lobes do
			local d = l.d * diametre * t
			l.piece.Size = Vector3.new(l.h, d, d) -- l'axe d'un cylindre est X
			l.piece.CFrame = f.repere * CFrame.new(l.h / 2, l.y * diametre * t, l.z * diametre * t)
		end
		f.lampe.Brightness = 0.8 * t
	end
	local function retirerFlaque(i: number): ()
		local f = table.remove(flaques, i)
		if f then
			for _, l in f.lobes do
				l.piece:Destroy()
			end
		end
	end
	local function poserFlaque(p: Vector3, n: Vector3): ()
		if #flaques >= MAX_FLAQUES then
			retirerFlaque(1) -- la plus vieille
		end
		local cote = if math.abs(n.X) < 0.9 then Vector3.xAxis else Vector3.zAxis
		local lobes: { Lobe } = {}
		local debut = hasard:NextNumber(0, 2 * math.pi)
		for i = 0, 4 do
			local piece = Instance.new("Part")
			piece.Name = "Flaque"
			piece.Shape = Enum.PartType.Cylinder
			piece.Material = Enum.Material.SmoothPlastic
			piece.Color = VERT_ACIDE
			piece.Reflectance = 0.08
			inerte(piece)
			local a = debut + i * math.pi / 2 + hasard:NextNumber(-0.4, 0.4)
			local r = if i == 0 then 0 else hasard:NextNumber(0.28, 0.44)
			lobes[i + 1] = {
				piece = piece,
				d = if i == 0 then 0.72 else hasard:NextNumber(0.24, 0.46),
				y = r * math.cos(a),
				z = r * math.sin(a),
				h = HAUTEUR_FLAQUE * (1 - 0.1 * i), -- hauteurs différentes : les faces ne se superposent pas
			}
		end
		local att = Instance.new("Attachment")
		att.Position = Vector3.new(0.35, 0, 0)
		att.Parent = lobes[1].piece
		local fumee = ch.particules(att, "Fumee", "vapeur", {
			EmissionDirection = Enum.NormalId.Right, -- axe X : vers le haut de la flaque
			Color = couleurs({ { 0, VERT_ACIDE }, { 1, VERT_SOMBRE } }), LightInfluence = 0.6, Rate = 3,
			Lifetime = NumberRange.new(0.7, 1.1), Speed = NumberRange.new(0.5, 1), SpreadAngle = Vector2.new(25, 25),
			Rotation = NumberRange.new(0, 360), RotSpeed = NumberRange.new(-25, 25),
			Size = suite({ { 0, 0.3 }, { 1, 0.9, 0.2 } }), Transparency = suite({ { 0, 1 }, { 0.25, 0.75 }, { 1, 1 } }),
		})
		fumee.Enabled = true
		local lampe = ch.lumiere(att, "Lueur", VERT_LAMPE, 0, 3.5 / s)
		lampe.Enabled = true
		local f: Flaque = { lobes = lobes, repere = CFrame.fromMatrix(p, n, n:Cross(cote).Unit), age = 0, taille = -1, lampe = lampe, fumee = fumee }
		etalerFlaque(f)
		for _, l in lobes do
			l.piece.Parent = dossier
		end
		table.insert(flaques, f)
	end
	-- Impact sur un sol : flaque sur place. Ailleurs (mur, zombie) : on cherche le sol dessous.
	local function chercherSol(p: Vector3, n: Vector3): ()
		if n.Y > 0.7 then
			poserFlaque(p, n)
			return
		end
		local filtre: { Instance } = { modele, dossier }
		for _, x in options.ignorer or {} do
			table.insert(filtre, x)
		end
		local params = RaycastParams.new()
		params.FilterType = Enum.RaycastFilterType.Exclude
		params.FilterDescendantsInstances = filtre
		local touche = workspace:Raycast(p + n * 0.2, Vector3.new(0, -DISTANCE_SOL, 0), params)
		if touche and touche.Normal.Y > 0.7 then
			poserFlaque(touche.Position, touche.Normal)
		end
	end

	-- 5. Conduite ---------------------------------------------------------
	type Vol = { copie: BasePart, tete: CFrame, depart: Vector3, cible: Vector3, normale: Vector3?, parcours: number }
	local vols: { Vol } = {}
	local allume = false
	local horloge = 0
	local prochainReglage = 0
	local prochaineGoutte = 0
	local souffle = 1 -- 0 : à l'embouchure ; 1 : sorti
	local elan = 0 -- 1 au départ de la fléchette, puis retombe
	local attente: { cible: Vector3?, normale: Vector3? }? = nil
	local minuteRetour = 0
	local pulse = veut("pulsation")

	local function impact(p: Vector3, normale: Vector3?): ()
		local n = if normale and normale.Magnitude > 1e-3 then normale.Unit else Vector3.yAxis
		if #supports > 0 then
			local sup = supports[prochainSupport]
			prochainSupport = prochainSupport % #supports + 1
			sup.piece.CFrame = viser(p + n * 0.05, p + n)
			for _, x in sup.emetteurs do
				ch.emettre(x.e, x.nombre)
			end
			sup.force = 1
			sup.lampe.Enabled = true
		end
		if veut("flaque") then
			chercherSol(p, n)
		end
	end

	local function arriver(i: number): ()
		local v = table.remove(vols, i)
		if v then
			v.copie:Destroy()
			local trajet = v.cible - v.depart
			impact(v.cible, v.normale or -trajet)
		end
	end
	local function lancer(cible: Vector3, normale: Vector3?, numero: number): ()
		local depart = ch.monde() * SORTIE
		local f = fleches[numero]
		if not veut("vol") or f == nil or (cible - depart).Magnitude < 1 then
			impact(cible, normale or depart - cible)
			return
		end
		if #vols >= MAX_VOLS then
			arriver(1)
		end
		local copie = f.piece:Clone()
		for _, enfant in copie:GetChildren() do
			if not enfant:IsA("SurfaceAppearance") then
				enfant:Destroy()
			end
		end
		copie.Name = "Flechette"
		copie.Transparency = f.transparence
		inerte(copie)
		copie.CFrame = viser(depart, cible) * f.tete
		copie.Parent = dossier
		table.insert(vols, { copie = copie, tete = f.tete, depart = depart, cible = cible, normale = normale, parcours = 0 })
	end

	-- La fléchette quitte la gueule.
	local function partir(): ()
		local tir = attente
		attente = nil
		souffle = 1
		elan = 1
		if brume then
			ch.emettre(brume, 7)
		end
		if postillons then
			ch.emettre(postillons, 5)
		end
		local numero = (DEPART + cran - 1) % NOMBRE + 1
		cran += 1
		reste = math.max(0, reste - 1)
		montrees = reste
		montrerFleches()
		if tir and tir.cible then
			lancer(tir.cible, tir.normale, numero)
		end
	end

	-- u va de 0 (embouchure) à 1 (gueule).
	local function eclairerTube(u: number): ()
		local actif = u < 1
		if course then
			course.Enabled = actif
			rail.Position = SOUFFLE:Lerp(GUEULE, u)
		end
		if bande then
			bande.Enabled = actif
			if actif then
				local cles: Cles = {}
				for i = 0, 10 do
					local ecart = (i / 10 - (u * 1.2 - 0.1)) / 0.16
					table.insert(cles, { i / 10, 1 - 0.7 * math.exp(-ecart * ecart) })
				end
				bande.Transparency = suite(cles)
			end
		end
	end

	local function regler(): ()
		local onde = if pulse and allume then math.sin(horloge * 2 * math.pi / PERIODE) else 0
		lueur.Enabled = allume
		lueur.Brightness = 1.2 * (1 + 0.15 * onde) + 4 * elan * elan
		if ecailles then
			ecailles.EmissiveStrength = forceRepos * (1 + 0.2 * onde + 0.6 * elan)
		end
	end

	local function pas(dt: number): boolean
		horloge += dt
		-- tir
		if attente then
			souffle = math.min(1, souffle + dt / DUREE_SOUFFLE)
			eclairerTube(souffle)
			if souffle >= 1 then
				partir()
			end
		end
		local vif = elan > 0
		if vif then
			elan = math.max(0, elan - dt / 0.3)
			if machoire then
				machoire.poser(ch.pivoter(pivotMachoire, ch.direction(0, 1, 0), math.rad(7) * math.sin(math.pi * elan)))
			end
		end
		if vif or (allume and horloge >= prochainReglage) then
			prochainReglage = horloge + 0.05 -- 20 fois par seconde suffisent
			regler()
		end
		if position < cran then
			local manque = cran - position
			position = math.min(cran, position + dt / DUREE_CRAN * math.max(1, manque))
			placerChargeur()
		end
		-- rechargement
		if montrees < reste then
			minuteRetour += dt
			local n = math.floor(minuteRetour / DUREE_RETOUR)
			if n > 0 then
				minuteRetour -= n * DUREE_RETOUR
				montrees = math.min(reste, montrees + n)
				montrerFleches()
			end
		end
		-- repos
		if allume and #gouttes > 0 and horloge >= prochaineGoutte then
			if prochaineGoutte > 0 then
				ch.emettre(gouttes[hasard:NextInteger(1, #gouttes)], 1)
			end
			prochaineGoutte = horloge + hasard:NextNumber(2.5, 6)
		end
		-- monde
		for i = #vols, 1, -1 do
			local v = vols[i]
			v.parcours += dt * VITESSE_VOL
			local distance = (v.cible - v.depart).Magnitude
			if v.parcours >= distance then
				arriver(i)
			else
				v.copie.CFrame = viser(v.depart, v.cible) * CFrame.new(0, 0, -v.parcours) * v.tete
			end
		end
		local lampes = false
		for _, sup in supports do
			if sup.force > 0 then
				sup.force = math.max(0, sup.force - dt / 0.25)
				sup.lampe.Brightness = 4 * sup.force * sup.force
				sup.lampe.Enabled = sup.force > 0
				lampes = true
			end
		end
		for i = #flaques, 1, -1 do
			local f = flaques[i]
			f.age += dt
			if f.age >= DUREE_FLAQUE then
				retirerFlaque(i)
			else
				if f.age > DUREE_FLAQUE - 1.2 then
					f.fumee.Enabled = false
				end
				etalerFlaque(f)
			end
		end
		return (allume and (pulse or #gouttes > 0)) or attente ~= nil or elan > 0 or position < cran or montrees < reste or lampes or #vols > 0 or #flaques > 0
	end

	local effet = {} :: Effet
	function effet:repos(): ()
		if not ch.vivant() then
			return
		end
		allume = true
		regler()
		if pulse or #gouttes > 0 then
			ch.animer("bonbonne", pas)
		end
	end
	function effet:tirer(cible: Vector3?, normale: Vector3?): ()
		if not ch.vivant() then
			return
		end
		effet:repos()
		if attente then
			partir() -- tir très rapide : le souffle d'avant finit tout de suite
		end
		attente = { cible = cible, normale = normale }
		souffle = 0
		if bande then
			eclairerTube(0)
		else
			partir() -- sans la lumière qui court, rien à attendre
		end
		ch.animer("bonbonne", pas)
	end
	function effet:impact(p: Vector3, normale: Vector3?): ()
		if not ch.vivant() then
			return
		end
		impact(p, normale)
		ch.animer("bonbonne", pas)
	end
	function effet:recharger(nombre: number?): ()
		if not ch.vivant() then
			return
		end
		reste = math.clamp(math.floor(nombre or NOMBRE), 0, NOMBRE)
		montrees = math.min(montrees, reste)
		minuteRetour = 0
		montrerFleches()
		ch.animer("bonbonne", pas)
	end
	function effet:arreter(): ()
		if not ch.vivant() then
			return
		end
		attente = nil
		souffle = 1
		elan = 0
		eclairerTube(1)
		regler()
		position = cran
		placerChargeur()
		montrees = reste
		montrerFleches()
		if machoire then
			machoire.poser(CFrame.identity)
		end
		if brume then
			brume:Clear()
		end
		if postillons then
			postillons:Clear()
		end
		for _, sup in supports do
			sup.force = 0
			sup.lampe.Enabled = false
			for _, x in sup.emetteurs do
				x.e:Clear()
			end
		end
		for _, v in vols do
			v.copie:Destroy()
		end
		table.clear(vols)
		for i = #flaques, 1, -1 do
			retirerFlaque(i)
		end
	end
	function effet:eteindre(): ()
		if ch.vivant() then
			effet:arreter()
			allume = false
			regler()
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

return Bonbonne
