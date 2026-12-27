--!strict
-- 54C Azote (azote liquide) : lueurs du réservoir, du canon et de la pointe, jet des trois buses au tir.
-- Côté client seulement : ni dégâts, ni RemoteEvent.
--
--   local Azote = require(chemin["54C-azote"])
--   local effet = Azote.creer(modele)           -- lueurs éteintes
--   effet:repos()                               -- lueurs allumées, comme sur les images
--   effet:tirer()                               -- un jet des trois buses
--   effet:munitions(0.4)                        -- option munitions : la lueur du réservoir suit le chargeur
--   effet:arreter()                             -- coupe les effets de tir en cours, garde les lueurs
--   effet:detruire()                            -- retire tout
--
-- L'aspect du tir n'a jamais été montré à l'utilisateur : À VALIDER.

-- Identifiants des images de effets/textures/ ("rbxassetid://...").
local TEXTURES: { [string]: string } = {
	vapeur = "", -- vapeur.flipbook.png
	flash_givre = "", -- flash_givre.png
	lueur = "", -- lueur.png
	eclat_1 = "", -- eclat_1.png
}
local PLANCHES: { [string]: boolean } = { vapeur = true }
local SECOURS: { [string]: string } = {
	vapeur = "rbxasset://textures/particles/smoke_main.dds",
	flash_givre = "rbxasset://textures/particles/sparkles_main.dds",
	lueur = "rbxasset://textures/particles/explosion01_implosion_main.dds",
	eclat_1 = "rbxasset://textures/particles/sparkles_main.dds",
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
	vapeur: boolean?, -- vapeur froide qui coule des spires et des glaçons après le tir
	munitions: boolean?, -- la lueur du réservoir baisse avec les munitions
	mecanique: boolean?, -- vilebrequin et pistons tournent au tir puis ralentissent
	detente: boolean?, -- la détente recule
}
export type Effet = {
	repos: (self: Effet) -> (),
	tirer: (self: Effet) -> (),
	munitions: (self: Effet, part: number) -> (), -- 0 à 1
	arreter: (self: Effet) -> (),
	eteindre: (self: Effet) -> (),
	avancer: (self: Effet, dt: number) -> (),
	compter: (self: Effet) -> any,
	detruire: (self: Effet) -> (),
}

local ANCRE: Ancre = { piece = "Verre_Canon", centre = Vector3.new(4.825, 0, 0.10), taille = Vector3.new(0.37, 0.364, 2.15) }
local BUSES = { Vector3.new(6.80, -0.23, 0.17), Vector3.new(6.80, 0.05, -0.13), Vector3.new(6.80, 0.18, 0.26) }
local BLEU_AZOTE = teinte(0.05, 0.42, 1)
local BLEU_FROID = teinte(0.25, 0.65, 1)
local BLANC_GIVRE = teinte(0.80, 0.93, 1)
local GRIS_GIVRE = teinte(0.50, 0.68, 0.82)
local LUEUR_RESERVOIR = 1.4
local COURSE_PISTON = 0.05 -- unités Blender ; valeur choisie, à régler dans Studio

local Azote = {}

