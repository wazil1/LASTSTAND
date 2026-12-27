--!strict
-- 52C La Caténaire : éclairs, lueurs et tir. Client seulement. À ranger à côté du ModuleScript « Arc ».
--   local effet = Catenaire.creer(modele)     modele : pièces nommées comme dans recette.py, arme au repos
--   effet:tirer(pointTouche)   effet:repos()   effet:detruire()
-- Trois endroits seulement : fusibles, entre les deux dynamos, bouche. JAMAIS d'éclair sur les tôles.
-- Le premier fusible de chaque côté est grillé : aucun éclair dedans, c'est voulu.

local Arc = require(script.Parent.Arc)

-- Images de effets/textures/. Vide = rendu correct sans image.
local TEXTURES = {
	gaine = "", -- elec_gaine.png
	etincelle = "", -- elec_etincelle.png
}

-- Couleurs de arme.py, converties de linéaire en sRVB.
local APPARENCE: Arc.Apparence = {
	coeur = Color3.fromRGB(206, 231, 255),
	filet = Color3.fromRGB(190, 220, 255),
	gaine = Color3.fromRGB(63, 137, 255),
	textureGaine = TEXTURES.gaine,
}
local LUEUR = Color3.fromRGB(149, 196, 255)

-- Canon : grande pièce fixe qui donne le centre et l'échelle (mesurée dans 52C-catenaire.glb).
local REFERENCE: Arc.Reference = {
	piece = "Canon",
	centre = Vector3.new(0, 0.2552, 0.6939),
	taille = Vector3.new(0.698, 1.12, 4.725),
}

-- PAS ENCORE VALIDÉ PAR L'UTILISATEUR (idées de FINI.md) : tout est éteint par défaut.
export type Animations = {
	dynamosEmballees: boolean?, -- l'arc entre les dynamos s'épaissit avant le tir
	sauts: boolean?, -- l'éclair saute d'un ennemi à l'autre : tirer(cible, suivants)
	fusiblesEteints: boolean?, -- munitions(fraction) éteint les fusibles un à un
	rechargement: boolean?, -- recharger() : étincelles aux fusibles, tout se rallume
}
export type Options = Arc.OptionsCommunes & Animations & { animations: Animations? }

local Catenaire = {}

-- Point de arme.py (x, y, z Blender) vers le repère de l'arme.
local function P(x: number, y: number, z: number): Vector3
	return Vector3.new(-y, z + 0.255, 3.396 - x)
end

local SAUTS = 4 -- éclairs supplémentaires au plus

