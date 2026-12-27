--!nonstrict
-- 54C AZOTE : gestes de l'arme. Seule la discussion de l'Azote modifie ce fichier. Format : ../CONSIGNES.md
-- Poignee avant : penchee de 34 degres, le bas vers le tireur (axe Blender (-0.56, 0, -0.83), soit (0, -0.83, 0.56) en main).
-- La pose de l'AUG ne penche la main que de 14 degres : gr = V(-20, 0, 0) l'aligne sur la poignee (calcule dans Studio).
-- Creux de la main dans A : 0,12 stud sous le haut de la poignee, a 0,055 a droite de son axe (CENTRE le ramene dessus).
local V = Vector3.new
local AXE = V(0, -0.829, 0.559) -- le long de la poignee avant, vers son pommeau
local CENTRE = V(-0.055, -0.022, -0.033) -- met le creux de la main sur l'axe de la poignee
local PENCHE = V(-20, 0, 0)

-- SORTIE ET RANGEMENT ------------------------------------------------------------------------------------------------
-- Poses hors de l'ecran (l'arme pivote autour de la main droite ; r = lever, tourner, rouler)
local BAS = { p = V(0.1, -0.8, 0.2), r = V(-45, 0, -8) } -- sous l'ecran, pointe vers le bas
local EPAULE = { p = V(0.55, 0.1, 0.7), r = V(80, -10, -18) } -- pointe au ciel, par-dessus l'epaule droite
local RECUL = { p = V(0.2, -0.74, 0.7), r = V(-12, -10, 8) } -- ramenee contre la hanche, prete a piquer
local MONTRE = { p = V(-0.3, 0.3, 0.3), r = V(8, -12, -30) } -- arme couchee : le compresseur face au joueur
-- Main gauche en attente, loin de la poignee (repere de l'arme)
local LOIN = V(-0.3, -0.4, 0.4)
local OUVERTE = { -0.55, -0.5, -0.45, -0.4, -0.6 }

-- Compresseur : volant (Vilebrequin, des deux cotes d'une seule piece) et les deux pistons.
-- Meme sens et meme course que le module d'effets du tir (roblox/studio/effets/modules/54C-azote.luau).
local VERS_AVANT, VERS_ARRIERE, COURSE = V(0, 0.6, -0.8), V(0, 0.6, 0.8), 0.015
-- angle(u) en degres pour u de 0 a 1 entre t0 et t1 ; doit finir sur un tour entier (la piece revient a sa place).
local function compresseur(t0, t1, angle)
	local volant = { axe = V(1, 0, 0), { 0, a = 0 } }
	local avant, arriere = { { 0 } }, { { 0 } }
	local n = math.max(2, math.ceil((t1 - t0) / 0.02))
	for i = 0, n do
		local t = t0 + (t1 - t0) * i / n
		local a = angle(i / n)
		local q = math.rad(a)
		if t > 0 then
			table.insert(volant, { t, a = -a, e = "lineaire" })
			table.insert(avant, { t, p = VERS_AVANT * (COURSE * (math.cos(q) - 1)), e = "lineaire" })
			table.insert(arriere, { t, p = VERS_ARRIERE * (COURSE * math.sin(q)), e = "lineaire" })
		end
	end
	return volant, avant, arriere
end
-- Aiguilles des deux manometres : le cadran de gauche est tourne, pas en miroir, donc l'angle est oppose.
local function aiguilles(cles)
	local d, g = { axe = V(1, 0, 0) }, { axe = V(1, 0, 0) }
	for _, c in cles do
		table.insert(d, { c[1], a = c.a, e = c.e })
		table.insert(g, { c[1], a = c.a and -c.a, e = c.e })
	end
	return d, g
end

-- C : la main gauche lance le volant (3 tours qui ralentissent), la pression monte.
local volC, avC, arC = compresseur(0.5, 1.35, function(u)
	return 1080 * (1 - (1 - u) ^ 2.2)
end)
local aigC, aigCG = aiguilles({ { 0, a = -70 }, { 0.5, a = -70 }, { 1.05, a = 9, e = "sortie" }, { 1.2, a = -3 }, { 1.35, a = 0 } })
-- C, rangement : un tour a l'envers, la pression retombe.
local volCr, avCr, arCr = compresseur(0.05, 0.5, function(u)
	return -360 * (1 - (1 - u) ^ 2)
end)
local aigCr, aigCrG = aiguilles({ { 0, a = 0 }, { 0.08, a = 0 }, { 0.5, a = -70, e = "entree" } })
-- B et D : l'aiguille tressaute au choc.
local aigB, aigBG = aiguilles({ { 0, a = 0 }, { 0.74, a = 0 }, { 0.8, a = 14, e = "sortie" }, { 0.9, a = -5 }, { 1.0, a = 0 } })
local aigD, aigDG = aiguilles({ { 0, a = 0 }, { 0.27, a = 0 }, { 0.33, a = 18, e = "sortie" }, { 0.44, a = -6 }, { 0.56, a = 0 } })

-- RECHARGE (2 s cote serveur : le moteur etire le geste a cette duree) -------------------------------------------------
-- Reperes de l'arme (point Blender (x, y, z) -> (-0,3 y - 0,004 ; 0,3 z + 0,1385 ; 1,252 - 0,3 x)) :
--   reservoir de verre : axe a y = 0,265, de z = 0,54 (avant) a z = 1,13 (cul, cote epaule), rayon 0,07.
local TUBE = 0.51 -- longueur du reservoir (mesuree) : course pour le sortir par l'arriere
local TENIR = V(-0.08, 0, 0.2) -- creux de la main gauche qui tient le bas du tube, depuis son centre
local AUTOUR = V(-56, 0, 0) -- tourne la main gauche pour qu'elle entoure le tube (axe de l'arme)
local SORTI = V(0, 0, TUBE + 0.03)

-- A : deux secousses. A chacune le volant fait un demi-tour et les aiguilles remontent d'un cran.
local aigRA, aigRAG = aiguilles({
	{ 0, a = 0 }, { 0.14, a = 0 }, { 0.42, a = -70, e = "entree" }, { 0.66, a = -70 },
	{ 0.74, a = -25, e = "sortie" }, { 0.9, a = -32 }, { 1.08, a = -32 }, { 1.16, a = 10, e = "sortie" }, { 1.3, a = -4 }, { 1.45, a = 0 },
})
local volRA, avRA, arRA = compresseur(0.66, 1.4, function(u)
	local t = 0.66 + 0.74 * u
	if t < 0.9 then
		return 180 * (1 - (1 - (t - 0.66) / 0.24) ^ 2)
	elseif t < 1.08 then
		return 180
	end
	return 180 + 180 * (1 - (1 - math.min(1, (t - 1.08) / 0.32)) ^ 2)
end)
-- B : la pression tombe quand la cartouche sort, remonte d'un coup quand la neuve est claquee ; le compresseur fait un tour.
local aigRB, aigRBG = aiguilles({
	{ 0, a = 0 }, { 0.5, a = 0 }, { 0.7, a = -70, e = "entree" }, { 1.58, a = -70 },
	{ 1.68, a = 14, e = "sortie" }, { 1.8, a = -5 }, { 2.0, a = 0 },
})
local volRB, avRB, arRB = compresseur(1.58, 2.0, function(u)
	return 360 * (1 - (1 - u) ^ 2)
end)
-- C : une tape, le compresseur s'emballe seul (5 tours qui ralentissent).
local aigRC, aigRCG = aiguilles({
	{ 0, a = 0 }, { 0.1, a = 0 }, { 0.4, a = -70, e = "entree" }, { 0.68, a = -70 },
	{ 1.45, a = 10, e = "sortie" }, { 1.62, a = -4 }, { 1.8, a = 0 },
})
local volRC, avRC, arRC = compresseur(0.68, 1.8, function(u)
	return 1800 * (1 - (1 - u) ^ 2.4)
end)
-- D : deux tours de manivelle a la main (0,5 a 1,3 s), puis un tour en roue libre.
local function angleD(t)
	if t <= 0.5 then
		return 0
	elseif t <= 1.3 then
		return 720 * ((t - 0.5) / 0.8) ^ 1.2
	end
	return 720 + 360 * (1 - (1 - math.min(1, (t - 1.3) / 0.45)) ^ 1.5)
end
local volRD, avRD, arRD = compresseur(0.5, 1.75, function(u)
	return angleD(0.5 + 1.25 * u)
end)
local aigRD, aigRDG = aiguilles({
	{ 0, a = 0 }, { 0.1, a = 0 }, { 0.4, a = -70, e = "entree" }, { 0.5, a = -70 }, { 0.9, a = -30 }, { 1.3, a = 8 },
	{ 1.45, a = -2 }, { 1.62, a = 12, e = "sortie" }, { 1.76, a = -4 }, { 2.0, a = 0 },
})
local MANETON = 0.05 -- rayon du cercle que fait la main sur le volant
local GAUCHE_DU_VOLANT = V(-0.11, 0, 0)
local function manivelle(cles) -- ajoute les cles de la main qui suit le maneton, tous les huitiemes de tour
	for i = 0, 16 do
		local t = 0.5 + 0.8 * (i / 16) ^ (1 / 1.2)
		local q = math.rad(angleD(t))
		table.insert(cles, {
			t, vers = "Vilebrequin", e = "lineaire", ferme = 0.45,
			p = GAUCHE_DU_VOLANT + V(0, MANETON * math.cos(q), -MANETON * math.sin(q)),
			r = V(-18 * math.sin(q), 0, 0),
		})
	end
	return cles
end
local mainRD = manivelle({
	{ 0 },
	{ 0.12, p = V(-0.04, -0.05, 0.04), doigts = OUVERTE },
	{ 0.4, vers = "Vilebrequin", p = GAUCHE_DU_VOLANT + V(-0.05, MANETON + 0.03, 0), doigts = OUVERTE, e = "sortie" },
})
for _, c in { { 1.42, p = V(-0.05, -0.12, 0.05), doigts = OUVERTE }, { 1.58, p = V(0, -0.05, 0.01), doigts = OUVERTE, e = "entree" }, { 1.66, ferme = 0.3 }, { 1.8 } } do
	table.insert(mainRD, c)
end

-- TIR : les aiguilles tressautent a chaque coup (la pression chute, puis revient).
local aigTA, aigTAG = aiguilles({ { 0, a = 0 }, { 0.03, a = -10, e = "entree" }, { 0.14, a = 2 }, { 0.22, a = 0 } })
local aigTB, aigTBG = aiguilles({ { 0, a = 0 }, { 0.04, a = -28, e = "entree" }, { 0.2, a = 4, e = "sortie" }, { 0.28, a = 0 } })
local aigTC, aigTCG = aiguilles({ { 0, a = 0 }, { 0.045, a = -16, e = "entree" }, { 0.16, a = 3 }, { 0.26, a = 0 } })
local aigTD, aigTDG = aiguilles({
	{ 0, a = 0 }, { 0.03, a = -14, e = "entree" }, { 0.08, a = 8 }, { 0.13, a = -7 }, { 0.18, a = 4 }, { 0.23, a = -2 }, { 0.28, a = 0 },
})

-- Poses de l'arme pendant la recharge
local RA = { p = V(-0.15, 0.16, 0), r = V(20, 4, -28) } -- A : levee et couchee, cote gauche vers le joueur
local RB = { p = V(-0.5, 1.12, -0.2), r = V(72, -4, -6) } -- B : dressee pointe au ciel, le cul du reservoir en bas de l'ecran
local RC = { p = V(-0.12, 0.1, -0.02), r = V(10, 6, -32) } -- C : couchee, le compresseur presente
local RD = { p = V(-0.1, 0.2, 0.12), r = V(50, -8, -30) } -- D : pointe au ciel, comme la sortie choisie

return {
	etape = "visee",
	clones = { CartoucheVide = "Azote_Reservoir", CartoucheNeuve = "Azote_Reservoir" },
	choix = { mains = "B", sortie = "B", recharge = "B", tir = "C" }, -- mains : « Je garde la B », 27/12/2026 ; sortie : « b », 27/12 ; recharge : « Je garde la B », 28/12 ; tir : « c », 28/12
	mains = {
		A = { nom = "A  Etat d'avant : main presque droite", droite = 23, gauche = 23, snap = "MainGauche", bas = 0 },
		B = {
			nom = "B  Pleine poigne sur la corde, main penchee",
			droite = 23, gauche = 23, snap = "MainGauche", bas = 0,
			g = CENTRE + AXE * 0.045, gr = PENCHE, doigtsG = 0.35,
		},
		C = {
			nom = "C  Prise basse au pommeau, pouce leve, coude ecarte",
			droite = 23, gauche = 23, snap = "MainGauche", bas = 0,
			g = CENTRE + AXE * 0.13, gr = PENCHE, doigtsG = { 0.3, 0.3, 0.35, 0.4, -0.9 },
			coudeG = V(-0.45, 0.1, 0),
		},
		D = {
			nom = "D  Arme remontee : les deux mains se voient",
			droite = 23, gauche = 23, snap = "MainGauche", bas = 0,
			g = CENTRE, gr = PENCHE, doigtsG = 0.2,
			tenue = { p = V(-0.05, 0.17, 0), r = V(2, 3, -4) },
		},
	},
	sortie = {
		-- A : la plus sobre. Arme lourde : elle monte d'en bas, depasse a peine, s'affaisse un peu en se posant.
		A = {
			nom = "A  Montee lourde : d'en bas, sobre",
			sortir = {
				duree = 0.7, pret = 0.52,
				arme = {
					{ 0, p = BAS.p, r = BAS.r },
					{ 0.36, p = V(0, 0.035, -0.02), r = V(4.5, 0, 1.5), e = "sortie" },
					{ 0.52, p = V(0, -0.025, 0.005), r = V(-1.5, 0, -0.5) },
					{ 0.7 },
				},
				mainG = {
					{ 0, p = LOIN, doigts = OUVERTE },
					{ 0.16, p = LOIN * 0.8, doigts = OUVERTE },
					{ 0.43, p = V(0, -0.025, 0.01), ferme = 0.1, e = "sortie" },
					{ 0.56 },
				},
			},
			ranger = {
				duree = 0.45, garde = true,
				arme = { { 0 }, { 0.1, p = V(0, 0.025, -0.01), r = V(3, 0, 0) }, { 0.45, p = BAS.p, r = BAS.r, e = "entree" } },
				mainG = { { 0 }, { 0.12, p = V(-0.06, -0.08, 0.06), doigts = OUVERTE }, { 0.45, p = LOIN, doigts = OUVERTE } },
			},
		},
		-- B : portee sur l'epaule, pointe au ciel. Elle descend, marque un temps, puis tombe de tout son poids dans la main gauche.
		B = {
			nom = "B  De l'epaule : pointe au ciel, puis elle tombe dans la main",
			sortir = {
				duree = 1.0, pret = 0.84,
				arme = {
					{ 0, p = EPAULE.p, r = EPAULE.r },
					{ 0.34, p = V(0.1, 0.22, 0.15), r = V(52, -8, -20), e = "sortie" },
					{ 0.48, p = V(0.09, 0.225, 0.14), r = V(54, -8, -21) },
					{ 0.74, p = V(0, -0.06, -0.01), r = V(-4.5, 0, 2), e = "entree" },
					{ 0.88, p = V(0, 0.012, 0), r = V(1, 0, -0.5) },
					{ 1.0 },
				},
				mainG = {
					{ 0, p = V(-0.3, -0.25, 0.7), doigts = OUVERTE },
					{ 0.48, p = V(-0.2, -0.15, 0.5), doigts = OUVERTE },
					{ 0.72, p = V(0, -0.05, 0.01), doigts = OUVERTE, e = "entree" },
					{ 0.8, ferme = 0.3 },
					{ 0.92 },
				},
				pieces = { Aiguille = aigB, Aiguille_Gauche = aigBG },
			},
			ranger = {
				duree = 0.58, garde = true,
				arme = {
					{ 0 },
					{ 0.1, p = V(0, -0.02, 0), r = V(-2, 0, 0) },
					{ 0.36, p = V(0.1, 0.22, 0.15), r = V(52, -8, -20), e = "sortie" },
					{ 0.58, p = EPAULE.p, r = EPAULE.r, e = "entree" },
				},
				mainG = { { 0 }, { 0.1, doigts = OUVERTE }, { 0.36, p = V(-0.2, -0.15, 0.5), doigts = OUVERTE }, { 0.58, p = V(-0.3, -0.25, 0.7), doigts = OUVERTE } },
			},
		},
		-- C : la piece vedette. L'arme monte couchee, compresseur face au joueur ; la main gauche lance le volant,
		-- les pistons partent, l'aiguille monte ; puis la main descend prendre la poignee.
		C = {
			nom = "C  Compresseur lance : la main gauche fait partir le volant",
			sortir = {
				duree = 1.35, pret = 1.15,
				arme = {
					{ 0, p = BAS.p, r = BAS.r },
					{ 0.3, p = MONTRE.p, r = MONTRE.r, e = "sortie" },
					{ 0.46, p = MONTRE.p + V(0, 0.01, 0), r = MONTRE.r + V(1, 0, 1) },
					{ 0.53, p = MONTRE.p + V(0.01, -0.03, 0.01), r = MONTRE.r + V(-2, 0, -4), e = "entree" }, -- le coup de main la bouscule
					{ 0.66, p = MONTRE.p, r = MONTRE.r },
					{ 0.92, p = MONTRE.p + V(0, -0.01, 0), r = MONTRE.r + V(0, 0, 2) }, -- elle reste couchee : on voit tourner le volant
					{ 1.15, p = V(0, -0.025, 0), r = V(-1.5, 0, 1.5) },
					{ 1.27, p = V(0, 0.006, 0), r = V(0.4, 0, -0.3) },
					{ 1.35 },
				},
				mainG = {
					{ 0, p = LOIN, doigts = OUVERTE },
					{ 0.3, vers = "Vilebrequin", p = V(-0.14, 0.14, -0.02), doigts = OUVERTE, e = "sortie" },
					{ 0.42, vers = "Vilebrequin", p = V(-0.11, 0.09, -0.03), r = V(10, 0, 0), ferme = -0.2 }, -- la main se pose sur le haut du volant
					{ 0.52, vers = "Vilebrequin", p = V(-0.11, -0.08, 0.04), r = V(-25, 0, 0), ferme = 0.2, e = "entree" }, -- et le lance
					{ 0.64, vers = "Vilebrequin", p = V(-0.2, -0.26, 0.02), r = V(-30, 0, 0), doigts = OUVERTE, e = "sortie" }, -- elle s'ecarte vers le bas
					{ 0.92, vers = "Vilebrequin", p = V(-0.2, -0.3, -0.1), doigts = OUVERTE },
					{ 1.15, p = V(0, -0.03, 0.01), ferme = 0.1 },
					{ 1.27 },
				},
				pieces = { Vilebrequin = volC, Piston_Avant = avC, Piston_Arriere = arC, Aiguille = aigC, Aiguille_Gauche = aigCG },
			},
			ranger = {
				duree = 0.55, garde = true,
				arme = {
					{ 0 },
					{ 0.1, p = V(0, 0.02, -0.01), r = V(2.5, 0, 0) },
					{ 0.55, p = BAS.p, r = BAS.r, e = "entree" },
				},
				mainG = { { 0 }, { 0.12, p = V(-0.06, -0.08, 0.06), doigts = OUVERTE }, { 0.55, p = LOIN, doigts = OUVERTE } },
				pieces = { Vilebrequin = volCr, Piston_Avant = avCr, Piston_Arriere = arCr, Aiguille = aigCr, Aiguille_Gauche = aigCrG },
			},
		},
		-- D : la plus mechante. Ramenee contre la hanche, elle pique droit devant comme un harpon, puis revient se caler.
		D = {
			nom = "D  Coup de harpon : elle pique droit devant, rapide",
			sortir = {
				duree = 0.56, pret = 0.42,
				arme = {
					{ 0, p = RECUL.p, r = RECUL.r },
					{ 0.08, p = RECUL.p + V(0.02, -0.02, 0.07), r = RECUL.r + V(-2, 0, 0) }, -- elan vers l'arriere
					{ 0.27, p = V(-0.02, 0.03, -0.22), r = V(2.5, 2, -3), e = "entree" }, -- le coup
					{ 0.4, p = V(0, -0.015, 0.035), r = V(-1.2, 0, 1), e = "sortie" },
					{ 0.49, p = V(0, 0.004, -0.005) },
					{ 0.56 },
				},
				mainG = { { 0, ferme = 0.3 }, { 0.27, ferme = 0.5 }, { 0.36, ferme = 0.5 }, { 0.5 } },
				pieces = { Aiguille = aigD, Aiguille_Gauche = aigDG },
			},
			ranger = {
				duree = 0.36, garde = true,
				arme = { { 0 }, { 0.08, p = V(0, 0.01, -0.05), r = V(1.5, 0, 0) }, { 0.36, p = RECUL.p, r = RECUL.r, e = "entree" } },
				mainG = { { 0 }, { 0.36, ferme = 0.3 } },
			},
		},
	},
	recharge = {
		-- A : la plus sobre. Aucune main ne lache l'arme : elle se leve couchee, compresseur vers le joueur, et recoit
		-- deux secousses seches vers le bas. A chaque secousse l'azote redescend : le volant fait un demi-tour,
		-- les aiguilles remontent.
		A = {
			nom = "A  Deux secousses : l'azote redescend, la pression remonte",
			recharger = {
				duree = 2.0,
				arme = {
					{ 0 },
					{ 0.14, p = V(0, -0.02, 0.02), r = V(-3, 0, 3) },
					{ 0.42, p = RA.p, r = RA.r, e = "sortie" },
					{ 0.56, p = RA.p + V(0, 0.05, 0.02), r = RA.r + V(5, 0, 0) }, -- elle monte
					{ 0.66, p = RA.p + V(0, -0.09, -0.02), r = RA.r + V(-7, 0, 0), e = "entree" }, -- premiere secousse
					{ 0.8, p = RA.p + V(0, 0.01, 0), r = RA.r + V(1.5, 0, 0), e = "sortie" },
					{ 0.98, p = RA.p + V(0, 0.06, 0.02), r = RA.r + V(6, 0, 0) },
					{ 1.08, p = RA.p + V(0, -0.1, -0.02), r = RA.r + V(-8, 0, 0), e = "entree" }, -- seconde, plus forte
					{ 1.24, p = RA.p + V(0, 0.012, 0), r = RA.r + V(1.5, 0, 0), e = "sortie" },
					{ 1.44, p = RA.p, r = RA.r }, -- le temps de lire l'aiguille
					{ 1.72, p = V(0, -0.025, 0), r = V(-1.5, 0, 1.5) },
					{ 1.86, p = V(0, 0.006, 0), r = V(0.4, 0, -0.3) },
					{ 2.0 },
				},
				mainG = {
					{ 0 },
					{ 0.42, ferme = 0.2 },
					{ 0.66, ferme = 0.55, e = "entree" },
					{ 0.8, ferme = 0.2 },
					{ 1.08, ferme = 0.55, e = "entree" },
					{ 1.24, ferme = 0.2 },
					{ 1.72 },
				},
				pieces = { Vilebrequin = volRA, Piston_Avant = avRA, Piston_Arriere = arRA, Aiguille = aigRA, Aiguille_Gauche = aigRAG },
			},
		},
		-- B : rappelle la sortie choisie. L'arme se dresse pointe au ciel, le dessus vers le joueur ; un coup de pouce
		-- au cul du reservoir, la cartouche d'azote eteinte tombe toute seule ; la main gauche enfile la neuve par
		-- dessous et la claque du plat de la main. Le compresseur repart d'un tour.
		B = {
			nom = "B  Cartouche d'azote : la vide tombe, la neuve claquee par dessous",
			recharger = {
				duree = 2.0,
				arme = {
					{ 0 },
					{ 0.1, p = V(0, -0.02, 0), r = V(-3, 0, 0) },
					{ 0.38, p = RB.p, r = RB.r, e = "sortie" },
					{ 0.5, p = RB.p + V(0, 0.004, 0), r = RB.r + V(0.5, 0, 0) },
					{ 0.56, p = RB.p + V(0, 0.014, 0), r = RB.r + V(1.2, 0, 0), e = "entree" }, -- le coup de pouce la souleve
					{ 0.8, p = RB.p, r = RB.r },
					{ 1.24, p = RB.p + V(0, -0.004, 0), r = RB.r + V(-0.5, 0, 0) },
					{ 1.4, p = RB.p + V(0, 0.02, 0), r = RB.r + V(1.5, 0, 0), e = "entree" }, -- la neuve pousse l'arme
					{ 1.52, p = RB.p, r = RB.r },
					{ 1.59, p = RB.p + V(0, 0.045, 0), r = RB.r + V(3, 0, 0), e = "entree" }, -- la claque
					{ 1.68, p = RB.p + V(0, -0.01, 0), r = RB.r + V(-1, 0, 0) },
					{ 1.9, p = V(0, -0.03, 0), r = V(-2, 0, 1.5), e = "entree" }, -- elle retombe dans la main
					{ 2.0 },
				},
				mainG = {
					{ 0 },
					{ 0.12, p = V(-0.04, -0.05, 0.04), doigts = OUVERTE },
					{ 0.4, vers = "Azote_Reservoir", p = V(-0.13, 0, 0.36), r = AUTOUR, doigts = OUVERTE, e = "sortie" },
					{ 0.5, vers = "Azote_Reservoir", p = V(-0.075, 0, 0.27), r = AUTOUR, ferme = 0.3, e = "entree" }, -- coup de pouce au loquet
					{ 0.62, vers = "Azote_Reservoir", p = V(-0.2, 0, 0.42), r = AUTOUR, doigts = OUVERTE }, -- elle s'ecarte, le tube tombe
					{ 0.84, vers = "Azote_Reservoir", p = V(-0.33, 0, 1.3), r = AUTOUR, ferme = 0.5 }, -- elle descend prendre la neuve
					{ 0.96, vers = "CartoucheNeuve", p = TENIR, r = AUTOUR, ferme = 0.5 },
					{ 1.24, vers = "CartoucheNeuve", p = TENIR, r = AUTOUR, ferme = 0.5 },
					{ 1.4, vers = "CartoucheNeuve", p = TENIR, r = AUTOUR, ferme = 0.5 },
					{ 1.5, vers = "Azote_Reservoir", p = V(-0.02, 0, 0.56), r = AUTOUR, doigts = OUVERTE }, -- elle prend son elan
					{ 1.58, vers = "Azote_Reservoir", p = V(0, 0, 0.28), r = AUTOUR, doigts = OUVERTE, e = "entree" }, -- la claque
					{ 1.68, vers = "Azote_Reservoir", p = V(-0.02, 0, 0.36), r = AUTOUR, doigts = OUVERTE },
					{ 1.92, p = V(0, -0.03, 0.01), ferme = 0.1 },
					{ 2.0 },
				},
				pieces = {
					Azote_Reservoir = { { 0 }, { 0.5, v = 0 }, { 1.6 } },
					CartoucheVide = {
						{ 0 },
						{ 0.5, v = 1 },
						{ 0.56, p = V(0, 0, 0.04), v = 1 },
						{ 0.82, p = V(0.02, 0, 1.4), v = 1, e = "entree" }, -- elle tombe : de plus en plus vite
						{ 0.84, p = V(0.02, 0, 1.4), v = 0 },
					},
					CartoucheNeuve = {
						{ 0 },
						{ 0.94, p = V(-0.25, 0, 1.4) },
						{ 0.96, p = V(-0.25, 0, 1.4), v = 1 },
						{ 1.24, p = SORTI, v = 1, e = "sortie" }, -- dans l'axe, sous le reservoir
						{ 1.4, p = V(0, 0, 0.14), v = 1, e = "entree" },
						{ 1.52, p = V(0, 0, 0.14), v = 1 },
						{ 1.58, p = V(0, 0, 0), v = 1, e = "entree" },
						{ 1.6 },
					},
					Aiguille = aigRB, Aiguille_Gauche = aigRBG,
					Vilebrequin = volRB, Piston_Avant = avRB, Piston_Arriere = arRB,
				},
			},
		},
		-- C : la plus rapide a lire. L'arme se couche, une tape du plat de la main sur le carter, et le compresseur
		-- s'emballe tout seul : cinq tours qui ralentissent, l'arme tremble, les aiguilles remontent.
		C = {
			nom = "C  Une tape : le compresseur s'emballe tout seul",
			recharger = {
				duree = 2.0,
				arme = {
					{ 0 },
					{ 0.16, p = V(0.02, -0.03, 0.03), r = V(-4, 0, 6) },
					{ 0.42, p = RC.p, r = RC.r, e = "sortie" },
					{ 0.62, p = RC.p + V(0, 0.005, 0), r = RC.r + V(0.5, 0, -1) },
					{ 0.7, p = RC.p + V(0.035, -0.02, 0), r = RC.r + V(-2, -4, 7), e = "entree" }, -- la tape la bouscule
					{ 0.86, p = RC.p + V(-0.005, 0.004, 0), r = RC.r + V(0.6, 0.5, -1.2) },
					{ 0.96, p = RC.p + V(0.004, -0.004, 0), r = RC.r + V(-0.6, 0, 0.9), e = "lineaire" }, -- elle tremble
					{ 1.06, p = RC.p + V(-0.004, 0.003, 0), r = RC.r + V(0.5, 0, -0.8), e = "lineaire" },
					{ 1.16, p = RC.p + V(0.003, -0.003, 0), r = RC.r + V(-0.4, 0, 0.6), e = "lineaire" },
					{ 1.28, p = RC.p + V(-0.002, 0.002, 0), r = RC.r + V(0.3, 0, -0.4), e = "lineaire" },
					{ 1.42, p = RC.p, r = RC.r },
					{ 1.7, p = V(0, -0.025, 0), r = V(-1.5, 0, 1.5) },
					{ 1.86, p = V(0, 0.006, 0), r = V(0.4, 0, -0.3) },
					{ 2.0 },
				},
				mainG = {
					{ 0 },
					{ 0.14, p = V(-0.05, -0.04, 0.04), doigts = OUVERTE },
					{ 0.56, vers = "Vilebrequin", p = V(-0.38, 0.14, 0.02), r = V(0, 0, 20), doigts = OUVERTE, e = "sortie" }, -- elan
					{ 0.68, vers = "Vilebrequin", p = V(-0.1, -0.05, 0.1), r = V(0, 0, -10), doigts = OUVERTE, e = "entree" }, -- la tape, sous le volant
					{ 0.84, vers = "Vilebrequin", p = V(-0.3, -0.2, 0.08), doigts = OUVERTE, e = "sortie" },
					{ 1.42, vers = "Vilebrequin", p = V(-0.3, -0.26, 0.02), doigts = OUVERTE },
					{ 1.72, p = V(0, -0.03, 0.01), ferme = 0.1 },
					{ 1.86 },
				},
				pieces = { Vilebrequin = volRC, Piston_Avant = avRC, Piston_Arriere = arRC, Aiguille = aigRC, Aiguille_Gauche = aigRCG },
			},
		},
		-- D : rappelle la sortie choisie. L'arme se dresse pointe au ciel, la main gauche donne deux tours de manivelle
		-- au volant, le volant finit seul, et l'arme retombe de tout son poids dans la main.
		D = {
			nom = "D  Manivelle : pointe au ciel, deux tours de volant a la main",
			recharger = {
				duree = 2.0,
				arme = {
					{ 0 },
					{ 0.1, p = V(0, -0.02, 0), r = V(-3, 0, 0) },
					{ 0.4, p = RD.p, r = RD.r, e = "sortie" },
					{ 0.5, p = RD.p + V(0, 0.004, 0), r = RD.r + V(0.5, 0, 0) },
					{ 0.7, p = RD.p + V(0, -0.006, 0), r = RD.r + V(-1.5, 0, 0), e = "lineaire" }, -- chaque demi-tour la pousse
					{ 0.9, p = RD.p + V(0, 0.006, 0), r = RD.r + V(1.5, 0, 0), e = "lineaire" },
					{ 1.1, p = RD.p + V(0, -0.006, 0), r = RD.r + V(-1.5, 0, 0), e = "lineaire" },
					{ 1.3, p = RD.p + V(0, 0.004, 0), r = RD.r + V(1, 0, 0), e = "lineaire" },
					{ 1.4, p = RD.p + V(-0.005, 0.006, -0.005), r = RD.r + V(1.5, 0, -1) },
					{ 1.62, p = V(0, -0.06, -0.01), r = V(-4.5, 0, 2), e = "entree" }, -- elle tombe dans la main
					{ 1.78, p = V(0, 0.012, 0), r = V(1, 0, -0.5) },
					{ 2.0 },
				},
				mainG = mainRD,
				pieces = { Vilebrequin = volRD, Piston_Avant = avRD, Piston_Arriere = arRD, Aiguille = aigRD, Aiguille_Gauche = aigRDG },
			},
		},
	},
	-- TIR : cadence 0,3 s cote serveur (proposition). Le volant, les pistons et la detente sont deja animes par le module
	-- d'effets a chaque coup : ici, seulement le recul de l'arme, la main gauche et les aiguilles (qu'aucun effet n'anime).
	tir = {
		-- A : la plus sobre. Un coup sec, l'arme revient net, sans depasser.
		A = {
			nom = "A  Sec : un coup net, elle revient sans depasser",
			enVisee = 0.5,
			ressort = { p = V(0, 0.012, 0.07), r = V(2.5, 0, 0), hasard = V(0.3, 0.5, 0.3), raideur = 250, amorti = 24 },
			tir = {
				duree = 0.22,
				mainG = { { 0 }, { 0.03, ferme = 0.25, e = "entree" }, { 0.22 } },
				pieces = { Aiguille = aigTA, Aiguille_Gauche = aigTAG },
			},
		},
		-- B : arme lourde. Gros coup vers l'arriere, la pointe monte, le retour est lent ; les coups rapproches s'additionnent.
		B = {
			nom = "B  Coup de belier : lourd, la pointe monte, retour lent",
			enVisee = 0.6,
			ressort = { p = V(0, 0.03, 0.13), r = V(5, 0, 0), hasard = V(0.4, 0.8, 0.5), raideur = 130, amorti = 14 },
			tir = {
				duree = 0.28,
				mainG = { { 0 }, { 0.04, p = V(0, 0, 0.008), ferme = 0.5, e = "entree" }, { 0.2, ferme = 0.2 }, { 0.28 } },
				pieces = { Aiguille = aigTB, Aiguille_Gauche = aigTBG },
			},
		},
		-- C : le harpon. Le jet tire l'arme en avant (elle pique), puis le recul la ramene, plus loin qu'au depart.
		C = {
			nom = "C  Harpon : elle pique en avant, puis le recul",
			enVisee = 0.5,
			tir = {
				duree = 0.28,
				arme = {
					{ 0 },
					{ 0.045, p = V(0, -0.004, -0.06), r = V(-1.5, 0, 0), e = "entree" },
					{ 0.13, p = V(0, 0.018, 0.075), r = V(3.2, 0, 0), e = "sortie" },
					{ 0.22, p = V(0, -0.004, -0.006), r = V(-0.4, 0, 0) },
					{ 0.28 },
				},
				mainG = { { 0 }, { 0.045, ferme = 0.45, e = "entree" }, { 0.15, ferme = 0.3 }, { 0.28 } },
				pieces = { Aiguille = aigTC, Aiguille_Gauche = aigTCG },
			},
		},
		-- D : le froid. Petit recul, mais l'arme vrille et vibre apres chaque coup, comme un marteau-piqueur.
		D = {
			nom = "D  Frisson : elle vrille et vibre apres chaque coup",
			enVisee = 0.4,
			ressort = { p = V(0, 0.008, 0.045), r = V(1.5, 0, -5), hasard = V(0.5, 1.2, 2.5), raideur = 260, amorti = 9 },
			tir = {
				duree = 0.28,
				mainG = { { 0 }, { 0.03, ferme = 0.4, e = "entree" }, { 0.1, ferme = 0.15 }, { 0.16, ferme = 0.35 }, { 0.28 } },
				pieces = { Aiguille = aigTD, Aiguille_Gauche = aigTDG },
			},
		},
	},
	-- VISEE (clic droit) : deplacement de l'arme. Le nuage de bouche sort a la pointe : plus la pointe est basse ou
	-- ecartee du point de visee, moins il cache la cible.
	visee = {
		A = { nom = "A  Au centre, sous le point : la pointe juste sous la cible", p = V(-0.8, 0.3, 0.1), r = V(-2, -4, 0) },
		B = { nom = "B  Epaulee a droite : remontee, le centre reste libre", p = V(-0.42, 0.26, 0.16), r = V(-1, -3, 0) },
		C = { nom = "C  Couchee : arme penchee, le compresseur vers toi", p = V(-0.62, 0.3, 0.12), r = V(-1, -4, 28) },
		D = { nom = "D  Basse : elle descend et se serre, toute la cible degagee", p = V(-0.3, -0.06, 0.22), r = V(2, -2, 0) },
	},
}
