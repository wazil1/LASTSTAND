--!strict
-- 57B Chalumeau (feu) : flamme validée (pE2, pF2) et ouverture des 15 volets.
-- Côté client seulement : ni dégâts, ni RemoteEvent.
--
--   local Chalumeau = require(chemin["57B-chalumeau"])
--   local effet = Chalumeau.creer(modele)       -- volets fermés, flamme éteinte
--   effet:tirer()                               -- ouvre les volets, allume ; continu
--   effet:arreter()                             -- éteint, referme
--   effet:detruire()                            -- retire tout
--
-- Positions en unités Blender, copiées de monobloc.py (pE, oA, etincelles).

-- Identifiants des images de effets/textures/ ("rbxassetid://...").
-- Vide : la flamme reste correcte, en bandes unies et avec les particules fournies par Roblox.
local TEXTURES: { [string]: string } = {
	flamme_langue = "", -- flamme_langue.png
	dard = "", -- dard.png
	halo_bande = "", -- halo_bande.png
	lueur = "", -- lueur.png
	etincelle = "", -- etincelle.png
	flammeche = "", -- flammeche.flipbook.png
}
local PLANCHES: { [string]: boolean } = { flammeche = true }
local SECOURS: { [string]: string } = {
	flammeche = "rbxasset://textures/particles/fire_main.dds",
	lueur = "rbxasset://textures/particles/explosion01_implosion_main.dds",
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
	leger: boolean?, -- version des autres joueurs : 16 bandes au lieu de 43
	vacillement: boolean?, -- la flamme tremble un peu (true par défaut)
	largeurFlamme: number?, -- largeur des langues (1 par défaut)
	-- PROPOSÉ, PAS VALIDÉ par l'utilisateur : tout est à false par défaut.
	tourbillon: boolean?, -- les trois langues tournent autour du dard
	ouies: boolean?, -- les ouïes brillent plus fort pendant le tir
	detente: boolean?, -- la détente recule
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

-- Réglages de la flamme validée
local ANCRE: Ancre = { piece = "Coque", centre = Vector3.new(3.04815, 0, -0.00555), taille = Vector3.new(1.8578, 2.4095, 5.4963) }
local AXE_Z = 0.27 -- hauteur de l'axe de la bouche
local DEPART = 6.02 -- début de la flamme
local LONGUEUR = 4.9 -- longueur des langues ; le dard s'arrête à 0,80 x 4,9 = 3,9
local DEBORD = 0.012 -- chaque bande dépasse sa jonction de cette part de la longueur
local PAS = 5 / 3 -- radians par unité : 1,3 tour sur 4,9 unités
local RAYON: Cles = { { 0, 0.341 }, { 0.13, 0.409 }, { 0.55, 0.558 }, { 0.85, 0.62 }, { 1, 0.527 } }
local EPAISSEUR: Cles = { { 0, 0.0765 }, { 0.4, 0.136 }, { 1, 0.17 } }
local FORCE: Cles = { { 0, 0.6 }, { 0.12, 1 }, { 0.62, 0.85 }, { 0.9, 0.25 }, { 1, 0 } }
local DARD: Cles = { { 0, 0.121 }, { 0.1, 0.22 }, { 0.35, 0.176 }, { 0.8, 0 } }

-- Volets : charnière au rayon 0,636 à x = 5,86. 7,5 degrés écartent le bord de 0,105, comme dans oA(1).
local VOLETS = 15
local CHARNIERE_X = 5.86
local CHARNIERE_R = 0.636
local OUVERTURE = math.rad(7.5)
local DUREE_OUVRIR = 0.12
local DUREE_FERMER = 0.35
local DUREE_ALLUMER = 0.1
local DUREE_ETEINDRE = 0.18

-- Couleurs de monobloc.py (linéaires) ; les deux oranges sont relevés sur l'image pE2 affichée.
local BLEU_LANGUE = teinte(0.10, 0.26, 1)
local ORANGE = Color3.fromRGB(243, 118, 55)
local ORANGE_CLAIR = Color3.fromRGB(252, 172, 112)
local BRAISE = teinte(1, 0.16, 0.006)
local BLANC_BLEU = teinte(0.80, 0.94, 1)
local BLEU_DARD = teinte(0.05, 0.26, 1)
local BLEU_LARGE = teinte(0.07, 0.14, 1)
local ETINCELLE = teinte(1, 0.55, 0.22)

local Chalumeau = {}

function Chalumeau.creer(modele: Instance, reglages: Options?): Effet
	local options: Options = reglages or {}
	local ch = ouvrirChantier(modele, ANCRE, options)
	local s = ch.echelle
	local leger = options.leger == true

	-- 1. Volets -----------------------------------------------------------
	local volets: { { mobile: Mobile, pivot: Vector3, axe: Vector3 } } = {}
	for k = 0, VOLETS - 1 do
		local mobile = ch.articuler(string.format("Volet_%02d", k + 1))
		if mobile then
			local a = math.rad(k * 24)
			local radial = ch.direction(0, math.sin(a), math.cos(a))
			table.insert(volets, {
				mobile = mobile,
				pivot = ch.point(CHARNIERE_X, CHARNIERE_R * math.sin(a), AXE_Z + CHARNIERE_R * math.cos(a)),
				axe = ch.direction(1, 0, 0):Cross(radial), -- le bord avant s'écarte de l'axe
			})
		end
	end
	local ouverture = 0
	local function placerVolets(): ()
		local e = ouverture * ouverture * (3 - 2 * ouverture)
		for _, v in volets do
			v.mobile.poser(ch.pivoter(v.pivot, v.axe, OUVERTURE * e))
		end
	end

	-- 2. Les trois langues ------------------------------------------------
	type Noeud = { attache: Attachment, u: number, depart: number, tete: boolean }
	type Bande = { faisceau: Beam, l0: number, l1: number, n0: number, n1: number }
	local bandes: { Bande } = {}
	local noeuds: { Noeud } = {}
	local tour = 0

	-- Position et tangente d'une langue à l'avancée u (repère de l'arme, en studs).
	local function helice(u: number, depart: number): (Vector3, Vector3)
		local function position(w: number): Vector3
			local r = courbe(RAYON, w)
			local a = PAS * LONGUEUR * w + depart + tour
			return ch.point(DEPART + LONGUEUR * w, r * math.cos(a), AXE_Z + r * math.sin(a))
		end
		return position(u), (position(u + 0.005) - position(u - 0.005)) / 0.01
	end
	-- L'axe X de l'attache suit la tangente : c'est lui qui courbe un Beam.
	local function orienter(n: Noeud): number
		local p, t = helice(n.u, n.depart)
		local x = t.Unit
		local y = (Vector3.new(0, 0, -1)):Cross(x).Unit
		n.attache.CFrame = ch.correction * CFrame.fromMatrix(p, x, y)
		return t.Magnitude
	end

	-- Les images ont des bords flous ; une bande unie paraît plus large, on la resserre.
	local plein = if TEXTURES.flamme_langue == "" then 0.5 else 1
	local pleinDard = if TEXTURES.dard == "" then 0.7 else 1
	local pleinHalo = if TEXTURES.halo_bande == "" then 0.6 else 1

	local segments = if leger then 4 else 6
	local couches = if leger then 1 else 2
	-- Les bandes voisines se recouvrent et se fondent : mises bout à bout, leurs bords laissaient des encoches noires.
	local epaisse = options.largeurFlamme or 1
	for langue = 0, 2 do
		local depart = langue * math.pi * 2 / 3
		local function noeud(nom: string, u: number, tete: boolean): (Noeud, number)
			local n: Noeud = { attache = ch.attache("Langue_" .. (langue + 1) .. "_" .. nom, Vector3.zero), u = u, depart = depart, tete = tete }
			table.insert(noeuds, n)
			return n, orienter(n)
		end
		for i = 1, segments do
			local u0, u1 = (i - 1) / segments - DEBORD, i / segments + DEBORD
			local debut, vitesse0 = noeud(i .. "a", u0, true)
			local bout, vitesse1 = noeud(i .. "b", u1, false)
			local fondu = 2 * DEBORD / (u1 - u0) -- part de la bande partagée avec sa voisine
			for couche = 1, couches do
				local coeur = couche == 2
				local function voileA(q: number): number
					return 1 - courbe(FORCE, u0 + (u1 - u0) * q) * (if coeur then 0.5 else 0.65)
				end
				local teintes: Couleurs = {}
				for q = 0, 4 do
					local w = u0 + (u1 - u0) * q / 4
					local chaud = if coeur then ORANGE_CLAIR else ORANGE
					table.insert(teintes, { q / 4, BLEU_LANGUE:Lerp(chaud, math.clamp((w - 0.12) / 0.18, 0, 1)) })
				end
				local voile: Cles = {
					{ 0, if i == 1 then voileA(0) else 1 },
					{ fondu, voileA(fondu) }, { 0.25, voileA(0.25) }, { 0.5, voileA(0.5) }, { 0.75, voileA(0.75) }, { 1 - fondu, voileA(1 - fondu) },
					{ 1, 1 },
				}
				local large = (if coeur then 2.4 else 5.2) * plein * epaisse
				local b = ch.faisceau(debut.attache, bout.attache, if coeur then "Langue_Coeur" else "Langue", "flamme_langue", {
					Color = couleurs(teintes),
					Transparency = suite(voile),
					LightEmission = if coeur then 0.7 else 0.6,
					Brightness = if coeur then 1 else 1.1, -- plus fort, tout le feu devient blanc en jeu
					Segments = if leger then 16 else 24,
					TextureLength = (u1 - u0) * segments, -- un peu plus d'une image : la suivante tombe juste
					TextureSpeed = 4,
					CurveSize0 = vitesse0 * (u1 - u0) / 3,
					CurveSize1 = vitesse1 * (u1 - u0) / 3,
					ZOffset = if coeur then 0.02 * s else 0,
				})
				table.insert(bandes, {
					faisceau = b,
					l0 = courbe(EPAISSEUR, u0) * large * s,
					l1 = courbe(EPAISSEUR, u1) * large * s,
					n0 = u0,
					n1 = u1,
				})
			end
		end
	end

	-- 3. Le dard blanc bleuté et son halo ---------------------------------
	local dards: { Attachment } = {}
	for i, c in DARD do
		dards[i] = ch.attache("Dard_" .. i, ch.point(DEPART + LONGUEUR * c[1], 0, AXE_Z))
		dards[i].CFrame *= CFrame.Angles(0, math.rad(90), 0) -- axe X vers la bouche
	end
	for i = 1, #DARD - 1 do
		local a, b = DARD[i], DARD[i + 1]
		local voileHalo = if i == 3 then suite({ { 0, 0.35 }, { 1, 0.6 } }) else NumberSequence.new(0.35)
		local voileCoeur = if i == 3 then suite({ { 0, 0 }, { 0.8, 0.1 }, { 1, 0.4 } }) else NumberSequence.new(0)
		if not leger then
			table.insert(bandes, {
				faisceau = ch.faisceau(dards[i], dards[i + 1], "Dard_Halo", "halo_bande", {
					Color = ColorSequence.new(BLEU_DARD), Transparency = voileHalo, LightEmission = 1, Brightness = 0.75,
					TextureLength = 1, TextureSpeed = 5, Segments = 4,
				}),
				l0 = a[2] * 5 * pleinHalo * s, l1 = math.max(b[2], 0.05) * 5 * pleinHalo * s, n0 = a[1], n1 = b[1],
			})
		end
		table.insert(bandes, {
			faisceau = ch.faisceau(dards[i], dards[i + 1], "Dard", "dard", {
				Color = ColorSequence.new(Color3.fromRGB(135, 165, 255)), Transparency = voileCoeur, LightEmission = 1, Brightness = 0.65,
				TextureLength = 1, TextureSpeed = 7, Segments = 6, ZOffset = 0.05 * s,
			}),
			l0 = a[2] * 2.2 * pleinDard * s, l1 = b[2] * 2.2 * pleinDard * s, n0 = a[1], n1 = b[1],
		})
	end
	local fin = ch.attache("Halo_Fin", ch.point(DEPART + LONGUEUR * 0.9, 0, AXE_Z))
	fin.CFrame *= CFrame.Angles(0, math.rad(90), 0)
	table.insert(bandes, {
		faisceau = ch.faisceau(dards[1], fin, "Halo_Large", "halo_bande", {
			Color = ColorSequence.new(BLEU_LARGE), Transparency = suite({ { 0, 0.45 }, { 0.55, 0.65 }, { 1, 1 } }),
			LightEmission = 1, Brightness = 0.8, TextureLength = 2, TextureSpeed = 3, Segments = 6, ZOffset = -0.05 * s,
		}),
		l0 = 1.0 * pleinHalo * s, l1 = 1.25 * pleinHalo * s, n0 = 0, n1 = 0.9,
	})

	-- 4. Particules -------------------------------------------------------
	local bouche = ch.attache("Feu_Bouche", ch.point(6.3, 0, AXE_Z))
	local milieu = ch.attache("Feu_Milieu", ch.point(DEPART + LONGUEUR * 0.6, 0, AXE_Z))
	local bout = ch.attache("Feu_Bout", ch.point(9.2, 0, AXE_Z))
	local continus: { ParticleEmitter } = {}

	-- Le dard vu de face : sans ces grains, une bande vue par le bout ne montre rien.
	table.insert(continus, ch.particules(bouche, "Grains_Dard", "lueur", {
		Color = ColorSequence.new(BLANC_BLEU), LightEmission = 1, Brightness = 0.08, Rate = 24,
		Lifetime = NumberRange.new(0.2), Speed = NumberRange.new(15 * s), SpreadAngle = Vector2.zero, LockedToPart = true,
		Size = suite({ { 0, 0.55 }, { 0.3, 0.5 }, { 1, 0.1 } }, s), Transparency = suite({ { 0, 0.5 }, { 0.8, 0.6 }, { 1, 1 } }),
	}))
	table.insert(continus, ch.particules(bouche, "Lueur_Bouche", "lueur", {
		Color = ColorSequence.new(BLEU_LANGUE), LightEmission = 1, Brightness = 0.4, Rate = 12,
		Lifetime = NumberRange.new(0.2, 0.3), Speed = NumberRange.new(0.01), LockedToPart = true,
		Size = suite({ { 0, 1.1, 0.15 }, { 1, 1.3, 0.15 } }, s), Transparency = suite({ { 0, 1 }, { 0.4, 0.65 }, { 1, 1 } }),
	}))
	-- La lueur rouge diffuse entre les langues.
	table.insert(continus, ch.particules(milieu, "Braise", "lueur", {
		Color = ColorSequence.new(BRAISE), LightEmission = 1, Brightness = 0.6, Rate = 8,
		Lifetime = NumberRange.new(0.4, 0.6), Speed = NumberRange.new(1.5 * s), LockedToPart = true,
		Size = suite({ { 0, 1.7, 0.2 }, { 1, 2.1, 0.2 } }, s), Transparency = suite({ { 0, 1 }, { 0.4, 0.82 }, { 1, 1 } }),
	}))
	-- Flammèches détachées des langues : elles cassent le bord trop net des bandes.
	if not leger then
		for _, n in noeuds do
			if n.tete and n.u > 0.3 and n.u < 0.9 then
				local e = ch.particules(n.attache, "Flammeches", "flammeche", {
					Color = ColorSequence.new(Color3.fromRGB(255, 115, 45)), LightEmission = 0.6, Brightness = 0.6, Rate = 7,
					EmissionDirection = Enum.NormalId.Right, -- axe X de l'attache : le long de la langue
					Lifetime = NumberRange.new(0.22, 0.38), Speed = NumberRange.new(1.5 * s, 3 * s), SpreadAngle = Vector2.new(14, 14), LockedToPart = true,
					Rotation = NumberRange.new(-180, 180), RotSpeed = NumberRange.new(-60, 60),
					Size = suite({ { 0, 0.6, 0.1 }, { 1, 1.1, 0.2 } }, s), Transparency = suite({ { 0, 1 }, { 0.3, 0.84 }, { 1, 1 } }),
				})
				table.insert(continus, e)
			end
		end
	end
	-- Étincelles : une gerbe au bout du dard, quelques-unes à la bouche.
	local filante = if TEXTURES.etincelle ~= "" then 0 else 1.5 -- l'image de secours est ronde : on l'étire
	local function etincelles(parent: Attachment, nom: string, debit: number, ouvert: number, lent: number, vite: number): ()
		table.insert(continus, ch.particules(parent, nom, "etincelle", {
			Color = couleurs({ { 0, ORANGE_CLAIR }, { 0.3, ETINCELLE }, { 1, ORANGE } }), LightEmission = 1, Brightness = 4,
			Rate = if leger then debit * 0.4 else debit, Lifetime = NumberRange.new(0.2, 0.42),
			Speed = NumberRange.new(lent * s, vite * s), SpreadAngle = Vector2.new(ouvert, ouvert),
			Acceleration = Vector3.new(0, -4 * s, 0), Orientation = Enum.ParticleOrientation.VelocityParallel,
			Rotation = NumberRange.new(-90), Squash = NumberSequence.new(filante),
			Size = suite({ { 0, 0.12, 0.05 }, { 0.7, 0.12, 0.05 }, { 1, 0 } }, s), Transparency = suite({ { 0, 0 }, { 0.75, 0 }, { 1, 1 } }),
		}))
	end
	etincelles(bout, "Etincelles_Gerbe", 240, 26, 3, 9)
	etincelles(bouche, "Etincelles_Bouche", 40, 13, 4, 9)

	-- 5. Lumières : une bleue près de la bouche, une orange plus loin -----
	local bleue = ch.lumiere(ch.attache("Lumiere_Bleue", ch.point(7.0, -0.35, AXE_Z + 0.1)), "Lueur_Bleue", teinte(0.4, 0.55, 1), 1.5, 9)
	local orange = ch.lumiere(ch.attache("Lumiere_Orange", ch.point(8.4, -0.35, AXE_Z + 0.1)), "Lueur_Orange", teinte(1, 0.42, 0.12), 3, 16)

	-- 6. PROPOSÉ, pas validé : ouïes et détente ---------------------------
	local foyer: SurfaceAppearance? = nil
	local foyerRepos = 1
	if options.ouies then
		local p = trouverPiece(modele, "Foyer")
		foyer = p and p:FindFirstChildOfClass("SurfaceAppearance") or nil
		if foyer then
			local f = foyer
			foyerRepos = f.EmissiveStrength
			ch.retour(function()
				f.EmissiveStrength = foyerRepos
			end)
		end
	end
	local detente = if options.detente then ch.articuler("Detente") else nil
	local pivotDetente = ch.point(2.23, 0, -0.33)

	-- 7. Conduite ---------------------------------------------------------
	local feu = false
	local intensite = 0
	local horloge = 0
	local prochain = 0

	local function appliquer(): ()
		for _, b in bandes do
			b.faisceau.Enabled = intensite > 0.001
			b.faisceau.LocalTransparencyModifier = 1 - intensite
		end
		bleue.Enabled = intensite > 0.001
		orange.Enabled = intensite > 0.001
		if foyer then
			foyer.EmissiveStrength = foyerRepos * (1 + 0.8 * intensite)
		end
		if detente then
			detente.poser(ch.pivoter(pivotDetente, Vector3.xAxis, math.rad(-12) * intensite))
		end
	end
	-- Même facteur pour deux bandes qui se touchent : pas de cassure entre elles.
	local function trembler(): ()
		local function facteur(u: number): number
			return 1 + 0.07 * math.sin(horloge * 31 - u * 9) + 0.05 * math.sin(horloge * 47 - u * 17 + 1.3)
		end
		for _, b in bandes do
			b.faisceau.Width0 = b.l0 * facteur(b.n0)
			b.faisceau.Width1 = b.l1 * facteur(b.n1)
		end
		local eclat = 1 + 0.12 * math.sin(horloge * 37) + 0.08 * math.sin(horloge * 61 + 2)
		bleue.Brightness = 1.5 * eclat * intensite
		orange.Brightness = 3 * eclat * intensite
	end

	local function pas(dt: number): boolean
		horloge += dt
		local but = if feu then 1 else 0
		if ouverture ~= but then
			local d = dt / (if feu then DUREE_OUVRIR else DUREE_FERMER)
			ouverture = if feu then math.min(1, ouverture + d) else math.max(0, ouverture - d)
			placerVolets()
		end
		if intensite ~= but then
			local d = dt / (if feu then DUREE_ALLUMER else DUREE_ETEINDRE)
			intensite = if feu then math.min(1, intensite + d) else math.max(0, intensite - d)
			appliquer()
		end
		if intensite > 0 then
			if options.tourbillon then
				tour = (tour - dt * 2 * math.pi) % (2 * math.pi) -- les langues semblent avancer
				for _, n in noeuds do
					orienter(n)
				end
			end
			if horloge >= prochain then
				prochain = horloge + 0.05 -- 20 fois par seconde suffisent
				if options.vacillement ~= false then
					trembler()
				end
			end
		end
		return feu or ouverture > 0 or intensite > 0
	end

	for _, b in bandes do
		b.faisceau.Width0 = b.l0
		b.faisceau.Width1 = b.l1
	end

	local effet = {} :: Effet
	function effet:tirer(): ()
		if feu or not ch.vivant() then
			return
		end
		feu = true
		for _, b in bandes do
			b.faisceau:SetTextureOffset(0) -- toutes les bandes d'une langue défilent ensemble
		end
		for _, e in continus do
			e.Enabled = true
		end
		ch.animer("flamme", pas)
	end
	function effet:arreter(): ()
		if not feu then
			return
		end
		feu = false
		for _, e in continus do
			e.Enabled = false
		end
	end
	-- Volets fermés, flamme éteinte tout de suite (arme rangée, changement d'arme).
	function effet:repos(): ()
		effet:arreter()
		if not ch.vivant() then
			return
		end
		ouverture = 0
		intensite = 0
		placerVolets()
		appliquer()
		for _, e in continus do
			e:Clear()
		end
	end
	function effet:eteindre(): ()
		effet:repos()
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

return Chalumeau
