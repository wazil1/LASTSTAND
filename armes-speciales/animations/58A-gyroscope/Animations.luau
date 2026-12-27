--!nonstrict
-- 58A GYROSCOPE, base et amelioree : gestes de l'arme. Seule la discussion du Gyroscope modifie ce fichier. Format : ../CONSIGNES.md
-- Regle de l'utilisateur : arme de poing tenue a UNE main (pas de main gauche au repos). Griffes fixes.
local V = Vector3.new
-- Place d'origine de l'arme a l'ecran : p = V(0.3, -0.3, -0.45). Mains B (validee le 27/12) la remonte pour montrer la main.
local POIGNE = { 0.1, 0.25, 0.3, 0.35, 0.2 } -- index pose sur la detente, les autres doigts serres sur la poignee
local LONG = { -0.45, 0.25, 0.3, 0.35, 0.2 } -- index tendu le long de l'arme, hors de la detente
local SERRE = { 0.15, 0.5, 0.55, 0.6, 0.4 } -- la main se crispe
local OUVERTE = { -0.5, -0.5, -0.45, -0.4, -0.55 } -- main ouverte sous l'arme (version amelioree : l'arme flotte)

-- SORTIE ET RANGEMENT ------------------------------------------------------------------------------------------------
-- Poses hors de l'ecran (l'arme pivote autour de la main droite ; p et r s'ajoutent a la tenue)
local BAS = { p = V(0.12, -1.6, 0.15), r = V(-40, 0, -10) } -- sous l'ecran, bouche vers le bas
local HANCHE = { p = V(1.25, -1.15, 0.4), r = V(-30, 10, -80) } -- en bas a droite, couchee sur le flanc, comme sortie d'un etui
local FOND = { p = V(0.05, -1.8, 0.1), r = V(-24, 0, 0) } -- droit sous l'ecran
local SOL = { p = V(0.25, -2.4, 0.3), r = V(5, 0, -20) } -- sous l'ecran, deja presque a plat
local HAUT = { p = V(-0.1, 0.05, -0.15), r = V(42, -5, -12) } -- garde haute : bouche vers le ciel, roue face au joueur

-- Anneaux du gyroscope : ils arrivent lances et se calent. sens = -1 : a l'envers (version amelioree).
local AXE_EXT = V(0, 1, 0) -- anneau exterieur : axe vertical, par le centre de la roue
local AXE_INT = V(-0.58, 0, -0.81) -- anneau interieur : axe couche, porte par l'anneau exterieur
local function anneaux(tours, cale, duree, sens)
	return {
		Anneau_Ext = { axe = AXE_EXT, { 0, a = -360 * tours * sens }, { cale, a = 0, e = "sortie" }, { duree, a = 0 } },
		Anneau_Int = { axe = AXE_INT, { 0, a = 360 * (tours + 0.5) * sens }, { cale + 0.05, a = 0, e = "sortie" }, { duree, a = 0 } },
		Bague_1 = { axe = V(0, 0, 1), { 0, a = 360 * sens }, { cale, a = 0, e = "sortie" }, { duree, a = 0 } },
		Bague_2 = { axe = V(0, 0, 1), { 0, a = -360 * sens }, { cale, a = 0, e = "sortie" }, { duree, a = 0 } },
	}
end
-- Fin de sortie. Base : l'arme depasse, redescend et se pose. Amelioree : elle flotte au-dessus de la main ouverte, qui la rattrape.
local D = V(0, -0.2, 0.04) -- la main reste sous l'arme qui flotte
local function finir(arme, main, t, plus)
	if plus then
		table.insert(arme, { t + 0.16, p = V(0, 0.2, 0), r = V(3, 12, -9) })
		table.insert(arme, { t + 0.36, p = V(0, 0.17, 0), r = V(1, -6, 6) })
		table.insert(arme, { t + 0.44, p = V(0, -0.015, 0.004), r = V(-1, 0, 0), e = "entree" })
		table.insert(arme, { t + 0.54 })
		table.clear(main)
		table.insert(main, { 0, p = D, doigts = OUVERTE })
		table.insert(main, { t + 0.38, p = D * 0.85, doigts = OUVERTE })
		table.insert(main, { t + 0.45, p = V(0, 0.004, 0), doigts = SERRE, e = "entree" })
		table.insert(main, { t + 0.56 })
		return t + 0.58
	end
	table.insert(arme, { t + 0.12, p = V(0, -0.018, 0.006), r = V(-1.5, 0, -0.5) })
	table.insert(arme, { t + 0.24 })
	table.insert(main, { t + 0.05, doigts = LONG })
	table.insert(main, { t + 0.17 })
	return t + 0.24
