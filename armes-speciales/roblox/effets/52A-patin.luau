--!strict
-- 52A Le Patin : arcs, lueurs et tir. Client seulement. À ranger à côté du ModuleScript « Arc ».
--   local effet = Patin.creer(modele)     modele : pièces nommées comme dans recette.py, arme au repos
--   effet:tirer(pointTouche)   effet:repos()   effet:detruire()
-- Le rail reste SANS éclair : les seuls traits à sa hauteur sont derrière les trois hublots.

local Arc = require(script.Parent.Arc)

-- Images de effets/textures/. Vide = rendu correct sans image.
local TEXTURES = {
	gaine = "", -- elec_gaine.png
	etincelle = "", -- elec_etincelle.png
}

-- Couleurs de arme.py, converties de linéaire en sRVB.
local APPARENCE: Arc.Apparence = {
	coeur = Color3.fromRGB(225, 241, 255),
	filet = Color3.fromRGB(205, 228, 255),
	gaine = Color3.fromRGB(70, 144, 255),
	textureGaine = TEXTURES.gaine,
}
local LUEUR = Color3.fromRGB(137, 188, 255)

-- Rail : grande pièce fixe qui donne le centre et l'échelle (mesurée dans 52A-patin.glb).
local REFERENCE: Arc.Reference = {
	piece = "Rail",
	centre = Vector3.new(0, 0.3919, 1.4511),
	taille = Vector3.new(0.7, 0.866, 5.44),
}

-- PAS ENCORE VALIDÉ PAR L'UTILISATEUR (idées de FINI.md) : tout est éteint par défaut.
export type Animations = {
	bobinesEnChaine: boolean?, -- les 3 bobines s'allument l'une après l'autre avant le tir
	hublotsEteints: boolean?, -- les hublots s'éteignent après le tir, jusqu'à pomper()
	pompe: boolean?, -- pomper() : gerbe d'étincelles de l'archet
	rechargement: boolean?, -- recharger() : la dynamo crache plus fort
}
export type Options = Arc.OptionsCommunes & Animations & { animations: Animations? }

local Patin = {}

-- Point de arme.py (x, y, z Blender) vers le repère de l'arme.
local function P(x: number, y: number, z: number): Vector3
	return Vector3.new(-y, z + 0.199, 4.751 - x)
end

local function reglages(segments: number, rayon: number, amplitude: number, gaine: number, branches: number): Arc.Reglages
	return {
		segments = segments,
		methode = "hasard",
		amplitude = Vector3.new(amplitude, amplitude, amplitude),
		rayon = rayon,
		bouts = { 1, 0.5, 1 },
		gaine = gaine,
		branches = branches,
		brancheSegments = 2,
		brancheRayon = rayon * 0.5,
		brancheMin = Vector3.new(-0.10, -0.13, -0.16),
		brancheMax = Vector3.new(0.10, 0.13, 0.02),
		brancheEntiere = true,
		avance = 0,
	}
end

