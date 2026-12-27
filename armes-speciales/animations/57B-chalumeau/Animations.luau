--!nonstrict
-- 57B CHALUMEAU, base et amelioree : gestes de l'arme. Seule la discussion du Chalumeau modifie ce fichier. Format : ../CONSIGNES.md
local V = Vector3.new
local PORT = { p = V(0.05, 0.1, -0.1), r = V(0, 14, -8), echelle = 0.82 } -- ancien port reduit (variante A des mains, non retenue)
local POING = { 0.7, 0.75, 0.8, 0.85, 0.5 } -- main gauche refermee sur une poignee
local DETENTE = { 0.1, 0.6, 0.65, 0.7, 0.4 } -- main droite : index libre sur la detente, le reste serre

-- Les 15 volets de la bouche (piece vedette). cles = { { t, angle en degres, courbe }, ... } ; 8 degres = ouverture validee au tir.
-- vague = retard en secondes d'un volet au suivant : 0 = tous ensemble (base), 0.02 = l'ouverture fait le tour de la bouche (amelioree).
local function volets(cles, vague)
	local p = {}
	for k = 1, 15 do
		local a = math.rad((k - 1) * 24)
		local piste = { axe = V(math.cos(a), math.sin(a), 0) } -- le bord avant s'ecarte de l'axe
		for i, c in cles do
			piste[i] = { c[1] + (if i == 1 then 0 else (vague or 0) * (k - 1)), a = c[2], e = c[3] }
		end
		p[string.format("Volet_%02d", k)] = piste
	end
	return p
end

local BAS = { p = V(0.15, -0.95, 0.25), r = V(-38, -12, 10) } -- arme rangee : sous l'ecran, bouche vers le sol
local COTE = { p = V(1.35, -0.6, 0.2), r = V(-10, -35, -85) } -- hors de l'ecran a droite, couchee sur le flanc
local EPAULE = { p = V(0.5, 0.5, 0.9), r = V(85, -10, -20) } -- sur l'epaule droite, bouche vers le ciel

