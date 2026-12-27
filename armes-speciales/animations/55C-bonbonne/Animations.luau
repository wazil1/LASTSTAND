--!nonstrict
-- 55C BONBONNE (sarbacane) : gestes de l'arme. Seule la discussion de la Bonbonne modifie ce fichier. Format : ../CONSIGNES.md
-- Sans poignee, sans detente, sans crosse : les deux mains tiennent le tube. Ne jamais cacher la bouteille ni l'anneau de flechettes.
local V = Vector3.new
local rad = math.rad

-- Rotation voulue (CFrame) vers les degres (lever, tourner, rouler) que lit le moteur.
local function tour(cf)
	local x, y, z = cf:ToEulerAnglesYXZ()
	return V(math.deg(x), math.deg(y), math.deg(z))
end
-- La main droite du jeu est faite pour une poignee debout. Ici on la couche le long du tube, puis on la roule autour de lui.
-- dessous = false : la main vient par le cote droit, doigts par-dessus le tube. dessous = true : paume vers le haut, doigts qui remontent a gauche.
local function couchee(roulis, dessous)
	return tour(CFrame.Angles(0, 0, rad(roulis)) * CFrame.Angles(rad(if dessous then -90 else 90), 0, 0))
end

-- Mesure en jeu du 27/12 : a taille 1 ou 0,8, une main gauche posee a l'attache MainGauche mord sur l'anneau et la bouteille (vue ecrasee).
-- B et C ont donc la main gauche reculee (g.Z) : anneau et bouteille entierement visibles.
local PLACE = V(-0.2, 0.42, 0.25) -- place de l'arme a l'ecran, validee par l'utilisateur : la meme pour les quatre prises
-- Le creux de la main du jeu est fait pour une poignee epaisse. Ces decalages le centrent sur le tube (0,07 stud de large a l'ecran).
local CREUX_D = V(-0.018, 0.076, 0) -- main droite, a multiplier par k
local CREUX_G = V(-0.055, 0, 0) -- main gauche, a multiplier par k ; en hauteur c'est bas = 0.01

-- TIR : IL SOUFFLE DANS LE TUBE ---------------------------------------------------------------------------------------
-- L'embout (attache Souffle) vient a la bouche : au centre, sous le bas de l'ecran. Calcule hors Studio avec la prise C :
-- embout en (0, -0.30, -0.18) devant la camera, tube droit devant, la gueule 12 % sous le point de visee.
-- Cadence du serveur : 0,5 s entre deux tirs ; un geste de tir repart de zero a chaque coup, donc 0,48 s au plus.
-- L'effet fait partir la flechette 0,10 s apres le clic : le souffle tombe juste apres. Machoire et anneau : c'est l'effet qui les bouge.
local BP, BR = V(-0.62, 0.19, 0.5), V(-1, -5, 0) -- arme a la bouche
local DP, DR = V(-0.34, 0.11, 0.27), V(-0.5, -3, 0) -- a mi-chemin
local AXE = V(0, 0.035, -1) -- vers l'avant, le long du tube, quand il est a la bouche
local AXE_DEMI = V(-0.035, 0.043, -1)
local SERRE_G = { -0.15, -0.15, -0.1, 0, 1 } -- la main gauche ouverte se referme un peu au souffle
local TIR = {
	-- A : la plus sobre. Tout droit a la bouche, un temps, le coup de souffle, retour.
	A = {
		nom = "Souffle sec : droit a la bouche",
		enVisee = 0.6,
		tir = {
			duree = 0.48,
			arme = {
				{ 0 },
				{ 0.08, p = BP, r = BR, e = "sortie" },
				{ 0.12, p = BP + V(0, 0, 0.025), r = BR + V(0.8, 0, 0) }, -- l'embout se cale contre la bouche
				{ 0.16, p = BP + AXE * 0.05 + V(0, -0.01, 0), r = BR + V(-1.6, 0, 0), e = "entree" }, -- le souffle pousse le tube
				{ 0.25, p = BP, r = BR },
				{ 0.43, p = V(0.012, -0.012, -0.005), r = V(-0.6, 0.4, 0) },
				{ 0.48 },
			},
			mainD = { { 0 }, { 0.1 }, { 0.15, ferme = 0.85 }, { 0.3 } },
			mainG = { { 0 }, { 0.11 }, { 0.17, doigts = SERRE_G }, { 0.33 } },
		},
	},
	-- B : le tube ne fait que la moitie du chemin. Vif et leger : l'ecran bouge peu quand on tire a la suite.
	B = {
		nom = "Souffle court : a mi-chemin, vif",
		enVisee = 0.6,
		tir = {
			duree = 0.4,
			arme = {
				{ 0 },
				{ 0.06, p = DP, r = DR, e = "sortie" },
				{ 0.09, p = DP + V(0.01, 0, 0.02), r = DR + V(0.6, 0, 0) },
				{ 0.13, p = DP + AXE_DEMI * 0.04, r = DR + V(-1.2, 0, 0), e = "entree" },
				{ 0.2, p = DP * 0.9, r = DR * 0.9 },
				{ 0.36, p = V(0.008, -0.008, 0), r = V(-0.4, 0.3, 0) },
				{ 0.4 },
			},
			mainD = { { 0 }, { 0.07 }, { 0.12, ferme = 0.8 }, { 0.26 } },
			mainG = { { 0 }, { 0.08 }, { 0.14, doigts = SERRE_G }, { 0.28 } },
		},
	},
	-- C : la plus mechante. Le tube arrive a la bouche la gueule levee, puis s'abat sur la cible avec le souffle.
	C = {
		nom = "Coup de fouet : gueule levee, puis elle s'abat",
		enVisee = 0.6,
		tir = {
			duree = 0.48,
			arme = {
				{ 0 },
				{ 0.08, p = BP + V(0, -0.03, 0), r = V(11, -5, 0), e = "sortie" },
				{ 0.11, p = BP + V(0, -0.03, 0.02), r = V(12.5, -5, 0) }, -- elan
				{ 0.16, p = BP + V(0, 0, -0.03), r = V(-3.5, -5, 0), e = "entree" }, -- elle s'abat, depasse
				{ 0.22, p = BP, r = V(0, -5, 0) },
				{ 0.28, p = BP, r = BR },
				{ 0.44, p = V(0.01, -0.012, 0), r = V(-0.6, 0.4, 0) },
				{ 0.48 },
			},
			mainD = { { 0 }, { 0.09 }, { 0.15, ferme = 0.9 }, { 0.3 } },
			mainG = { { 0 }, { 0.1 }, { 0.17, doigts = SERRE_G }, { 0.34 } },
		},
	},
	-- D : la piece vedette. Le tube roule : la bouteille de venin monte au milieu de l'ecran ; il recule, puis crache en avant.
	D = {
		nom = "Le serpent crache : bouteille en vue, recul puis coup en avant",
		enVisee = 0.6,
		tir = {
			duree = 0.48,
			arme = {
				{ 0 },
				{ 0.08, p = BP, r = BR + V(0, 0, 24), e = "sortie" },
				{ 0.12, p = BP + V(0, 0, 0.05), r = BR + V(0.5, 0, 27) }, -- recul : il prend son souffle
				{ 0.165, p = BP + AXE * 0.13, r = BR + V(-1, 0, 20), e = "entree" }, -- il crache
				{ 0.25, p = BP + AXE * 0.02, r = BR + V(0, 0, 22) },
				{ 0.45, p = V(0.01, -0.01, 0), r = V(-0.5, 0.3, -1.5) },
				{ 0.48 },
			},
			mainD = { { 0 }, { 0.1 }, { 0.155, ferme = 0.9 }, { 0.31 } },
			mainG = { { 0 }, { 0.11 }, { 0.175, doigts = SERRE_G }, { 0.35 } },
		},
	},
}

-- SORTIE ET RANGEMENT ---------------------------------------------------------------------------------------------------
-- Poses calculees hors Studio avec la prise C (arme p, r autour de la main droite ; main gauche p dans le repere de l'arme).
local BAS = { p = V(0.05, -0.75, 0.25), r = V(-40, 0, -6) } -- sous l'ecran, gueule vers le bas
local TRAVERS = { p = V(0.1, -0.55, 0.3), r = V(-10, 75, 0) } -- sous l'ecran, tube couche en travers, gueule a gauche
local DESSOUS = { p = V(-0.1, -0.8, 0.3), r = V(10, 4, 20) } -- sous l'ecran, au centre
local LEVE = { p = V(-0.3, -0.15, 0.2), r = V(48, 8, 40) } -- tube dresse au centre : anneau et bouteille pres du viseur
local HANCHE = { p = V(0.15, -0.45, 0.75), r = V(-6, -6, 4) } -- ramene en arriere contre la hanche
local PIQUE = { p = V(-0.08, 0.06, -0.35), r = V(2.5, 1, 0) } -- bras tendus, gueule au viseur
local LOIN = V(-0.3, -0.35, 0.35) -- main gauche en attente, en bas a gauche
local ATTEND = V(0.43, 0.14, 0.13) -- main gauche qui attend a sa place pendant que le tube arrive en travers
local ECART = V(-0.75, 0.31, 0.43) -- main gauche hors de l'ecran quand le tube est dresse
local OUVERTE = { -0.6, -0.6, -0.5, -0.4, -0.3 }
local SORTIE = {
	-- A : la plus sobre. Le tube monte d'en bas, depasse a peine, se pose ; la main gauche arrive un temps apres.
	A = {
		nom = "Montee simple : d'en bas",
		sortir = {
			duree = 0.62, pret = 0.46,
			arme = {
				{ 0, p = BAS.p, r = BAS.r },
				{ 0.3, p = V(0, 0.04, -0.03), r = V(4, 0, 1.5), e = "sortie" },
				{ 0.46, p = V(0, -0.02, 0.005), r = V(-1.2, 0, -0.5) },
				{ 0.62 },
			},
			mainG = { { 0, p = LOIN, doigts = OUVERTE }, { 0.14, p = LOIN * 0.8, doigts = OUVERTE }, { 0.38, p = V(0, -0.03, 0.02), e = "sortie" }, { 0.5 } },
		},
		ranger = {
			duree = 0.42, garde = true,
			arme = { { 0 }, { 0.09, p = V(0, 0.025, -0.01), r = V(2.5, 0, 0) }, { 0.42, p = BAS.p, r = BAS.r, e = "entree" } },
			mainG = { { 0 }, { 0.1, p = V(-0.05, -0.07, 0.05), doigts = OUVERTE }, { 0.42, p = LOIN, doigts = OUVERTE } },
		},
	},
	-- B : le tube arrive couche en travers et balaie l'ecran comme une lame ; la main gauche, deja en place, l'arrete net.
	B = {
		nom = "En travers : le tube balaie l'ecran, la main gauche l'arrete",
		sortir = {
			duree = 0.8, pret = 0.62,
			arme = {
				{ 0, p = TRAVERS.p, r = TRAVERS.r },
				{ 0.2, p = V(0.04, -0.14, 0.12), r = V(-3, 38, -8), e = "lineaire" },
				{ 0.4, p = V(-0.03, 0.03, 0), r = V(1.5, -6, 3), e = "sortie" }, -- depasse l'axe
				{ 0.58, p = V(0.01, -0.012, 0), r = V(-0.5, 1.5, -1) },
				{ 0.8 },
			},
			mainG = {
				{ 0, p = ATTEND, doigts = OUVERTE },
				{ 0.2, p = V(0.21, 0.09, -0.03), doigts = OUVERTE },
				{ 0.3, p = V(0.08, 0, -0.02), doigts = OUVERTE },
				{ 0.4, p = V(0, -0.02, 0), e = "entree" }, -- le tube claque dans la main
				{ 0.52, p = V(0, 0.01, 0) },
				{ 0.64 },
			},
			mainD = { { 0 }, { 0.3 }, { 0.4, ferme = 0.85 }, { 0.6 } },
		},
		ranger = {
			duree = 0.5, garde = true,
			arme = { { 0 }, { 0.1, p = V(-0.02, 0.01, 0), r = V(0, -4, 1) }, { 0.5, p = TRAVERS.p, r = TRAVERS.r, e = "entree" } },
			mainG = { { 0 }, { 0.12, p = V(0.08, -0.05, 0), doigts = OUVERTE }, { 0.5, p = ATTEND, doigts = OUVERTE } },
		},
	},
	-- C : la piece vedette. Le tube se dresse au centre, la bouteille de venin pres du viseur ; il la secoue, puis l'abat dans la main gauche.
	C = {
		nom = "La bouteille d'abord : tube dresse, il secoue le venin",
		sortir = {
			duree = 1.2, pret = 1.02,
			arme = {
				{ 0, p = DESSOUS.p, r = DESSOUS.r },
				{ 0.28, p = LEVE.p + V(0, 0.02, 0), r = LEVE.r + V(3, 0, 3), e = "sortie" },
				{ 0.4, p = LEVE.p, r = LEVE.r },
				{ 0.47, p = LEVE.p + V(0.012, -0.02, 0), r = LEVE.r + V(-2, 0, -6), e = "entree" }, -- secousse
				{ 0.55, p = LEVE.p + V(-0.008, 0.012, 0), r = LEVE.r + V(1, 0, 4) },
				{ 0.64, p = LEVE.p, r = LEVE.r },
				{ 0.8, p = LEVE.p + V(0, 0.008, 0), r = LEVE.r + V(1, 0, 0) }, -- un temps pour lire la bouteille, petit elan
				{ 1.0, p = V(0, -0.03, 0), r = V(-2, 0, 1.5), e = "entree" }, -- il s'abat
				{ 1.1, p = V(0, 0.01, 0), r = V(0.6, 0, -0.4) },
				{ 1.2 },
			},
			mainG = {
				{ 0, p = V(-0.85, 0.4, 0.1), doigts = OUVERTE },
				{ 0.28, p = ECART, doigts = OUVERTE },
				{ 0.8, p = ECART, doigts = OUVERTE },
				{ 0.92, p = V(-0.24, -0.22, -0.02), doigts = OUVERTE },
				{ 1.02, p = V(0, -0.03, 0), e = "entree" },
				{ 1.12 },
			},
			mainD = { { 0 }, { 0.4 }, { 0.47, ferme = 0.9 }, { 0.64 } },
		},
		ranger = {
			duree = 0.5, garde = true,
			arme = { { 0 }, { 0.1, p = V(0, 0.02, -0.01), r = V(2.5, 0, 0) }, { 0.5, p = BAS.p, r = BAS.r, e = "entree" } },
			mainG = { { 0 }, { 0.1, p = V(-0.05, -0.07, 0.05), doigts = OUVERTE }, { 0.5, p = LOIN, doigts = OUVERTE } },
		},
	},
	-- D : la plus mechante. Ramene contre la hanche, le tube pique droit devant comme un serpent qui frappe, puis revient se caler.
	D = {
		nom = "Le serpent frappe : de la hanche, il pique en avant",
		sortir = {
			duree = 0.56, pret = 0.44,
			arme = {
				{ 0, p = HANCHE.p, r = HANCHE.r },
				{ 0.1, p = HANCHE.p + V(0.01, 0.12, 0.04), r = HANCHE.r + V(-1, 0, 1) }, -- il se love
				{ 0.24, p = PIQUE.p, r = PIQUE.r, e = "entree" }, -- il frappe
				{ 0.4, p = V(0.01, -0.015, 0.02), r = V(-1, 0, -0.5) },
				{ 0.56 },
			},
			mainD = { { 0 }, { 0.16 }, { 0.24, ferme = 0.95 }, { 0.42 } },
			mainG = { { 0 }, { 0.16 }, { 0.25, doigts = { 0.2, 0.2, 0.2, 0.2, 1 } }, { 0.44 } },
		},
		ranger = {
			duree = 0.4, garde = true,
			arme = { { 0 }, { 0.08, p = V(-0.01, 0.01, -0.03), r = V(0.5, 0, 0) }, { 0.4, p = HANCHE.p, r = HANCHE.r, e = "entree" } },
		},
	},
}

return {
	etape = "sortie",
	choix = { mains = "C", tir = "A" }, -- mains : « La C », 27/12/2026 ; tir : « Le A », 28/12/2026
	mains = {
		A = { nom = "Petites mains sous le tube (etat actuel)", droite = 3, gauche = 29, snap = "MainGauche", k = 0.6, tenue = { p = PLACE } },
		B = { nom = "Vraies mains, poings serres", droite = 3, gauche = 29, snap = "MainGauche", k = 1, bas = -0.01,
			dr = couchee(35), dp = CREUX_D + V(0, 0, 0.12), g = CREUX_G + V(0, 0, 0.29), doigtsD = 0.6, doigtsG = { 0.6, 0.6, 0.6, 0.6, 0.7 }, tenue = { p = PLACE } },
		C = { nom = "Mains ecartees, main gauche ouverte", droite = 3, gauche = 29, snap = "MainGauche", k = 0.8, bas = 0.01,
			dr = couchee(35), dp = CREUX_D * 0.8 + V(0, 0, 0.14), g = CREUX_G * 0.8 + V(0, 0, 0.17),
			doigtsD = 0.5, doigtsG = { -0.5, -0.5, -0.4, -0.3, 0.9 }, tenue = { p = PLACE } },
		D = { nom = "Sarbacane : deux mains serrees pres de l'embout", droite = 3, gauche = 29, snap = "MainDroite", k = 0.75, bas = 0.01,
			dr = couchee(-90, true), dp = CREUX_D * 0.75 + V(0, 0, 0.15), g = CREUX_G * 0.75 + V(0, 0, -0.13),
			doigtsD = 0.5, doigtsG = { 0.5, 0.5, 0.5, 0.5, 1 }, coudeD = V(-0.5, -0.6, 0.4), tenue = { p = PLACE } },
	},
	tir = TIR,
	sortie = SORTIE,
}