function Patin.creer(modele: Instance, options: Options?)
	local o: Options = options or {}
	local idees: Animations = (o.animations or o) :: any
	local basse = o.qualite == "basse"
	local gaine = if basse then 0 else 3.6
	local branche = if basse then 0 else 1
	local lent = if basse then 2 else 1
	local regie = Arc.regie(modele, REFERENCE, APPARENCE, o)

	local cotes: { number } = {} -- y de Blender : -1 = droite, 1 = gauche
	if o.cotes ~= "gauche" then
		table.insert(cotes, -1)
	end
	if o.cotes ~= "droite" then
		table.insert(cotes, 1)
	end

	-- Trois hublots : deux arcs dans l'épaisseur du rail, jamais devant sa face.
	local hublots: { Arc.Trait } = {}
	for _, x in { { 4.00, 4.45 }, { 4.55, 5.05 }, { 5.15, 5.63 } } do
		local a = regie:attache("Rail", P(x[1], 0, 0.13), "Hublot")
		local b = regie:attache("Rail", P(x[2], 0, 0.13), "Hublot")
		local gros = reglages(if basse then 4 else 6, 0.013, 0.075, gaine, 0)
		gros.amplitude = Vector3.new(0.055, 0.075, 0.075) -- X = épaisseur
		table.insert(hublots, regie:trait(a, b, gros))
		local fin = reglages(if basse then 4 else 6, 0.005, 0.10, 0, 0)
		fin.amplitude = Vector3.new(0.055, 0.10, 0.10)
		table.insert(hublots, regie:trait(a, b, fin))
	end
	local gHublots = regie:groupe(hublots, 0.06 * lent, 0.11 * lent, 0)

	-- Balais de la dynamo : petits traits sur le collecteur, axe z = -0,90.
	local balais: { Arc.Trait } = {}
	for _, s in cotes do
		local function surCollecteur(x: number, r: number, t: number): Vector3
			return P(x, -s * r * math.cos(t), -0.90 + r * math.sin(t))
		end
		for _, q in { { math.pi - 0.18, 3.36 }, { math.pi + 0.36, 3.45 }, { math.pi + 0.05, 3.30 } } do
			local a = regie:attache("Moteur", surCollecteur(q[2], 0.37, q[1]), "Balai")
			local b = regie:attache("Moteur", surCollecteur(q[2] + 0.10, 0.40, q[1] + 0.20), "Balai")
			table.insert(balais, regie:trait(a, b, reglages(3, 0.005, 0.025, 0, branche)))
		end
	end
	local gBalais = regie:groupe(balais, 0.04 * lent, 0.09 * lent, 0.15)

	-- Ampoule de mercure : deux traits dans la vapeur, avancés vers la caméra pour passer devant elle.
	local ampoule: { Arc.Trait } = {}
	for _, q in { { 0, 4.62, math.pi + 0.35 }, { 2, 4.60, math.pi - 0.7 } } do
		local function autour(x: number, r: number, t: number): Vector3
			return P(x, r * math.cos(t), -0.90 + r * math.sin(t))
		end
		local r = reglages(if basse then 4 else 7, 0.006, 0.035, 0, 0)
		r.avance = 0.34
		local a = regie:attache("Moteur", autour(4.26, 0.03, q[1]), "Ampoule")
		local b = regie:attache("Moteur", autour(q[2], 0.27, q[3]), "Ampoule")
		table.insert(ampoule, regie:trait(a, b, r))
	end
	local gAmpoule = regie:groupe(ampoule, 0.08 * lent, 0.16 * lent, 0)

	-- Archet contre la barre de cuivre : le bout du trait suit la pompe.
	local archet: { Arc.Trait } = {}
	local contacts: { Attachment } = {}
	for _, s in cotes do
		for _, q in { { 5.50, 5.36, 0.27, -0.70 }, { 6.10, 6.26, 0.26, -0.74 }, { 6.58, 6.80, 0.26, -0.68 } } do
			local a = regie:attache("Longeron", P(q[1], s * 0.21, -0.635), "Archet")
			local b = regie:attache("Pompe", P(q[2], s * q[3], q[4]), "Archet")
			table.insert(contacts, a)
			table.insert(archet, regie:trait(a, b, reglages(4, 0.007, 0.03, gaine, branche)))
		end
	end
	local gArchet = regie:groupe(archet, 0.05 * lent, 0.10 * lent, 0.08)

	-- Couronne : quatre traits du dard vers les boules.
	local couronne: { Arc.Trait } = {}
	local dard = regie:attache("Couronne", P(8.96, 0, 0.19), "Dard")
	local bouche = regie:attache("Couronne", P(9.10, 0, 0.19), "BoucheEffet")
	for _, k in { 0, 1, 3, 4 } do
		local t = 2 * math.pi * k / 6 + math.pi / 6
		local b = regie:attache("Couronne", P(9.09, 0.34 * math.cos(t), 0.19 + 0.34 * math.sin(t)), "Boule")
		local r = reglages(if basse then 4 else 6, 0.010, 0.05, gaine, branche)
		r.brancheSegments = 3
		table.insert(couronne, regie:trait(dard, b, r))
	end
	local gCouronne = regie:groupe(couronne, 0.05 * lent, 0.10 * lent, 0.05)

	-- Lampes : une trentaine dans Blender, trois ici.
	local lCouronne = regie:lampe(dard, 1.6, 7, LUEUR)
	local lHublots: Arc.Lampe? = nil
	local lAmpoule: Arc.Lampe? = nil
	if not basse then
		lHublots = regie:lampe(regie:attache("Rail", P(4.80, 0, 0.13), "LueurHublots"), 0.6, 4, LUEUR)
		lAmpoule = regie:lampe(regie:attache("Moteur", P(4.56, 0, -0.90), "LueurAmpoule"), 0.8, 4.5, LUEUR)
	end

	-- Tir : un seul gros trait perçant, presque droit. Mesures en studs.
	local largeur = o.largeurTir or 1
	local rTir = reglages(if basse then 6 else 10, 0.045 * largeur, 0, if basse then 0 else 4, 0)
	rTir.bouts = { 0.5, 1, 0.8 }
	local tir = regie:nouveauTir(rTir, 0.20)
	local flash = regie:flash(bouche, APPARENCE.gaine, 1.6 * regie.echelle)

	-- Idées pas encore validées : rien n'est créé tant que l'option est éteinte.
	local bobines: { Arc.Lampe } = {}
	if idees.bobinesEnChaine then
		for _, x in { 6.17, 6.64, 7.11 } do
			local l = regie:lampe(regie:attache("Bobines", P(x, 0, 0.19), "LueurBobine"), 2, 3.5, LUEUR)
			l.force = 0
			table.insert(bobines, l)
		end
	end
	local gerbes: { ParticleEmitter } = {}
	if idees.pompe then
		for i, a in contacts do
			if i % 3 == 2 then
				table.insert(gerbes, regie:etincelles(a, TEXTURES.etincelle, APPARENCE.gaine, 9 * regie.echelle, 0.16 * regie.echelle))
			end
		end
	end

	local groupes = { gHublots, gBalais, gAmpoule, gArchet, gCouronne }
	local function allumer(force: number)
		for _, g in groupes do
			g.intensite = force
			g.prochaine = 0
		end
		lCouronne.force = force
		if lHublots then
			lHublots.force = force
		end
		if lAmpoule then
			lAmpoule.force = force
		end
	end
	local function allumerHublots(force: number)
		gHublots.intensite = force
		gHublots.prochaine = 0
		if lHublots then
			lHublots.force = force
		end
	end

	local allume = false
	local effet = {}

	-- État des images validées : tous les arcs vivent.
	function effet.repos(_self: any)
		if regie.fini then
			return
		end
		regie:calmer()
		allume = true
		allumer(1)
	end

	-- Tout s'éteint (arme rangée).
	function effet.eteindre(_self: any)
		if regie.fini then
			return
		end
		regie:calmer()
		allume = false
		allumer(0)
	end

	-- Coupe le tir en cours, garde les arcs du repos.
	function effet.arreter(_self: any)
		if regie.fini then
			return
		end
		regie:calmer()
		allumer(if allume then 1 else 0)
	end

	-- `cible` : point touché dans le monde ; sans cible, tout droit. Rend le délai avant le départ, en secondes.
	function effet.tirer(_self: any, cible: Vector3?): number
		if regie.fini then
			return 0
		end
		if not allume then
			effet:repos()
		end
		local delai = 0
		for i, l in bobines do
			regie:plusTard((i - 1) * 0.07, function()
				regie:pointe(l, 1, 0.22)
			end)
			delai = i * 0.07
		end
		local function partir()
			local p = bouche.WorldCFrame
			regie:lancer(tir, p.Position, cible or p.Position + p.LookVector * (o.portee or 80), bouche, 0.006)
			regie:pointe(lCouronne, 5, 0.18)
			flash:Emit(1)
			if idees.hublotsEteints then
				allumerHublots(0)
			end
		end
		if delai > 0 then
			regie:plusTard(delai, partir)
		else
			partir()
		end
		return delai
	end

	-- PAS ENCORE VALIDÉ. À appeler pendant le geste de pompe ; ne bouge pas la pièce.
	function effet.pomper(_self: any)
		if regie.fini then
			return
		end
		for _, g in gerbes do
			g:Emit(14)
		end
		if idees.hublotsEteints then
			allumerHublots(1)
		end
	end

	-- PAS ENCORE VALIDÉ. La dynamo crache plus fort pendant `duree` secondes ; ne bouge pas le couteau.
	function effet.recharger(_self: any, duree: number?)
		if regie.fini or not idees.rechargement then
			return
		end
		gBalais.intensite = 2
		regie:plusTard(duree or 1, function()
			gBalais.intensite = 1
			allumerHublots(1)
		end)
	end

	function effet.avancer(_self: any, dt: number)
		regie:avancer(dt)
	end

	function effet.compter(_self: any)
		return regie:compter()
	end

	function effet.detruire(_self: any)
		regie:detruire()
	end

	effet:eteindre() -- comme les autres armes : rien ne s'allume avant repos() ou tirer()
	return effet
end

return Patin