-- Sortie et rangement. vague = 0 pour la base ; 0.02 pour l'amelioree : les volets s'ouvrent l'un apres l'autre, en tournant.
local function sorties(vague)
	local plus = vague > 0
	local tour = vague * 14 -- duree d'un tour de bouche
	return {
		A = {
			nom = if plus then "A  Levee lourde + vague de volets" else "A  Levee lourde : monte du bas, les volets battent une fois",
			sortir = {
				duree = 0.95 + tour, pret = 0.78, fondu = 0,
				arme = { { 0, p = BAS.p, r = BAS.r }, { 0.55, p = V(0, 0.05, -0.03), r = V(5, 2, -3), e = "sortie" }, { 0.74, p = V(0, -0.025, 0.01), r = V(-1.5, 0, 0.5) }, { 0.95 } },
				mainG = { { 0, p = V(-0.35, -0.5, 0.35), ferme = -0.4 }, { 0.4, p = V(-0.18, -0.2, 0.2), ferme = -0.5 }, { 0.62, ferme = -0.2, e = "entree" }, { 0.76 } },
				pieces = volets({ { 0, 0 }, { 0.55, 0 }, { 0.66, 9, "sortie" }, { 0.8, 0, "entree" } }, vague),
			},
			ranger = {
				duree = 0.55, garde = true,
				arme = { { 0 }, { 0.1, p = V(0, 0.03, 0), r = V(3, 0, 0) }, { 0.55, p = BAS.p, r = BAS.r, e = "entree" } },
				mainG = { { 0 }, { 0.12, ferme = -0.3 }, { 0.5, p = V(-0.3, -0.4, 0.3), ferme = -0.4 } },
			},
		},
		B = {
			nom = if plus then "B  Vrille + vague de volets" else "B  Vrille : arrive couchee par la droite, se redresse d'un coup de poignet",
			sortir = {
				duree = 0.75 + tour, pret = 0.6, fondu = 0,
				arme = { { 0, p = COTE.p, r = COTE.r }, { 0.4, p = V(0.05, 0.04, 0), r = V(2, 6, -25), e = "sortie" }, { 0.58, p = V(0, 0.01, 0), r = V(0, -1, 6) }, { 0.75 } },
				mainG = { { 0, p = V(-0.6, -0.3, 0.2), ferme = -0.5 }, { 0.36, p = V(-0.15, -0.08, 0.1), ferme = -0.5 }, { 0.53, ferme = -0.1, e = "entree" }, { 0.64 } },
				pieces = if plus then volets({ { 0, 0 }, { 0.42, 0 }, { 0.52, 9, "sortie" }, { 0.64, 0, "entree" } }, vague) else nil,
			},
			ranger = {
				duree = 0.5, garde = true,
				arme = { { 0 }, { 0.09, p = V(-0.02, 0, 0), r = V(0, 2, 8) }, { 0.5, p = COTE.p, r = COTE.r, e = "entree" } },
				mainG = { { 0 }, { 0.1, ferme = -0.4 }, { 0.45, p = V(-0.5, -0.3, 0.2), ferme = -0.5 } },
			},
		},
		C = {
			nom = if plus then "C  Coup de gaz + vague de volets, deux tours" else "C  Coup de gaz : bouche en l'air, les volets s'ouvrent grand et claquent",
			sortir = {
				duree = 1.25 + tour, pret = 1.05, fondu = 0,
				arme = {
					{ 0, p = V(0.1, -0.9, 0.2), r = V(-30, 0, 0) },
					{ 0.38, p = V(-0.2, 0.1, -0.05), r = V(27, 40, -8), e = "sortie" },
					{ 0.78, p = V(-0.2, 0.11, -0.05), r = V(29, 42, -8) },
					{ 1.05, p = V(0, -0.02, 0), r = V(-2, 0, 0) },
					{ 1.25 },
				},
				mainG = { { 0, p = V(-0.4, -0.5, 0.3), ferme = -0.4 }, { 0.8, p = V(-0.12, -0.18, 0.12), ferme = -0.5 }, { 0.98, ferme = -0.2, e = "entree" }, { 1.1 } },
				pieces = (function()
					local p = volets(
						if plus then { { 0, 0 }, { 0.36, 0 }, { 0.44, 10, "sortie" }, { 0.5, 2 }, { 0.58, 10, "sortie" }, { 0.66, 0, "entree" } }
						else { { 0, 0 }, { 0.4, 0 }, { 0.52, 10, "sortie" }, { 0.7, 10 }, { 0.76, 0, "entree" } },
						vague)
					p.Detente = { axe = V(1, 0, 0), { 0, a = 0 }, { 0.4, a = 0 }, { 0.5, a = -12, e = "sortie" }, { 0.7, a = -12 }, { 0.78, a = 0 } }
					return p
				end)(),
			},
			ranger = {
				duree = 0.7, garde = true,
				arme = { { 0 }, { 0.3, p = V(0, 0.02, 0.02), r = V(4, 4, 0) }, { 0.7, p = V(0.1, -0.9, 0.2), r = V(-30, 0, 0), e = "entree" } },
				mainG = { { 0 }, { 0.32, ferme = -0.3 }, { 0.65, p = V(-0.3, -0.4, 0.3), ferme = -0.4 } },
				pieces = volets({ { 0, 0 }, { 0.1, 9, "sortie" }, { 0.26, 0, "entree" } }, vague / 2),
			},
		},
		D = {
			nom = if plus then "D  De l'epaule + vague de volets" else "D  De l'epaule : l'arme bascule d'en haut et tombe dans la main gauche",
			sortir = {
				duree = 1.0 + tour, pret = 0.8, fondu = 0,
				arme = {
					{ 0, p = EPAULE.p, r = EPAULE.r },
					{ 0.5, p = V(0.02, 0.1, 0.02), r = V(14, 0, -4), e = "entree" },
					{ 0.66, p = V(0, -0.05, 0.01), r = V(-4, 0, 1), e = "sortie" },
					{ 0.84, p = V(0, 0.01, 0), r = V(1, 0, 0) },
					{ 1.0 },
				},
				mainG = { { 0, p = V(-0.3, -0.6, 0.5), ferme = -0.6 }, { 0.45, p = V(-0.1, -0.25, 0.15), ferme = -0.6 }, { 0.62, ferme = -0.3, e = "entree" }, { 0.76 } },
				pieces = if plus then volets({ { 0, 0 }, { 0.62, 0 }, { 0.72, 9, "sortie" }, { 0.84, 0, "entree" } }, vague) else nil,
			},
			ranger = {
				duree = 0.6, garde = true,
				arme = { { 0 }, { 0.12, p = V(0, -0.03, 0), r = V(-3, 0, 0) }, { 0.6, p = EPAULE.p, r = EPAULE.r, e = "entree" } },
				mainG = { { 0 }, { 0.14, ferme = -0.4 }, { 0.5, p = V(-0.3, -0.5, 0.4), ferme = -0.6 } },
			},
		},
	}