function Catenaire.creer(modele: Instance, options: Options?)
	local o: Options = options or {}
	local idees: Animations = (o.animations or o) :: any
	local basse = o.qualite == "basse"
	local lent = if basse then 2 else 1
	local regie = Arc.regie(modele, REFERENCE, APPARENCE, o)

	-- `cote` : y de Blender, -1 = droite, 1 = gauche. Les petits filets partent plutôt vers l'extérieur.
	local function reglages(segments: number, rayon: number, amplitude: number, bouts: { number }, filets: number, gros: boolean, cote: number): Arc.Reglages
		local dedans, dehors = 0.10 / 2, 0.18 / 2
		return {
			segments = if basse then math.max(2, segments / 2) else segments,
			methode = "milieu",
			amplitude = Vector3.new(amplitude, amplitude, amplitude),
			rayon = rayon,
			bouts = { bouts[1], (bouts[1] + bouts[2]) / 2, bouts[2] },
			gaine = if gros and not basse then 2.3 else 0,
			branches = if basse then 0 else filets,
			brancheSegments = 2,
			brancheRayon = 0.0045,
			brancheMin = Vector3.new(if cote < 0 then -dedans else -dehors, -0.10, -0.15),
			brancheMax = Vector3.new(if cote < 0 then dehors else dedans, 0.10, 0.025),
			brancheEntiere = false,
			avance = 0,
		}
	end

	local cotes: { number } = {}
	if o.cotes ~= "gauche" then
		table.insert(cotes, -1)
	end
	if o.cotes ~= "droite" then
		table.insert(cotes, 1)
	end

	-- Bouche : électrode, nœud en Y, griffes de droite ; un trait fin entre les griffes de gauche.
	local electrode = regie:attache("Electrode", P(5.66, 0, 0), "Pointe")
	local noeud = regie:attache("Electrode", P(6.32, -0.10, 0), "Noeud")
	local bouche = regie:attache("Electrode", P(6.60, 0, 0), "BoucheEffet")
	local g1 = regie:attache("Bras_Haut", P(6.62, -0.17, 0.30), "Griffe")
	local g2 = regie:attache("Bras_Haut", P(6.62, 0.17, 0.30), "Griffe")
	local g3 = regie:attache("Bras_Bas", P(6.62, -0.17, -0.30), "Griffe")
	local g4 = regie:attache("Bras_Bas", P(6.62, 0.17, -0.30), "Griffe")
	local isolateurHaut = regie:attache("Bras_Haut", P(6.0, 0, 0.80), "Isolateur")
	local isolateurBas = regie:attache("Bras_Bas", P(6.0, 0, -0.80), "Isolateur")

	local centreNoeud = noeud.Position
	local alea = Random.new()
	local gBouche = regie:groupe({
		regie:trait(electrode, noeud, reglages(8, 0.013, 0.07, { 0.5, 1.1 }, 2, true, -1)),
		regie:trait(noeud, g1, reglages(8, 0.016, 0.07, { 1.2, 0.5 }, 2, true, -1)),
		regie:trait(noeud, g3, reglages(8, 0.016, 0.07, { 1.2, 0.5 }, 2, true, -1)),
	}, 0.05 * lent, 0.10 * lent, 0, function()
		-- le nœud tremble : les trois branches se redessinent ensemble, donc restent soudées
		local d = 0.04 * regie.echelle
		noeud.Position = centreNoeud + Vector3.new(alea:NextNumber(-d, d), alea:NextNumber(-d, d), alea:NextNumber(-d, d))
	end)
	local gFins = regie:groupe({
		regie:trait(g2, g4, reglages(8, 0.007, 0.09, { 1, 1 }, 2, false, 1)),
		regie:trait(electrode, isolateurHaut, reglages(8, 0.006, 0.09, { 1, 0.6 }, 1, false, -1)),
		regie:trait(electrode, isolateurBas, reglages(8, 0.006, 0.09, { 1, 0.6 }, 1, false, -1)),
	}, 0.07 * lent, 0.14 * lent, 0)

	-- Fusibles 2 et 3 de chaque côté : un gros trait et un fin dans le verre. Ils suivent la pièce.
	local fusibles: { Arc.Groupe } = {}
	local pieds: { Attachment } = {}
	for _, s in cotes do
		local lettre = if s < 0 then "D" else "G"
		for k = 2, 3 do
			local x = 2.215 + 0.208 * (k - 1)
			local piece = `Fusible_{lettre}{k}`
			local a = regie:attache(piece, P(x - 0.46 * 0.12, s * 0.255, -0.01 + 0.888 * 0.12), "Fusible")
			local b = regie:attache(piece, P(x - 0.46 * 0.64, s * 0.255, -0.01 + 0.888 * 0.64), "Fusible")
			local gros = reglages(8, 0.012, 0.05, { 1, 1 }, 1, true, s)
			local fin = reglages(8, 0.006, 0.05, { 1, 1 }, 0, false, s)
			gros.avance = 0.05 -- devant le verre, derrière les brides
			fin.avance = 0.05
			table.insert(pieds, a)
			table.insert(fusibles, regie:groupe({ regie:trait(a, b, gros), regie:trait(a, b, fin) }, 0.05 * lent, 0.11 * lent, 0))
		end
	end

	-- Dynamos : un gros trait de la grande à la petite, deux fins dans la grande.
	local dynamos: { Arc.Trait } = {}
	for _, s in cotes do
		local piece = if s < 0 then "Couronnes_D" else "Couronnes_G"
		local function entre(x1: number, y1: number, z1: number, x2: number, y2: number, z2: number, r: Arc.Reglages)
			local a = regie:attache(piece, P(x1, s * y1, z1), "Dynamo")
			local b = regie:attache(piece, P(x2, s * y2, z2), "Dynamo")
			table.insert(dynamos, regie:trait(a, b, r))
		end
		entre(3.40, 0.42, 0.03, 3.63, 0.46, -0.17, reglages(4, 0.011, 0.05, { 1, 1 }, 2, true, s))
		entre(3.20, 0.41, 0.20, 2.95, 0.41, 0.47, reglages(4, 0.006, 0.05, { 1, 0.6 }, 1, false, s))
		entre(3.12, 0.41, 0.18, 3.02, 0.41, -0.10, reglages(4, 0.005, 0.05, { 1, 0.6 }, 0, false, s))
	end
	local gDynamos = regie:groupe(dynamos, 0.05 * lent, 0.12 * lent, 0.06)

	-- Lampes : une vingtaine dans Blender, une à la bouche et une par côté ici.
	local lBouche = regie:lampe(noeud, 1.6, 7, LUEUR)
	local lCotes: { Arc.Lampe } = {}
	if not basse then
		for _, s in cotes do
			table.insert(lCotes, regie:lampe(regie:attache("Corps", P(2.85, s * 0.62, 0.20), "LueurCote"), 0.7, 4, LUEUR))
		end
	end

	-- Tir : l'électrode touche les 4 griffes, puis l'éclair part. Mesures en studs.
	local gDecharge = regie:groupe({
		regie:trait(electrode, g2, reglages(8, 0.013, 0.07, { 0.6, 1 }, 0, true, 1)),
		regie:trait(electrode, g4, reglages(8, 0.013, 0.07, { 0.6, 1 }, 0, true, 1)),
	}, 0.03, 0.05, 0)
	gDecharge.intensite = 0
	local largeur = o.largeurTir or 1
	local function reglagesTir(rayon: number): Arc.Reglages
		local r = reglages(16, rayon * largeur, 0, { 0.7, 1 }, 0, true, -1)
		r.gaine = if basse then 0 else 3
		return r
	end
	local tir = regie:nouveauTir(reglagesTir(0.035), 0.18)
	local flash = regie:flash(bouche, APPARENCE.gaine, 1.4 * regie.echelle)

	-- Idées pas encore validées : rien n'est créé tant que l'option est éteinte.
	local sauts: { Arc.Tir } = {}
	if idees.sauts then
		for _ = 1, SAUTS do
			table.insert(sauts, regie:nouveauTir(reglagesTir(0.022), 0.16))
		end
	end
	local gerbes: { ParticleEmitter } = {}
	if idees.rechargement then
		for _, a in pieds do
			table.insert(gerbes, regie:etincelles(a, TEXTURES.etincelle, APPARENCE.gaine, 8 * regie.echelle, 0.14 * regie.echelle))
		end
	end

	local function allumerFusibles(force: number)
		for _, g in fusibles do
			g.intensite = force
			g.prochaine = 0
		end
	end
	local function allumer(force: number)
		for _, g in { gBouche, gFins, gDynamos } do
			g.intensite = force
			g.prochaine = 0
		end
		allumerFusibles(force)
		gDecharge.intensite = 0
		lBouche.force = force
		for _, l in lCotes do
			l.force = force
		end
	end

	local allume = false
	local effet = {}

	-- État des images validées : tous les éclairs vivent.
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

	-- `cible` : point touché dans le monde ; sans cible, tout droit. `suivants` : ennemis d'après (option sauts).
	-- Rend le délai avant le départ, en secondes.
	function effet.tirer(_self: any, cible: Vector3?, suivants: { Vector3 }?): number
		if regie.fini then
			return 0
		end
		if not allume then
			effet:repos()
		end
		local delai = 0
		if idees.dynamosEmballees then
			delai = 0.12
			gDynamos.intensite = 2
			gDynamos.prochaine = 0
			regie:plusTard(0.45, function()
				gDynamos.intensite = 1
			end)
		end
		local function partir()
			local p = bouche.WorldCFrame
			local fin = cible or p.Position + p.LookVector * (o.portee or 60)
			gBouche.intensite = 1.5
			gBouche.prochaine = 0
			gDecharge.intensite = 1
			gDecharge.prochaine = 0
			regie:plusTard(0.12, function()
				gBouche.intensite = 1
				gDecharge.intensite = 0
			end)
			regie:lancer(tir, p.Position, fin, bouche, 0.03)
			regie:pointe(lBouche, 5, 0.18)
			flash:Emit(1)
			if suivants then
				local precedent = fin
				for i, s in sauts do
					local suivant = suivants[i]
					if not suivant then
						break
					end
					local depart = precedent
					regie:plusTard(i * 0.05, function()
						regie:lancer(s, depart, suivant, nil, 0.05)
					end)
					precedent = suivant
				end
			end
		end
		if delai > 0 then
			regie:plusTard(delai, partir)
		else
			partir()
		end
		return delai
	end

	-- PAS ENCORE VALIDÉ. `fraction` : munitions restantes, de 0 à 1.
	function effet.munitions(_self: any, fraction: number)
		if regie.fini or not idees.fusiblesEteints then
			return
		end
		for _, c in { 0, 2 } do -- les deux fusibles vivants d'un même côté
			for k = 1, 2 do
				local g = fusibles[c + k]
				if g then
					g.intensite = if fraction > (k - 1) / 2 then 1 else 0
					g.prochaine = 0
				end
			end
		end
	end

	-- PAS ENCORE VALIDÉ. À appeler quand les fusibles neufs sont en place ; ne bouge aucune pièce.
	function effet.recharger(_self: any)
		if regie.fini or not idees.rechargement then
			return
		end
		for _, g in gerbes do
			g:Emit(8)
		end
		allumerFusibles(1)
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

return Catenaire