function Azote.creer(modele: Instance, reglages: Options?): Effet
	local options: Options = reglages or {}
	local ch = ouvrirChantier(modele, ANCRE, options)
	local s = ch.echelle

	-- 1. Lueurs du modèle -------------------------------------------------
	local reservoir = ch.lumiere(ch.attache("Lueur_Reservoir", ch.point(1.39, 0, 0.72)), "Lueur_Reservoir", BLEU_AZOTE, LUEUR_RESERVOIR, 3)
	local tube = ch.lumiere(ch.attache("Lueur_Canon", ch.point(4.825, 0, -0.35)), "Lueur_Canon", BLEU_AZOTE, 1.2, 2.6)
	local pointe = ch.lumiere(ch.attache("Lueur_Pointe", ch.point(6.95, 0, 0.10)), "Lueur_Pointe", BLEU_AZOTE, 1, 2.4)

	-- 2. Tir : À VALIDER --------------------------------------------------
	type Buse = { jet: ParticleEmitter, eclats: ParticleEmitter }
	local buses: { Buse } = {}
	for i, b in BUSES do
		local a = ch.attache("Buse_" .. i .. "_Effet", ch.point(b.X, b.Y, b.Z))
		buses[i] = {
			-- Jet serré et rapide, qui gonfle puis s'arrête : liquide qui se change en vapeur.
			jet = ch.particules(a, "Jet", "vapeur", {
				Color = couleurs({ { 0, BLANC_GIVRE }, { 0.5, BLANC_GIVRE }, { 1, GRIS_GIVRE } }), LightEmission = 0.2, LightInfluence = 0.45, Brightness = 1.5,
				Lifetime = NumberRange.new(0.4, 0.8), Speed = NumberRange.new(16 * s, 44 * s), Drag = 5, SpreadAngle = Vector2.new(4, 4),
				Acceleration = Vector3.new(0, -2 * s, 0), Rotation = NumberRange.new(0, 360), RotSpeed = NumberRange.new(-50, 50),
				Size = suite({ { 0, 0.2 }, { 0.3, 1.1, 0.2 }, { 1, 2.3, 0.4 } }, s), Transparency = suite({ { 0, 0.15 }, { 0.4, 0.5 }, { 1, 1 } }),
			}),
			eclats = ch.particules(a, "Eclats", "eclat_1", {
				Color = couleurs({ { 0, BLANC_GIVRE }, { 1, BLEU_FROID } }), LightEmission = 0.3, LightInfluence = 0.3, Brightness = 2,
				Lifetime = NumberRange.new(0.3, 0.55), Speed = NumberRange.new(26 * s, 50 * s), Drag = 1.5, SpreadAngle = Vector2.new(7, 7),
				Acceleration = Vector3.new(0, -18 * s, 0), Orientation = Enum.ParticleOrientation.VelocityParallel, Rotation = NumberRange.new(-90),
				Size = suite({ { 0, 0.34, 0.12 }, { 0.8, 0.3, 0.12 }, { 1, 0 } }, s), Transparency = NumberSequence.new(0),
			}),
		}
	end
	local tete = ch.attache("Tete_Effet", ch.point(7.0, 0, 0.10))
	local flash = ch.particules(tete, "Flash", "flash_givre", {
		Color = ColorSequence.new(BLANC_GIVRE), LightEmission = 1, Brightness = 7, Lifetime = NumberRange.new(0.06, 0.09), LockedToPart = true,
		Speed = NumberRange.new(0.01), Rotation = NumberRange.new(0, 360), ZOffset = 0.2 * s,
		Size = suite({ { 0, 1 }, { 0.3, 2 }, { 1, 2.2 } }, s), Transparency = suite({ { 0, 0.1 }, { 0.4, 0.2 }, { 1, 1 } }),
	})
	-- Lueur bleue le long de la pointe de glace.
	local eclatPointe = ch.particules(tete, "Lueur_Glace", "lueur", {
		Color = ColorSequence.new(BLEU_AZOTE), LightEmission = 1, Brightness = 2.5, Lifetime = NumberRange.new(0.3), LockedToPart = true,
		Speed = NumberRange.new(0.01), Size = suite({ { 0, 2.4 }, { 1, 1.6 } }, s), Transparency = suite({ { 0, 0.3 }, { 1, 1 } }),
	})

	-- 3. PROPOSÉ, pas validé : vapeur et mécanique ------------------------
	local fuites: { ParticleEmitter } = {}
	if options.vapeur then
		for i, p in { Vector3.new(4.30, 0, -0.25), Vector3.new(5.40, 0, -0.35), Vector3.new(6.55, 0, -0.10) } do
			fuites[i] = ch.particules(ch.attache("Vapeur_" .. i, ch.point(p.X, p.Y, p.Z), Vector3.new(0, 0, -1)), "Vapeur", "vapeur", {
				Color = ColorSequence.new(BLANC_GIVRE), LightInfluence = 0.6, Rate = 6, Lifetime = NumberRange.new(0.9, 1.5), Speed = NumberRange.new(0.4 * s, 1 * s),
				SpreadAngle = Vector2.new(30, 30), Acceleration = Vector3.new(0, -1.2 * s, 0), Rotation = NumberRange.new(0, 360), RotSpeed = NumberRange.new(-25, 25),
				Size = suite({ { 0, 0.35 }, { 1, 1.1, 0.2 } }, s), Transparency = suite({ { 0, 1 }, { 0.25, 0.62 }, { 1, 1 } }),
			})
		end
	end
	local vilebrequin: Mobile? = nil
	local pistonArriere: Mobile? = nil
	local pistonAvant: Mobile? = nil
	if options.mecanique then
		vilebrequin = ch.articuler("Vilebrequin")
		pistonArriere = ch.articuler("Piston_Arriere")
		pistonAvant = ch.articuler("Piston_Avant")
	end
	local detente = if options.detente then ch.articuler("Detente") else nil
	local pivotVolant = ch.point(2.96, 0, 0.075)
	local pivotDetente = ch.point(3.17, 0, -0.42)
	local versArriere = ch.direction(-0.8, 0, 0.6)
	local versAvant = ch.direction(0.8, 0, 0.6)

	-- 4. Conduite ---------------------------------------------------------
	local allume = false
	local numeroTir = 0
	local temps = 10
	local vitesse = 0
	local angle = 0
	local plein = 1

	local function appliquerLueurs(): ()
		reservoir.Enabled = allume
		tube.Enabled = allume
		pointe.Enabled = allume
		reservoir.Brightness = LUEUR_RESERVOIR * (0.15 + 0.85 * plein)
	end

	local function pas(dt: number): boolean
		temps += dt
		local f = math.max(0, 1 - temps / 0.35)
		pointe.Brightness = 1 + 6 * f * f
		pointe.Range = (2.4 + 12 * f) * s
		if detente then
			detente.poser(ch.pivoter(pivotDetente, Vector3.xAxis, math.rad(-12) * math.max(0, 1 - temps / 0.2)))
		end
		if vilebrequin then
			vitesse *= math.exp(-dt * 1.6)
			angle = (angle + vitesse * dt) % (2 * math.pi)
			vilebrequin.poser(ch.pivoter(pivotVolant, Vector3.xAxis, -angle))
			local c = COURSE_PISTON * s
			if pistonArriere then
				pistonArriere.poser(CFrame.new(versArriere * (c * math.sin(angle))))
			end
			if pistonAvant then
				pistonAvant.poser(CFrame.new(versAvant * (c * math.cos(angle) - c))) -- quart de tour d'écart
			end
		end
		return temps < 0.5 or vitesse > 0.05
	end

	local function eteindreFuites(): ()
		for _, e in fuites do
			e.Enabled = false
		end
	end

	local effet = {} :: Effet
	function effet:repos(): ()
		if not ch.vivant() then
			return
		end
		allume = true
		appliquerLueurs()
	end
	function effet:tirer(): ()
		if not ch.vivant() then
			return
		end
		effet:repos()
		numeroTir += 1
		local ce = numeroTir
		temps = 0
		ch.emettre(flash, 1)
		ch.emettre(eclatPointe, 1)
		for _, b in buses do
			ch.emettre(b.jet, 7)
			ch.emettre(b.eclats, 4)
		end
		if #fuites > 0 then
			for _, e in fuites do
				e.Enabled = true
			end
			ch.apres(1.6, function()
				if ce == numeroTir then
					eteindreFuites()
				end
			end)
		end
		vitesse = if vilebrequin then 22 else 0
		ch.animer("azote", pas)
	end
	function effet:munitions(part: number): ()
		if options.munitions and ch.vivant() then
			plein = math.clamp(part, 0, 1)
			appliquerLueurs()
		end
	end
	function effet:arreter(): ()
		numeroTir += 1
		if not ch.vivant() then
			return
		end
		temps = 10
		vitesse = 0
		eteindreFuites()
		pointe.Brightness = 1
		pointe.Range = 2.4 * s
		flash:Clear()
		eclatPointe:Clear()
		for _, b in buses do
			b.jet:Clear()
			b.eclats:Clear()
		end
		for _, e in fuites do
			e:Clear()
		end
	end
	function effet:eteindre(): ()
		if ch.vivant() then
			effet:arreter()
			allume = false
			appliquerLueurs()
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

return Azote