end

-- RECHARGE (3 s cote serveur, une proposition). L'arme n'a pas de chargeur : on remet la pression. Les deux aiguilles tombent puis remontent.
-- cles = { { t, angle, courbe }, ... } ; 0 = plein (place du modele), VIDE = reservoir vide.
local VIDE = -80
local function aiguilles(cles, p)
	for nom, axe in { Aiguille_Gauche = V(-1, 0.1, 0), Aiguille_Droite = V(1, 0.1, 0) } do
		local piste = { axe = axe }
		for i, c in cles do
			piste[i] = { c[1], a = c[2], e = c[3] }
		end
		p[nom] = piste
	end
	return p
end
local function detente(cles, p)
	local piste = { axe = V(1, 0, 0) }
	for i, c in cles do
		piste[i] = { c[1], a = c[2] }
	end
	p.Detente = piste
	return p
end
local OUVERTE = { -0.7, -0.7, -0.7, -0.7, -0.5 } -- main a plat
local POINTE = { -0.6, 0.8, 0.85, 0.9, 0.4 } -- index tendu
local PINCE = { 0.25, 0.25, 0.3, 0.35, 0.1 } -- main en coupe sur la bouche
local function recharges(vague)
	local plus = vague > 0
	-- amelioree : une vague de plus fait le tour de la bouche a la fin du geste
	local function fin(cles)
		if plus then
			table.insert(cles, { 2.56, 0 })
			table.insert(cles, { 2.62, 6, "sortie" })
			table.insert(cles, { 2.7, 0, "entree" })
		end
		return cles
	end
	return {
		-- A : bouche vers le sol, trois secousses a deux mains. A chaque secousse la detente part et les volets crachent.
		A = {
			nom = if plus then "A  Purge + vague de volets" else "A  Purge : bouche au sol, trois secousses, les volets crachent",
			recharger = {
				duree = 3.0,
				arme = {
					{ 0 },
					{ 0.12, p = V(0, 0.03, 0.02), r = V(4, 0, 0) },
					{ 0.55, p = V(-0.1, 0.4, 0.1), r = V(-24, 18, -10), e = "sortie" },
					{ 0.72, p = V(-0.1, 0.37, 0.1), r = V(-21, 18, -10) },
					{ 0.86, p = V(-0.1, 0.42, 0.12), r = V(-17, 18, -10) },
					{ 0.93, p = V(-0.1, 0.31, 0.08), r = V(-26, 18, -10), e = "entree" },
					{ 1.1, p = V(-0.1, 0.37, 0.1), r = V(-21, 18, -10) },
					{ 1.26, p = V(-0.1, 0.42, 0.12), r = V(-17, 19, -11) },
					{ 1.33, p = V(-0.1, 0.31, 0.08), r = V(-26, 19, -11), e = "entree" },
					{ 1.5, p = V(-0.1, 0.37, 0.1), r = V(-21, 18, -10) },
					{ 1.66, p = V(-0.1, 0.43, 0.12), r = V(-16, 17, -9) },
					{ 1.73, p = V(-0.1, 0.3, 0.08), r = V(-27, 17, -9), e = "entree" },
					{ 1.95, p = V(-0.1, 0.37, 0.1), r = V(-21, 18, -10) },
					{ 2.2, p = V(-0.1, 0.38, 0.1), r = V(-21, 18, -10) },
					{ 2.52, p = V(0, 0.05, -0.02), r = V(6, -2, 2), e = "sortie" },
					{ 2.76, p = V(0, -0.025, 0), r = V(-1.5, 0, 0) },
					{ 3.0 },
				},
				mainG = { { 0 }, { 1.95 }, { 2.15, ferme = 0.2 }, { 2.4, ferme = 0.95 }, { 2.7 } },
				pieces = detente(
					{ { 0, 0 }, { 0.86, 0 }, { 0.92, -12 }, { 1.06, 0 }, { 1.26, 0 }, { 1.32, -12 }, { 1.46, 0 }, { 1.66, 0 }, { 1.72, -12 }, { 1.9, 0 } },
					aiguilles(
						{ { 0, 0 }, { 0.5, VIDE, "entree" }, { 0.93, VIDE }, { 1.02, -52, "rebond" }, { 1.33, -52 }, { 1.42, -24, "rebond" }, { 1.73, -24 }, { 1.84, 5, "rebond" }, { 2.3, 0 } },
						volets(fin({ { 0, 0 }, { 0.9, 0 }, { 0.98, 13, "sortie" }, { 1.14, 3 }, { 1.3, 3 }, { 1.38, 12, "sortie" }, { 1.54, 3 }, { 1.7, 3 }, { 1.78, 11, "sortie" }, { 2.0, 2 }, { 2.4, 2 }, { 2.5, 0, "entree" } }), vague)
					)
				),
			},
		},
		-- B : l'arme se met en travers, le flanc et le manometre devant toi. L'index tapote le cadran : l'aiguille remonte par a-coups.
		B = {
			nom = if plus then "B  Manometre + vague de volets" else "B  Manometre : le flanc devant toi, l'index tapote le cadran",
			recharger = {
				duree = 3.0,
				arme = {
					{ 0 },
					{ 0.1, p = V(0.02, -0.02, 0), r = V(-2, -3, 0) },
					{ 0.52, p = V(-0.57, 0.38, -0.1), r = V(8, 50, -6), e = "sortie" },
					{ 0.72, p = V(-0.57, 0.35, -0.1), r = V(6, 48, -6) },
					{ 1.1, p = V(-0.57, 0.35, -0.1), r = V(6, 48, -6) },
					{ 1.15, p = V(-0.56, 0.335, -0.1), r = V(5, 48, -8), e = "entree" },
					{ 1.32, p = V(-0.57, 0.35, -0.1), r = V(6, 48, -6) },
					{ 1.55, p = V(-0.57, 0.35, -0.1), r = V(6, 48, -6) },
					{ 1.6, p = V(-0.56, 0.33, -0.1), r = V(5, 48, -9), e = "entree" },
					{ 1.8, p = V(-0.57, 0.35, -0.1), r = V(6, 48, -6) },
					{ 2.15, p = V(-0.57, 0.36, -0.1), r = V(7, 49, -6) },
					{ 2.52, p = V(0.02, 0.03, 0), r = V(2, -4, 2), e = "sortie" },
					{ 2.76, p = V(0, -0.02, 0), r = V(-1, 0, 0) },
					{ 3.0 },
				},
				mainG = {
					{ 0 },
					{ 0.4 },
					{ 0.56, p = V(-0.08, -0.05, 0.05), doigts = OUVERTE },
					{ 0.95, vers = "Aiguille_Gauche", p = V(0.0, -0.47, 0.12), r = V(0, 0, -85), doigts = POINTE },
					{ 1.08, vers = "Aiguille_Gauche", p = V(0.0, -0.49, 0.12), r = V(0, 0, -85), doigts = POINTE },
					{ 1.14, vers = "Aiguille_Gauche", p = V(0.02, -0.4, 0.1), r = V(0, 0, -85), doigts = POINTE, e = "entree" },
					{ 1.3, vers = "Aiguille_Gauche", p = V(0.0, -0.47, 0.12), r = V(0, 0, -85), doigts = POINTE },
					{ 1.53, vers = "Aiguille_Gauche", p = V(0.0, -0.49, 0.12), r = V(0, 0, -85), doigts = POINTE },
					{ 1.59, vers = "Aiguille_Gauche", p = V(0.02, -0.4, 0.1), r = V(0, 0, -85), doigts = POINTE, e = "entree" },
					{ 1.8, vers = "Aiguille_Gauche", p = V(0.0, -0.47, 0.12), r = V(0, 0, -85), doigts = POINTE },
					{ 2.1, vers = "Aiguille_Gauche", p = V(0.0, -0.47, 0.12), r = V(0, 0, -85), doigts = POINTE },
					{ 2.5, p = V(-0.08, -0.06, 0.04), doigts = OUVERTE },
					{ 2.68, ferme = 0.1 },
					{ 2.82 },
				},
				pieces = aiguilles(
					{ { 0, 0 }, { 0.45, VIDE, "entree" }, { 1.14, VIDE }, { 1.24, -38, "rebond" }, { 1.59, -38 }, { 1.7, 6, "rebond" }, { 2.1, 0 } },
					volets(fin({ { 0, 0 }, { 2.32, 0 }, { 2.42, 7, "sortie" }, { 2.54, 0, "entree" } }), vague)
				),
			},
		},
		-- C : la main gauche empoigne la bouche et la devisse d'un quart de tour : les volets s'ouvrent. Elle la revisse : ils claquent.
		C = {
			nom = if plus then "C  Tuyere + vague de volets" else "C  Tuyere : la main devisse la bouche, les volets s'ouvrent, puis claquent",
			recharger = {
				duree = 3.0,
				arme = {
					{ 0 },
					{ 0.1, p = V(0, -0.03, 0), r = V(-3, 0, 0) },
					{ 0.52, p = V(-0.3, 0.12, 0.3), r = V(17, 38, -6), e = "sortie" },
					{ 0.7, p = V(-0.3, 0.1, 0.3), r = V(15, 37, -6) },
					{ 1.0, p = V(-0.3, 0.1, 0.3), r = V(15, 37, -6) },
					{ 1.28, p = V(-0.29, 0.11, 0.3), r = V(15, 38, -15), e = "sortie" },
					{ 1.45, p = V(-0.3, 0.1, 0.3), r = V(15, 37, -11) },
					{ 1.92, p = V(-0.3, 0.1, 0.3), r = V(15, 37, -11) },
					{ 2.12, p = V(-0.31, 0.09, 0.3), r = V(15, 36, -2), e = "entree" },
					{ 2.26, p = V(-0.3, 0.1, 0.3), r = V(15, 37, -6) },
					{ 2.6, p = V(0, 0.04, -0.02), r = V(4, -3, 2), e = "sortie" },
					{ 2.82, p = V(0, -0.02, 0), r = V(-1, 0, 0) },
					{ 3.0 },
				},
				mainG = {
					{ 0 },
					{ 0.3 },
					{ 0.46, p = V(-0.06, -0.06, 0.02), doigts = OUVERTE },
					{ 0.86, vers = "Volet_05", p = V(-0.1, 0.02, -0.04), doigts = OUVERTE },
					{ 0.98, vers = "Volet_05", p = V(-0.05, 0.0, -0.04), doigts = PINCE, e = "entree" },
					{ 1.28, vers = "Volet_05", p = V(0.0, 0.14, -0.04), r = V(0, 0, -38), doigts = PINCE, e = "sortie" },
					{ 1.9, vers = "Volet_05", p = V(0.0, 0.14, -0.04), r = V(0, 0, -38), doigts = PINCE },
					{ 2.12, vers = "Volet_05", p = V(-0.05, 0.0, -0.04), doigts = PINCE, e = "entree" },
					{ 2.26, vers = "Volet_05", p = V(-0.11, 0.02, -0.04), doigts = OUVERTE },
					{ 2.62, p = V(-0.06, -0.06, 0.02), doigts = OUVERTE },
					{ 2.78, ferme = 0.1 },
					{ 2.9 },
				},
				pieces = aiguilles(
					{ { 0, 0 }, { 0.45, VIDE, "entree" }, { 1.28, VIDE }, { 1.9, 4, "lineaire" }, { 2.1, 0 } },
					volets(fin({ { 0, 0 }, { 1.0, 0 }, { 1.28, 13, "sortie" }, { 1.9, 13 }, { 2.1, 0, "entree" }, { 2.17, 2.5 }, { 2.26, 0 } }), vague)
				),
			},
		},
		-- D : l'arme ne quitte presque pas sa place. Deux claques du plat de la main sur la trappe, puis un coup de detente pour voir.
		D = {
			nom = if plus then "D  Claque + vague de volets" else "D  Claque : deux coups du plat de la main sur la trappe, un coup de gaz",
			recharger = {
				duree = 3.0,
				arme = {
					{ 0 },
					{ 0.3, p = V(-0.04, 0.1, 0.04), r = V(4, 12, -16), e = "sortie" },
					{ 0.74, p = V(-0.04, 0.1, 0.04), r = V(4, 12, -16) },
					{ 0.8, p = V(0.03, 0.08, 0.04), r = V(3, 8, -25), e = "entree" },
					{ 1.02, p = V(-0.04, 0.1, 0.04), r = V(4, 12, -16) },
					{ 1.36, p = V(-0.04, 0.1, 0.04), r = V(4, 12, -16) },
					{ 1.42, p = V(0.05, 0.07, 0.04), r = V(3, 6, -28), e = "entree" },
					{ 1.68, p = V(-0.04, 0.1, 0.04), r = V(4, 12, -16) },
					{ 2.05, p = V(0, 0.03, 0), r = V(2, 2, -3) },
					{ 2.3, p = V(0, 0, 0), r = V(0, 0, 0) },
					{ 2.4, p = V(0, 0.012, 0.03), r = V(2.5, 0, 0), e = "entree" },
					{ 2.6, p = V(0, 0.008, 0.02), r = V(1.5, 0, 0) },
					{ 2.78, p = V(0, -0.015, 0), r = V(-1, 0, 0) },
					{ 3.0 },
				},
				mainG = {
					{ 0 },
					{ 0.2 },
					{ 0.36, p = V(-0.1, 0.08, 0), doigts = OUVERTE },
					{ 0.68, vers = "MainGauche", p = V(-0.56, 0.4, -0.2), doigts = OUVERTE },
					{ 0.76, vers = "MainGauche", p = V(-0.32, 0.27, -0.09), doigts = OUVERTE, e = "entree" },
					{ 0.9, vers = "MainGauche", p = V(-0.33, 0.27, -0.09), doigts = OUVERTE },
					{ 1.28, vers = "MainGauche", p = V(-0.6, 0.42, -0.2), doigts = OUVERTE },
					{ 1.38, vers = "MainGauche", p = V(-0.32, 0.27, -0.09), doigts = OUVERTE, e = "entree" },
					{ 1.56, vers = "MainGauche", p = V(-0.33, 0.27, -0.09), doigts = OUVERTE },
					{ 1.95, p = V(-0.08, -0.05, 0.02), doigts = OUVERTE },
					{ 2.12, ferme = 0.1 },
					{ 2.26 },
				},
				pieces = detente(
					{ { 0, 0 }, { 2.3, 0 }, { 2.37, -12 }, { 2.56, -12 }, { 2.64, 0 } },
					aiguilles(
						{ { 0, 0 }, { 0.4, VIDE, "entree" }, { 0.76, VIDE }, { 0.86, -36, "rebond" }, { 1.38, -36 }, { 1.5, 6, "rebond" }, { 1.85, 0 } },
						volets({ { 0, 0 }, { 0.76, 0 }, { 0.82, 6, "sortie" }, { 0.96, 0 }, { 1.38, 0 }, { 1.44, 8, "sortie" }, { 1.6, 0 }, { 2.36, 0 }, { 2.44, 10, "sortie" }, { 2.56, 10 }, { 2.66, 0, "entree" } }, vague)
					)
				),
			},
		},
	}