end
local function ranger(vers, duree, plus, pieces)
	if plus then -- la main s'ouvre, l'arme monte toute seule, puis tombe
		return {
			duree = duree + 0.2, garde = true, pieces = pieces,
			arme = { { 0 }, { 0.16, p = V(0, 0.18, 0), r = V(2, 8, -8) }, { 0.27, p = V(0, 0.2, 0), r = V(2, 12, -3) }, { duree + 0.2, p = vers.p, r = vers.r, e = "entree" } },
			mainD = { { 0 }, { 0.1, p = D * 0.3, doigts = OUVERTE }, { 0.2, p = D, doigts = OUVERTE }, { duree + 0.2, p = V(0.1, -0.25, 0.2), doigts = OUVERTE } },
		}
	end
	return {
		duree = duree, garde = true, pieces = pieces,
		arme = { { 0 }, { 0.08, p = V(0, 0.03, -0.01), r = V(4, 0, 0) }, { duree, p = vers.p, r = vers.r, e = "entree" } },
		mainD = { { 0 }, { 0.06, doigts = LONG }, { duree, doigts = LONG } },
	}
end
local function sortie(nom, nomPlus, plus, depart, cles, cale, vers, tRanger, tours)
	local arme = { { 0, p = depart.p, r = depart.r } }
	for _, k in cles do
		table.insert(arme, k)
	end
	local main = { { 0, doigts = LONG } }
	local duree = finir(arme, main, cles[#cles][1], plus)
	local sens = if plus then -1 else 1
	local t = if plus then tours * 1.5 else tours
	local fin = tRanger + (if plus then 0.2 else 0)
	return {
		nom = if plus then nomPlus else nom,
		sortir = { duree = duree, pret = duree - 0.12, arme = arme, mainD = main, pieces = anneaux(t, math.min(cale, duree - 0.1), duree, sens) },
		ranger = ranger(vers, tRanger, plus, {
			Anneau_Ext = { axe = AXE_EXT, { 0, a = 0 }, { fin, a = 140 * sens, e = "sortie" } },
			Anneau_Int = { axe = AXE_INT, { 0, a = 0 }, { fin, a = -200 * sens, e = "sortie" } },
		}),
	}
end
local function sorties(plus)
	return {
		-- A : la plus sobre. D'en bas, courte, depasse un peu et se pose.
		A = sortie("Montee seche : d'en bas, courte", "Montee seche, puis elle flotte et la main la rattrape", plus, BAS, {
			{ 0.26, p = V(0, 0.05, -0.03), r = V(6, 0, 2.5), e = "sortie" },
		}, 0.3, BAS, 0.36, 0.5),
		-- B : sortie de l'etui. L'arme arrive couchee par la droite, un coup de poignet la redresse.
		B = sortie("Degaine de la hanche : couchee, puis coup de poignet", "Degaine de la hanche, puis elle flotte", plus, HANCHE, {
			{ 0.2, p = V(0.28, -0.26, 0.08), r = V(-8, 6, -50), e = "sortie" },
			{ 0.36, p = V(-0.02, 0.03, -0.02), r = V(3, -2, 8) },
		}, 0.4, HANCHE, 0.4, 0.75),
		-- C : la roue vedette. Montee lente et lourde, les anneaux tournent a toute vitesse puis se calent d'un coup.
		C = sortie("Reveil du gyroscope : montee lente, les anneaux se calent", "Reveil du gyroscope a l'envers, puis elle flotte", plus, FOND, {
			{ 0.5, p = V(0, 0.02, 0), r = V(2, 0, 0), e = "sortie" },
			{ 0.62, p = V(0, -0.03, 0.02), r = V(-3, 0, 0), e = "entree" },
			{ 0.7, p = V(0, 0.012, -0.005), r = V(1.2, 0, 0) },
		}, 0.6, FOND, 0.5, 3),
		-- D : la plus demonstrative. Garde haute, bouche au ciel, une pose, puis l'arme s'abat sur la cible.
		D = sortie("Garde haute : bouche au ciel, puis elle s'abat", "Garde haute, elle s'abat, puis elle flotte", plus, SOL, {
			{ 0.26, p = HAUT.p, r = HAUT.r, e = "sortie" },
			{ 0.4, p = HAUT.p + V(0, 0.015, 0), r = HAUT.r + V(2, 0, 0) },
			{ 0.5, p = V(0, -0.04, -0.03), r = V(-6, 0, 1), e = "entree" },
			{ 0.56, p = V(0, 0.02, 0), r = V(3, 0, 0) },
		}, 0.5, SOL, 0.42, 1),
	}
end

-- RECHARGE (2 s cote serveur : proposition ; le moteur etire le geste a cette duree)
-- Reperes de l'arme (studs a l'ecran, mesures au banc) : roue (0, 0.32, 0.44) = attache TrouNoir, prise (0, -0.31, 0.67) = MainDroite,
-- ressort sous le tube vers (0, 0.07, -0.26), talon de la poignee vers (0, -0.79, 0.9), bouche (0, 0.30, -0.95).
-- Main gauche : absente au repos (rangee sous l'ecran, voir mains.B), elle ne vient que pendant un geste.
local function euler(r)
	return CFrame.fromEulerAnglesYXZ(math.rad(r.X), math.rad(r.Y), math.rad(r.Z))
end
local MG = "MainDroite" -- point d'appui des cles de la main gauche : elles suivent l'arme
local RANGEE = V(-0.6, -1.3, 0.35) -- main gauche sous l'ecran, depuis la prise
local PLATE = { -0.6, -0.6, -0.55, -0.5, -0.3 } -- paume ouverte, doigts tendus
local PINCE = { 0.5, 0.45, 0.1, 0, 0.55 } -- pouce, index et majeur pincent la tige
local DEMI = { 0.15, 0.2, 0.2, 0.2, 0.1 }
local function lancer(t0, t1, n, sens) -- les anneaux partent a t0 et se calent a t1, apres n tours
	return {
		Anneau_Ext = { axe = AXE_EXT, { 0, a = 0 }, { t0, a = 0 }, { t1 - 0.07, a = (360 * n + 16) * sens, e = "sortie" }, { t1, a = 360 * n * sens, e = "entree" }, { 2, a = 360 * n * sens } },
		Anneau_Int = { axe = AXE_INT, { 0, a = 0 }, { t0, a = 0 }, { t1 - 0.02, a = -(360 * (n + 1) + 16) * sens, e = "sortie" }, { t1 + 0.05, a = -360 * (n + 1) * sens, e = "entree" }, { 2, a = -360 * (n + 1) * sens } },
		Bague_1 = { axe = V(0, 0, 1), { 0, a = 0 }, { t0, a = 0 }, { t1, a = 720 * sens, e = "sortie" }, { 2, a = 720 * sens } },
		Bague_2 = { axe = V(0, 0, 1), { 0, a = 0 }, { t0, a = 0 }, { t1, a = -720 * sens, e = "sortie" }, { 2, a = -720 * sens } },
	}
end
local function retour(arme, t) -- l'arme revient a sa place : depasse un peu, se pose
	table.insert(arme, { t, p = V(0.01, -0.028, 0.01), r = V(-2.6, -0.5, 2), e = "entree" })
	table.insert(arme, { t + 0.13, p = V(0, 0.007, 0), r = V(0.7, 0, -0.5) })
	table.insert(arme, { 2 })
	return arme
end
local function avec(base, plus)
	for nom, piste in plus do
		base[nom] = piste
	end
	return base
end
local PRES = { p = V(-0.3, 0.06, 0.12), r = V(4, 28, -20) } -- la roue presentee de trois quarts
local LEVEE = { p = V(-0.22, 0.2, 0.08), r = V(26, 18, -12) } -- bouche relevee : le ressort sous le tube se voit
local DRESSEE = { p = V(-0.22, 0.4, 0.05), r = V(46, 12, -8) } -- arme dressee : le talon de la poignee vient en avant
local TIRE = V(0, -0.048, 0.12) -- course de la tige du ressort, vers l'arriere
local PRISE_RESSORT = V(-0.07, 0.3, -0.92) -- creux de la main gauche sous la tige, depuis la prise
local SOUS_TALON = V(0, -0.56, 0.22)
local recharges = {
	A = {
		nom = "Coup de poignet : la roue a plat, les anneaux repartent",
		recharger = {
			duree = 2,
			arme = retour({
				{ 0 },
				{ 0.16, p = V(0.02, -0.04, 0.02), r = V(-4, -3, 9) },
				{ 0.32, p = V(-0.16, 0.1, 0.05), r = V(8, 14, -64), e = "sortie" },
				{ 0.46, p = V(-0.15, 0.085, 0.05), r = V(6, 12, -55) },
				{ 1.2, p = V(-0.14, 0.09, 0.05), r = V(7, 13, -57) },
			}, 1.44),
			mainD = { { 0 }, { 0.16, doigts = SERRE }, { 0.34, doigts = LONG }, { 1.3, doigts = LONG }, { 1.5, doigts = SERRE }, { 1.75 }, { 2 } },
			pieces = lancer(0.2, 1.42, 3, 1),
		},
	},
	B = {
		nom = "Relancee a la main : la paume fouette l'anneau",
		recharger = {
			duree = 2,
			arme = retour({
				{ 0 },
				{ 0.34, p = PRES.p, r = PRES.r, e = "sortie" },
				{ 0.6, p = PRES.p + V(0, 0.01, 0), r = PRES.r + V(1, 1, 0) },
				{ 0.7, p = PRES.p + V(0.02, -0.02, 0.04), r = PRES.r + V(-2, -5, 3), e = "entree" },
				{ 0.9, p = PRES.p, r = PRES.r },
				{ 1.5, p = PRES.p + V(0, 0.005, 0), r = PRES.r },
			}, 1.74),
			mainG = {
				{ 0, vers = MG, p = RANGEE, doigts = PLATE },
				{ 0.3, vers = "TrouNoir", p = V(-0.5, -0.5, -0.2), doigts = PLATE },
				{ 0.56, vers = "TrouNoir", p = V(-0.12, 0.05, -0.36), doigts = PLATE },
				{ 0.62, vers = "TrouNoir", p = V(-0.14, 0.04, -0.34), doigts = DEMI },
				{ 0.72, vers = "TrouNoir", p = V(-0.46, -0.06, -0.26), doigts = DEMI, e = "entree" },
				{ 0.96, vers = "TrouNoir", p = V(-0.7, -0.4, -0.1), doigts = DEMI, e = "sortie" },
				{ 1.3, vers = MG, p = RANGEE, doigts = DEMI },
				{ 2, vers = MG, p = RANGEE },
			},
			pieces = lancer(0.63, 1.66, 4, 1),
		},
	},
	C = {
		nom = "Armer le ressort : la main tire la tige et lache",
		recharger = {
			duree = 2,
			arme = retour({
				{ 0 },
				{ 0.38, p = LEVEE.p, r = LEVEE.r, e = "sortie" },
				{ 0.75, p = LEVEE.p, r = LEVEE.r },
				{ 1.05, p = LEVEE.p + V(0.01, -0.03, 0.05), r = LEVEE.r + V(-3, 0, -2), e = "sortie" },
				{ 1.2, p = LEVEE.p + V(0.01, -0.032, 0.052), r = LEVEE.r + V(-3, 0, -2) },
				{ 1.27, p = LEVEE.p + V(-0.01, 0.03, -0.07), r = LEVEE.r + V(5, 0, 2), e = "entree" },
				{ 1.45, p = LEVEE.p, r = LEVEE.r },
				{ 1.62, p = LEVEE.p, r = LEVEE.r },
			}, 1.82),
			mainG = {
				{ 0, vers = MG, p = RANGEE, doigts = PLATE },
				{ 0.35, vers = MG, p = PRISE_RESSORT + V(-0.3, -0.6, 0.3), doigts = PLATE },
				{ 0.66, vers = MG, p = PRISE_RESSORT + V(-0.02, -0.04, 0), doigts = PLATE },
				{ 0.75, vers = MG, p = PRISE_RESSORT, doigts = PINCE },
				{ 1.05, vers = MG, p = PRISE_RESSORT + TIRE, doigts = PINCE, e = "sortie" },
				{ 1.2, vers = MG, p = PRISE_RESSORT + TIRE, doigts = PINCE },
				{ 1.26, vers = MG, p = PRISE_RESSORT + TIRE + V(-0.04, -0.05, 0.03), doigts = PLATE },
				{ 1.45, vers = MG, p = PRISE_RESSORT + V(-0.2, -0.4, 0.3), doigts = DEMI },
				{ 1.75, vers = MG, p = RANGEE, doigts = DEMI },
				{ 2, vers = MG, p = RANGEE },
			},
			pieces = avec(lancer(1.22, 1.8, 1, 1), {
				Ressort = { { 0 }, { 0.75 }, { 1.05, p = TIRE, e = "sortie" }, { 1.2, p = TIRE }, { 1.25, p = TIRE * -0.12, e = "entree" }, { 1.33 }, { 2 } },
			}),
		},
	},
	D = {
		nom = "Claque sous la poignee : comme un chargeur qu'on enfonce",
		recharger = {
			duree = 2,
			arme = retour({
				{ 0 },
				{ 0.36, p = DRESSEE.p, r = DRESSEE.r, e = "sortie" },
				{ 0.66, p = DRESSEE.p + V(0, -0.012, 0), r = DRESSEE.r },
				{ 0.72, p = DRESSEE.p + V(0, 0.07, -0.01), r = DRESSEE.r + V(4, 0, 0), e = "entree" },
				{ 0.92, p = DRESSEE.p + V(0, -0.01, 0), r = DRESSEE.r + V(-1, 0, 0) },
				{ 1.05, p = DRESSEE.p, r = DRESSEE.r },
				{ 1.45, p = DRESSEE.p, r = DRESSEE.r },
			}, 1.74),
			mainG = {
				{ 0, vers = MG, p = RANGEE, doigts = PLATE },
				{ 0.4, vers = MG, p = SOUS_TALON + V(-0.1, -0.4, 0.1), doigts = PLATE },
				{ 0.62, vers = MG, p = SOUS_TALON + V(-0.03, -0.3, 0.05), doigts = PLATE },
				{ 0.7, vers = MG, p = SOUS_TALON, doigts = PLATE, e = "entree" },
				{ 0.82, vers = MG, p = SOUS_TALON + V(0, -0.02, 0), doigts = PLATE },
				{ 1.05, vers = MG, p = SOUS_TALON + V(-0.1, -0.3, 0.1), doigts = DEMI },
				{ 1.4, vers = MG, p = RANGEE, doigts = DEMI },
				{ 2, vers = MG, p = RANGEE },
			},
			pieces = avec(lancer(0.7, 1.6, 3, 1), {
				Chainette = { { 0 }, { 0.7 }, { 0.8, r = V(28, 0, 0) }, { 0.97, r = V(-18, 0, 0) }, { 1.14, r = V(10, 0, 0) }, { 1.32, r = V(-5, 0, 0) }, { 1.5 }, { 2 } },
				Ressort = { { 0 }, { 0.7 }, { 0.75, p = TIRE * 0.5, e = "entree" }, { 0.9, p = TIRE * -0.08 }, { 1 }, { 2 } },
			}),
		},
	},
}

-- GYROSCOPE + : l'arme quitte la main et flotte ; la main gauche agit a distance, sans jamais la toucher. Anneaux a l'envers.
local RD = CFrame.Angles(math.rad(3), math.rad(5), 0) * euler(V(-3, 0, 0)) -- orientation de l'arme en main (tenue B)
local OC = RD * V(0, 0.31, -0.67) -- du creux de la main droite au centre de l'arme
local DM = V(0, -0.05, 0.02) -- la main ouverte attend un peu plus bas que sa place
local LEVE = V(0, 0.2, 0) -- hauteur du flottement
-- L'arme va en (p, r) mais la main droite ne la suit pas : elle reste ou elle etait (ancre = { p, r } de l'arme au moment du lacher).
local function flot(arme, main, t, p, r, e, ancre, doigts)
	local inv = RD:Inverse() * euler(r):Inverse()
	local rx, ry, rz = (inv * euler(ancre and ancre.r or V(0, 0, 0)) * RD):ToEulerAnglesYXZ()
	table.insert(arme, { t, p = p, r = r, e = e })
	table.insert(main, { t, p = inv * ((ancre and ancre.p or V(0, 0, 0)) + DM - p), r = V(math.deg(rx), math.deg(ry), math.deg(rz)), doigts = doigts or OUVERTE, e = e })
end
local function prendre(arme, main, t) -- l'arme retombe dans la main, qui se referme
	table.insert(arme, { t, p = V(0, -0.016, 0.004), r = V(-1.2, 0, 0), e = "entree" })
	table.insert(arme, { t + 0.12, p = V(0, 0.005, 0), r = V(0.5, 0, 0) })
	table.insert(arme, { 2 })
	table.insert(main, { t + 0.01, p = V(0, 0.004, 0), doigts = SERRE, e = "entree" })
	table.insert(main, { t + 0.14 })
	table.insert(main, { 2 })
end
local function plusA() -- toupie : un tour complet a plat, autour de son centre
	local arme, main = { { 0 } }, { { 0 } }
	flot(arme, main, 0.1, V(0, 0.05, 0), V(2, 0, -4))
	local t0, t1, n = 0.24, 1.36, 16
	for i = 0, n do
		local u = i / n
		local a = 360 * (u * u * (3 - 2 * u))
		local rot = euler(V(0, a, 0))
		local p = LEVE + OC - rot * OC
		table.insert(arme, { t0 + (t1 - t0) * u, p = p, r = V(0, a, 0), e = if i == 0 then nil else "lineaire" })
		table.insert(main, { t0 + (t1 - t0) * u, p = RD:Inverse() * (rot:Inverse() * (DM - p)), r = V(0, -a, 0), doigts = OUVERTE, e = if i == 0 then nil else "lineaire" })
	end
	local T = V(0, 360, 0)
	table.insert(arme, { 1.5, p = LEVE + V(0, 0.015, 0), r = T + V(1, 0, 2) })
	table.insert(main, { 1.5, p = RD:Inverse() * (DM - LEVE), r = -T, doigts = OUVERTE })
	table.insert(arme, { 1.7, p = V(0, -0.016, 0.004), r = T + V(-1.2, 0, 0), e = "entree" })
	table.insert(main, { 1.71, p = V(0, 0.004, 0), r = -T, doigts = SERRE, e = "entree" })
	table.insert(arme, { 1.84, p = V(0, 0.005, 0), r = T })
	table.insert(main, { 1.86, r = -T })
	table.insert(arme, { 1.99, r = T })
	table.insert(main, { 1.99, r = -T })
	table.insert(arme, { 2, e = "sec" }) -- 360 degres = 0 : le saut ne se voit pas
	table.insert(main, { 2, e = "sec" })
	return { duree = 2, arme = arme, mainD = main, mainG = "CACHER", pieces = lancer(0.2, 1.5, 4, -1) }
end
local function plusB() -- la main passe pres de la roue sans la toucher
	local arme, main = { { 0 } }, { { 0 } }
	local h = PRES.p + LEVE
	flot(arme, main, 0.14, V(0, 0.05, 0), V(1, 2, -3))
	flot(arme, main, 0.38, h, PRES.r, "sortie")
	flot(arme, main, 0.6, h + V(0, 0.012, 0), PRES.r + V(1, 1, 0))
	flot(arme, main, 0.74, h + V(0.01, -0.01, 0.02), PRES.r + V(-2, -7, 6), "entree")
	flot(arme, main, 0.98, h, PRES.r + V(1, 2, -2))
	flot(arme, main, 1.45, h + V(0, 0.012, 0), PRES.r)
	flot(arme, main, 1.66, V(0, 0.08, 0), V(1, 4, -3))
	prendre(arme, main, 1.77)
	local e = V(-0.12, 0, -0.03) -- ecart : la main ne touche pas
	return {
		duree = 2, arme = arme, mainD = main,
		mainG = {
			{ 0, vers = MG, p = RANGEE, doigts = PLATE },
			{ 0.32, vers = "TrouNoir", p = V(-0.5, -0.5, -0.2), doigts = PLATE },
			{ 0.58, vers = "TrouNoir", p = V(-0.12, 0.05, -0.36) + e, doigts = PLATE },
			{ 0.64, vers = "TrouNoir", p = V(-0.14, 0.04, -0.34) + e, doigts = PLATE },
			{ 0.76, vers = "TrouNoir", p = V(-0.46, -0.06, -0.26) + e, doigts = PLATE, e = "entree" },
			{ 1.0, vers = "TrouNoir", p = V(-0.7, -0.4, -0.1), doigts = DEMI, e = "sortie" },
			{ 1.34, vers = MG, p = RANGEE, doigts = DEMI },
			{ 2, vers = MG, p = RANGEE },
		},
		pieces = lancer(0.65, 1.66, 4, -1),
	}
end
local function plusC() -- le ressort s'arme tout seul : la main tire dans le vide, sous l'arme
	local arme, main = { { 0 } }, { { 0 } }
	local h = LEVEE.p + LEVE
	local bas = PRISE_RESSORT + V(-0.03, -0.17, 0.02)
	flot(arme, main, 0.14, V(0, 0.05, 0), V(2, 1, -2))
	flot(arme, main, 0.4, h, LEVEE.r, "sortie")
	flot(arme, main, 0.75, h + V(0, 0.01, 0), LEVEE.r)
	flot(arme, main, 1.05, h + V(0.01, -0.04, 0.05), LEVEE.r + V(-4, 0, -2), "sortie")
	flot(arme, main, 1.2, h + V(0.01, -0.042, 0.052), LEVEE.r + V(-4, 0, -2))
	flot(arme, main, 1.28, h + V(-0.01, 0.07, -0.06), LEVEE.r + V(7, 3, 3), "entree")
	flot(arme, main, 1.5, h, LEVEE.r + V(0, 1, 0))
	flot(arme, main, 1.66, V(0, 0.08, 0), V(3, 2, -2))
	prendre(arme, main, 1.78)
	return {
		duree = 2, arme = arme, mainD = main,
		mainG = {
			{ 0, vers = MG, p = RANGEE, doigts = PLATE },
			{ 0.36, vers = MG, p = bas + V(-0.3, -0.5, 0.3), doigts = PLATE },
			{ 0.66, vers = MG, p = bas, doigts = PLATE },
			{ 0.75, vers = MG, p = bas, doigts = SERRE },
			{ 1.05, vers = MG, p = bas + TIRE * 1.2, doigts = SERRE, e = "sortie" },
			{ 1.2, vers = MG, p = bas + TIRE * 1.2, doigts = SERRE },
			{ 1.26, vers = MG, p = bas + TIRE * 1.2 + V(-0.04, -0.05, 0.03), doigts = PLATE },
			{ 1.45, vers = MG, p = bas + V(-0.2, -0.4, 0.3), doigts = DEMI },
			{ 1.75, vers = MG, p = RANGEE, doigts = DEMI },
			{ 2, vers = MG, p = RANGEE },
		},
		pieces = avec(lancer(1.22, 1.8, 2, -1), {
			Ressort = { { 0 }, { 0.75 }, { 1.05, p = TIRE, e = "sortie" }, { 1.2, p = TIRE }, { 1.25, p = TIRE * -0.12, e = "entree" }, { 1.33 }, { 2 } },
		}),
	}
end
local function plusD() -- la paume claque dans le vide sous le talon : l'arme bondit hors de la main, flotte, retombe dedans
	local arme = { { 0 }, { 0.36, p = DRESSEE.p, r = DRESSEE.r, e = "sortie" }, { 0.66, p = DRESSEE.p + V(0, -0.012, 0), r = DRESSEE.r } }
	local main = { { 0 }, { 0.66 } }
	flot(arme, main, 0.74, DRESSEE.p + V(0, 0.1, -0.01), DRESSEE.r + V(2, 4, 0), "entree", DRESSEE)
	flot(arme, main, 0.98, DRESSEE.p + V(0, 0.3, 0), DRESSEE.r + V(-20, 34, -6), "sortie", DRESSEE)
	flot(arme, main, 1.2, DRESSEE.p + V(0, 0.31, 0), DRESSEE.r + V(-22, 44, -4), nil, DRESSEE)
	flot(arme, main, 1.42, DRESSEE.p + V(0, 0.03, 0), DRESSEE.r + V(-2, 3, 0), "entree", DRESSEE)
	table.insert(arme, { 1.46, p = DRESSEE.p + V(0, -0.014, 0), r = DRESSEE.r + V(-1.5, 0, 0), e = "entree" })
	table.insert(arme, { 1.6, p = DRESSEE.p, r = DRESSEE.r })
	table.insert(main, { 1.47, doigts = SERRE, e = "entree" })
	table.insert(main, { 1.62 })
	table.insert(main, { 2 })
	local sous = SOUS_TALON + V(0, -0.11, 0)
	return {
		duree = 2, arme = retour(arme, 1.78), mainD = main,
		mainG = {
			{ 0, vers = MG, p = RANGEE, doigts = PLATE },
			{ 0.4, vers = MG, p = sous + V(-0.1, -0.4, 0.1), doigts = PLATE },
			{ 0.62, vers = MG, p = sous + V(-0.03, -0.3, 0.05), doigts = PLATE },
			{ 0.7, vers = MG, p = sous, doigts = PLATE, e = "entree" },
			{ 0.84, vers = MG, p = sous + V(0, -0.03, 0), doigts = PLATE },
			{ 1.1, vers = MG, p = sous + V(-0.1, -0.3, 0.1), doigts = DEMI },
			{ 1.45, vers = MG, p = RANGEE, doigts = DEMI },
			{ 2, vers = MG, p = RANGEE },
		},
		pieces = avec(lancer(0.72, 1.62, 4, -1), {
			Chainette = { { 0 }, { 0.72 }, { 0.84, r = V(34, 0, 0) }, { 1.02, r = V(-22, 0, 0) }, { 1.2, r = V(12, 0, 0) }, { 1.4, r = V(-6, 0, 0) }, { 1.58 }, { 2 } },
		}),
	}
end
-- Gestes a une main : la main gauche reste rangee sous l'ecran meme quand l'arme roule ou tourne (ses cles sont dans le repere de l'arme).
local function cacher(arme)
	local piste = {}
	for _, k in arme do
		local inv = RD:Inverse() * euler(k.r or V(0, 0, 0)):Inverse()
		table.insert(piste, { k[1], vers = MG, p = inv * (RANGEE - (k.p or V(0, 0, 0))), e = k.e, doigts = PLATE })
	end
	return piste
end
recharges.A.recharger.mainG = cacher(recharges.A.recharger.arme)
local rechargesPlus = {
	A = { nom = "Toupie : elle quitte la main et fait un tour a plat", recharger = plusA() },
	B = { nom = "Sans la toucher : la main passe, l'anneau repart a l'envers", recharger = plusB() },
	C = { nom = "Le ressort s'arme seul : la main tire dans le vide", recharger = plusC() },
	D = { nom = "Claque dans le vide : elle bondit, flotte et retombe en main", recharger = plusD() },
}
rechargesPlus.A.recharger.mainG = cacher(rechargesPlus.A.recharger.arme)

return {
	etape = "recharge",
	choix = { mains = "B", sortie = "B" }, -- seulement ce que l'utilisateur a valide
	mains = {
		A = { nom = "Etat d'avant : main sous l'ecran", droite = 6, tenue = { p = V(0.3, -0.3, -0.45) } },
		B = {
			nom = "Arme remontee, droite : main et poignet visibles",
			droite = 6, doigtsD = POIGNE,
			gauche = 3, g = V(-0.55, -1.7, 1.45), doigtsG = PLATE, -- main gauche : hors de l'ecran au repos, elle ne vient que pendant un geste
			tenue = { p = V(0.38, 0.1, -0.45), r = V(-3, 0, 0) },
		},
		C = {
			nom = "Arme penchee vers l'interieur, avant-bras en biais",
			droite = 6, doigtsD = POIGNE,
			coudeD = V(0.4, -0.1, 0),
			tenue = { p = V(0.4, 0.14, -0.45), r = V(-2, 0, 18) },
		},
		D = {
			nom = "Bras tendu : arme plus loin, roue tournee vers toi",
			droite = 6, doigtsD = POIGNE, allongeD = 1.5,
			tenue = { p = V(0.75, -0.02, -1.0), r = V(-2, 9, 0) },
		},
	},
	sortie = sorties(false),
	recharge = recharges,
	-- Version amelioree : memes gestes, mais l'arme flotte au-dessus de la main ouverte avant d'etre rattrapee, anneaux a l'envers.
	amelioree = { sortie = sorties(true), recharge = rechargesPlus },
}
