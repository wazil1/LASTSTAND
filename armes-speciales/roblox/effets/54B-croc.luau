--!strict
-- 54B Croc (froid) : lueurs bleues du tambour et des canons, souffle de givre au tir.
-- Côté client seulement : ni dégâts, ni RemoteEvent.
--
--   local Croc = require(chemin["54B-croc"])
--   local effet = Croc.creer(modele)            -- lueurs éteintes
--   effet:repos()                               -- lueurs allumées, comme sur les images
--   effet:tirer()                               -- un canon après l'autre ; effet:tirer("deux") : les deux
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
	eclat_2 = "", -- eclat_2.png
}
local PLANCHES: { [string]: boolean } = { vapeur = true }
local SECOURS: { [string]: string } = {
	vapeur = "rbxasset://textures/particles/smoke_main.dds",
	flash_givre = "rbxasset://textures/particles/sparkles_main.dds",
	lueur = "rbxasset://textures/particles/explosion01_implosion_main.dds",
	eclat_1 = "rbxasset://textures/particles/sparkles_main.dds",
	eclat_2 = "rbxasset://textures/particles/sparkles_main.dds",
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
	vapeur: boolean?, -- vapeur froide qui coule de la mâchoire et des canons après le tir
	tambour: boolean?, -- la lueur du tambour faiblit au tir puis remonte
	volants: boolean?, -- les deux volants tournent au tir puis ralentissent
	chiens: boolean?, -- un chien par canon s'arme puis tombe
	detentes: boolean?, -- une détente par canon recule
}
export type Effet = {
	repos: (self: Effet) -> (),
	tirer: (self: Effet, canon: string?) -> (), -- "haut", "bas", "deux" ; sans valeur : chacun son tour
	arreter: (self: Effet) -> (),
	eteindre: (self: Effet) -> (),
	avancer: (self: Effet, dt: number) -> (),
	compter: (self: Effet) -> any,
	detruire: (self: Effet) -> (),
}

local ANCRE: Ancre = { piece = "Canons", centre = Vector3.new(5.0247, 0, 0.1198), taille = Vector3.new(0.77, 1.08, 2.95) }
local BLEU_FROID = teinte(0.25, 0.65, 1) -- glaces.py, lampe()
local BLEU_VIF = teinte(0.06, 0.40, 1)
local BLANC_GIVRE = teinte(0.80, 0.93, 1)
local GRIS_GIVRE = teinte(0.50, 0.68, 0.82)
local LUEUR_TAMBOUR = 2.2

local Croc = {}