end

return {
	etape = "recharge",
	choix = { mains = "B", sortie = "C" }, -- mains : « b », 27/12 ; sortie : « La C », 28/12
	mains = {
		A = { nom = "A  Ancien port : reduit et tourne, main a plat sous la coque", droite = 3, gauche = 3, snap = "MainGauche", tenue = PORT },
		B = {
			nom = "B  Taille normale, peu tourne : poing dans la poignee avant",
			droite = 3, gauche = 44, snap = "MainGauche", bas = 0, g = V(0, 0.04, 0.03),
			doigtsG = POING, doigtsD = DETENTE,
			tenue = { p = V(0, 0.05, 0), r = V(0, 10, -5), echelle = 1 },
		},
		C = {
			nom = "C  Reduit et remonte : les deux mains se voient dans les poignees",
			droite = 3, gauche = 44, snap = "MainGauche", bas = 0, g = V(0, 0.04, 0.03),
			doigtsG = POING, doigtsD = DETENTE,
			tenue = { p = V(-0.02, 0.3, -0.05), r = V(0, 14, -8), echelle = 0.82 },
		},
		D = {
			nom = "D  Taille moyenne, penchee : tout le flanc tourne vers toi",
			droite = 3, gauche = 3, snap = "MainGauche", bas = -0.07,
			doigtsG = POING, doigtsD = DETENTE,
			coudeG = V(-0.3, -0.05, 0),
			tenue = { p = V(-0.1, 0.1, 0.02), r = V(2, 18, -24), echelle = 0.9 },
		},
	},
	sortie = sorties(0),
	recharge = recharges(0),
	amelioree = { sortie = sorties(0.02), recharge = recharges(0.02) }, -- gestes propres a la version amelioree : la bouche fait la vague
}