function Croc.creer(modele: Instance, reglages: Options?): Effet
	local options: Options = reglages or {}
	local ch = ouvrirChantier(modele, ANCRE, options)
	local s = ch.echelle

	-- 1. Lueurs du modèle : tambour, dessous du tambour, fond des canons --
	local tambour = ch.lumiere(ch.attache("Lueur_Tambour", ch.point(4.08, 0, -1.06)), "Lueur_Tambour", BLEU_FROID, LUEUR_TAMBOUR, 3.2)
	local fixes: { PointLight } = {
		ch.lumiere(ch.attache("Lueur_Dessous", ch.point(4.08, -0.1, -1.95)), "Lueur_Dessous", BLEU_FROID, 0.8, 2.6),
		ch.lumiere(ch.attache("Lueur_Canon_Haut", ch.point(5.98, 0, 0.26)), "Lueur_Canon_Haut", BLEU_FROID, 0.5, 1.2),
		ch.lumiere(ch.attache("Lueur_Canon_Bas", ch.point(5.98, 0, -0.17)), "Lueur_Canon_Bas", BLEU_FROID, 0.5, 1.2),
	}

	-- 2. Tir : À VALIDER --------------------------------------------------
	type Canon = { flash: ParticleEmitter, halo: ParticleEmitter, souffle: ParticleEmitter, eclats: { ParticleEmitter }, lampe: PointLight, fuite: ParticleEmitter }
	local function canon(nom: string, z: number): Canon
		local bouche = ch.attache("Canon_" .. nom, ch.point(6.75, 0, z))
		local eclats: { ParticleEmitter } = {}
		for i = 1, 2 do
			eclats[i] = ch.particules(bouche, "Eclats_" .. i, "eclat_" .. i, {
				Color = couleurs({ { 0, BLANC_GIVRE }, { 1, BLEU_FROID } }), LightEmission = 0.2, LightInfluence = 0.3, Brightness = 2,
				Lifetime = NumberRange.new(0.35, 0.65), Speed = NumberRange.new(14 * s, 34 * s), Drag = 2, SpreadAngle = Vector2.new(13, 13),
				Acceleration = Vector3.new(0, -22 * s, 0), Rotation = NumberRange.new(0, 360), RotSpeed = NumberRange.new(-500, 500),
				Size = suite({ { 0, 0.22, 0.1 }, { 0.8, 0.2, 0.1 }, { 1, 0 } }, s), Transparency = NumberSequence.new(0),
			})
		end
		return {
			flash = ch.particules(bouche, "Flash", "flash_givre", {
				Color = ColorSequence.new(BLANC_GIVRE), LightEmission = 1, Brightness = 8, Lifetime = NumberRange.new(0.06, 0.09), LockedToPart = true,
				Speed = NumberRange.new(0.01), Rotation = NumberRange.new(0, 360), ZOffset = 0.2 * s,
				Size = suite({ { 0, 1.2 }, { 0.3, 2.4 }, { 1, 2.6 } }, s), Transparency = suite({ { 0, 0 }, { 0.4, 0.1 }, { 1, 1 } }),
			}),
			halo = ch.particules(bouche, "Halo", "lueur", {
				Color = ColorSequence.new(BLEU_VIF), LightEmission = 1, Brightness = 2.5, Lifetime = NumberRange.new(0.16), LockedToPart = true,
				Speed = NumberRange.new(0.01), Size = suite({ { 0, 2.6 }, { 1, 1.4 } }, s), Transparency = suite({ { 0, 0.3 }, { 1, 1 } }),
			}),
			souffle = ch.particules(bouche, "Souffle", "vapeur", {
				Color = couleurs({ { 0, BLANC_GIVRE }, { 0.4, BLANC_GIVRE }, { 1, GRIS_GIVRE } }), LightEmission = 0.15, LightInfluence = 0.5, Brightness = 1.4,
				Lifetime = NumberRange.new(0.45, 0.9), Speed = NumberRange.new(8 * s, 30 * s), Drag = 5, SpreadAngle = Vector2.new(9, 9),
				Rotation = NumberRange.new(0, 360), RotSpeed = NumberRange.new(-50, 50), Acceleration = Vector3.new(0, -1.5 * s, 0),
				Size = suite({ { 0, 0.5, 0.1 }, { 0.3, 1.7, 0.3 }, { 1, 2.8, 0.5 } }, s), Transparency = suite({ { 0, 0.25 }, { 0.4, 0.5 }, { 1, 1 } }),
			}),
			eclats = eclats,
			lampe = ch.lumiere(bouche, "Lueur_Tir", BLEU_FROID, 0, 16),
			-- option vapeur : filet froid qui retombe après le tir
			fuite = ch.particules(bouche, "Fuite", "vapeur", {
				Color = ColorSequence.new(BLANC_GIVRE), LightInfluence = 0.6, Rate = 9, Lifetime = NumberRange.new(0.8, 1.3), Speed = NumberRange.new(0.6 * s, 1.4 * s),
				SpreadAngle = Vector2.new(20, 20), Acceleration = Vector3.new(0, -1.6 * s, 0), Rotation = NumberRange.new(0, 360), RotSpeed = NumberRange.new(-30, 30),
				Size = suite({ { 0, 0.25 }, { 1, 1.0, 0.2 } }, s), Transparency = suite({ { 0, 1 }, { 0.2, 0.6 }, { 1, 1 } }),
			}),
		}
	end
	local canons: { [string]: Canon } = { haut = canon("Haut", 0.26), bas = canon("Bas", -0.17) }

	-- 3. PROPOSÉ, pas validé : mécanique ----------------------------------
	local volants: { Mobile } = {}
	if options.volants then
		for _, nom in { "Volant_D", "Volant_G" } do
			local m = ch.articuler(nom)
			if m then
				table.insert(volants, m)
			end
		end
	end
	-- Les bielles ne suivent pas encore les volants : à régler dans Studio si l'idée est gardée.
	local chiens: { [string]: Mobile? } = {}
	local detentes: { [string]: Mobile? } = {}
	if options.chiens then
		chiens.haut = ch.articuler("Chien_D")
		chiens.bas = ch.articuler("Chien_G")
	end
	if options.detentes then
		detentes.haut = ch.articuler("Detente_D")
		detentes.bas = ch.articuler("Detente_G")
	end
	local pivotVolant = ch.point(2.46, 0, -0.02)
	local pivotChien = ch.point(2.03, 0, 0.33)
	local pivotDetente: { [string]: Vector3 } = { haut = ch.point(2.98, 0, -0.46), bas = ch.point(3.12, 0, -0.46) }

	-- 4. Conduite ---------------------------------------------------------
	local allume = false
	local suivant = "haut"
	local numeroTir = 0
	local temps: { [string]: number } = { haut = 10, bas = 10 } -- secondes depuis le dernier tir de chaque canon
	local vitesse = 0
	local angle = 0

	local function appliquerLueurs(): ()
		tambour.Enabled = allume
		for _, l in fixes do
			l.Enabled = allume
		end
	end

	local function pas(dt: number): boolean
		local plusRecent = 10
		for nom, c in canons do
			local t = temps[nom] + dt
			temps[nom] = t
			plusRecent = math.min(plusRecent, t)
			local f = math.max(0, 1 - t / 0.18)
			c.lampe.Enabled = f > 0
			c.lampe.Brightness = 8 * f * f
			local chien = chiens[nom]
			if chien then
				-- tombe en 0,03 s, puis se réarme lentement
				local a = if t < 0.03 then t / 0.03 else math.max(0, 1 - (t - 0.25) / 0.3)
				chien.poser(ch.pivoter(pivotChien, Vector3.xAxis, math.rad(-35) * math.min(1, a)))
			end
			local detente = detentes[nom]
			if detente then
				detente.poser(ch.pivoter(pivotDetente[nom], Vector3.xAxis, math.rad(-12) * math.max(0, 1 - t / 0.2)))
			end
		end
		if options.tambour then
			tambour.Brightness = LUEUR_TAMBOUR * courbe({ { 0, 0.25 }, { 0.3, 0.3 }, { 1.6, 1 } }, plusRecent)
		end
		if #volants > 0 then
			vitesse *= math.exp(-dt * 1.6)
			angle = (angle + vitesse * dt) % (2 * math.pi)
			for _, v in volants do
				v.poser(ch.pivoter(pivotVolant, Vector3.xAxis, -angle))
			end
		end
		return plusRecent < 2 or vitesse > 0.05
	end

	local function eteindreFuites(): ()
		for _, c in canons do
			c.fuite.Enabled = false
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
	function effet:tirer(canonVoulu: string?): ()
		if not ch.vivant() then
			return
		end
		effet:repos()
		local noms: { string }
		if canonVoulu == "deux" then
			noms = { "haut", "bas" }
		elseif canonVoulu == "haut" or canonVoulu == "bas" then
			noms = { canonVoulu }
		else
			noms = { suivant }
			suivant = if suivant == "haut" then "bas" else "haut"
		end
		numeroTir += 1
		local ce = numeroTir
		for _, nom in noms do
			local c = canons[nom]
			temps[nom] = 0
			ch.emettre(c.flash, 1)
			ch.emettre(c.halo, 1)
			ch.emettre(c.souffle, 12)
			for _, e in c.eclats do
				ch.emettre(e, 6)
			end
			c.fuite.Enabled = options.vapeur == true
		end
		if options.vapeur then
			ch.apres(1.4, function()
				if ce == numeroTir then
					eteindreFuites()
				end
			end)
		end
		vitesse = if #volants > 0 then 22 else 0
		ch.animer("croc", pas)
	end
	function effet:arreter(): ()
		numeroTir += 1
		if not ch.vivant() then
			return
		end
		eteindreFuites()
		vitesse = 0
		for nom, c in canons do
			temps[nom] = 10
			c.lampe.Enabled = false
			for _, e in { c.flash, c.halo, c.souffle, c.fuite, c.eclats[1], c.eclats[2] } do
				e:Clear()
			end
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

return Croc
