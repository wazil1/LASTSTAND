--!nonstrict
-- 52A PATIN : gestes de l'arme. Seule la discussion du Patin modifie ce fichier. Format : ../CONSIGNES.md
local V = Vector3.new
local OUVERTE = { -0.7, -0.7, -0.7, -0.7, -0.5 } -- main gauche ouverte, avant de saisir
local POUCE = { 0.3, 0.3, 0.3, 0.3, -0.8 } -- doigts a demi replies, pouce ecarte
local AXE = V(0, 0, 1) -- axe du rail : la dynamo (Induit) tourne autour
local PAUME = V(90, 0, -62) -- main gauche de chant a gauche du rail, pouce vers le rail : le pouce rabat le couteau (la main ne cache pas l arme)

-- Poses de depart, hors de l'ecran (l'arme pivote autour de la main droite).
local BAS = { p = V(0.05, -1.0, 0.25), r = V(-48, 0, 0) } -- sous l'ecran, bouche vers le sol
local DROITE = { p = V(0.9, -0.6, 0.3), r = V(-22, -50, -35) } -- hors champ a droite, couchee
local EPAULE = { p = V(0.3, 0.5, 1.5), r = V(85, 0, -10) } -- debout sur l'epaule, derriere l'oeil
local BAS_PENCHE = { p = V(0.1, -0.95, 0.2), r = V(-40, 0, 10) }

return {
	etape = "recharge", -- l'etape que l'utilisateur est en train de choisir
	choix = { mains = "C", sortie = "C" }, -- seulement ce que l'utilisateur a valide
	mains = {
		-- A : l'etat d'avant. Main droite du M60, main gauche du SPAS-12 a plat sous la pompe.
		A = { nom = "Etat actuel : main a plat sous la pompe", droite = 38, gauche = 12, snap = "MainGauche" },
		-- B : la main gauche empoigne la pompe plus haut, index allonge vers l'avant, avant-bras rentre sous l'arme.
		B = {
			nom = "Poigne serree, index tendu, bras rentre",
			droite = 38, gauche = 12, snap = "MainGauche", bas = 0,
			g = V(-0.02, 0, -0.1), gr = V(0, 0, 18), coudeG = V(0.16, -0.1, -0.1),
			doigtsG = { -0.6, 0.8, 0.85, 0.9, -0.5 }, doigtsD = 0.35,
		},
		-- C (CHOISIE le 27/12) : la main gauche vient par le cote, coude sorti.
		C = {
			nom = "Prise par le cote, coude sorti",
			droite = 38, gauche = 12, snap = "MainGauche", bas = -0.05,
			gr = V(0, 0, -28), coudeG = V(-0.26, -0.13, 0),
			doigtsG = { 0.5, 0.55, 0.6, 0.65, 0.3 }, doigtsD = 0.35,
		},
		-- D : l'arme remonte et penche un peu : la main droite se voit sur la poignee cordee. Change la place de l'arme.
		D = {
			nom = "Arme relevee et penchee, main droite visible",
			droite = 38, gauche = 12, snap = "MainGauche", bas = -0.07,
			doigtsG = { 0.6, 0.65, 0.7, 0.75, 0.4 }, doigtsD = { 0.1, 0.6, 0.65, 0.7, 0.4 },
			tenue = { p = V(-0.08, 0.17, 0.03), r = V(0, 2, 10) },
		},
	},

	-- SORTIE ET RANGEMENT. Durees : des propositions. pret = moment ou l'on peut tirer.
	sortie = {
		-- A : la plus simple. Le rail monte lourdement par le bas, depasse un peu, retombe en place.
		A = {
			nom = "Montee lourde par le bas",
			sortir = {
				duree = 0.8, pret = 0.62, fondu = 0,
				arme = {
					{ 0, p = BAS.p, r = BAS.r },
					{ 0.44, p = V(0, 0.04, 0.02), r = V(4, 0, -2), e = "sortie" },
					{ 0.62, p = V(0, -0.02, 0), r = V(-1, 0, 0) },
					{ 0.8 },
				},
				mainG = {
					{ 0, p = V(-0.25, -0.35, 0.35), doigts = OUVERTE },
					{ 0.34, p = V(-0.12, -0.14, 0.14), doigts = OUVERTE },
					{ 0.52, p = V(0, -0.01, 0), ferme = 0.85, e = "sortie" },
					{ 0.8 },
				},
			},
			ranger = {
				duree = 0.45, garde = true,
				arme = { { 0 }, { 0.08, p = V(0, 0.02, 0), r = V(2, 0, 0) }, { 0.45, p = BAS.p, r = BAS.r, e = "entree" } },
				mainG = { { 0 }, { 0.12, p = V(-0.06, -0.05, 0.05), doigts = OUVERTE }, { 0.45, p = V(-0.25, -0.35, 0.35), doigts = OUVERTE } },
			},
		},
		-- B : l'arme arrive couchee par la droite, la main gauche l'attrape puis donne un coup de pompe. La dynamo se lance.
		B = {
			nom = "Par la droite, puis coup de pompe",
			sortir = {
				duree = 1.15, pret = 0.95, fondu = 0,
				arme = {
					{ 0, p = DROITE.p, r = DROITE.r },
					{ 0.4, p = V(-0.03, 0.02, 0), r = V(2, 4, 6), e = "sortie" },
					{ 0.56, p = V(0, -0.015, 0), r = V(0, 0, 0) },
					{ 0.68, p = V(0, 0, -0.025), r = V(-1.5, 0, 0), e = "entree" },
					{ 0.86, p = V(0, 0, 0.02), r = V(1.5, 0, 0), e = "sortie" },
					{ 1.15 },
				},
				mainG = {
					{ 0, p = V(-0.5, -0.4, 0.5), doigts = OUVERTE },
					{ 0.36, p = V(-0.1, -0.08, 0.1), doigts = OUVERTE },
					{ 0.5, ferme = 0.85, e = "sortie" },
					{ 0.58, ferme = 0.9 },
					{ 0.67, p = V(0, 0, -0.07), ferme = 0.9, e = "entree" },
					{ 0.75, p = V(0, 0, -0.07), ferme = 0.9 },
					{ 0.85, p = V(0, 0, 0.006), ferme = 0.9, e = "sortie" },
					{ 1.15 },
				},
				pieces = {
					Pompe = { { 0 }, { 0.58 }, { 0.67, p = V(0, 0, -0.07), e = "entree" }, { 0.75, p = V(0, 0, -0.07) }, { 0.85, p = V(0, 0, 0.006), e = "sortie" }, { 0.95 } },
					Induit = { axe = AXE, { 0, a = 0 }, { 0.67, a = 0 }, { 1.15, a = 720, e = "sortie" } },
				},
			},
			ranger = {
				duree = 0.5, garde = true,
				arme = { { 0 }, { 0.09, p = V(-0.02, 0.015, 0), r = V(1, 3, 3) }, { 0.5, p = DROITE.p, r = DROITE.r, e = "entree" } },
				mainG = { { 0 }, { 0.1, p = V(-0.08, -0.06, 0.06), doigts = OUVERTE }, { 0.5, p = V(-0.5, -0.4, 0.5), doigts = OUVERTE } },
			},
		},
		-- C : l'arme etait portee sur l'epaule. Elle bascule par-dessus et tombe de tout son poids dans la main gauche.
		C = {
			nom = "Tombee de l'epaule",
			sortir = {
				duree = 0.95, pret = 0.78, fondu = 0,
				arme = {
					{ 0, p = EPAULE.p, r = EPAULE.r },
					{ 0.3, p = V(0.12, 0.3, 0.5), r = V(50, 0, -8), e = "entree" },
					{ 0.54, p = V(0, -0.07, 0), r = V(-6, 0, 0), e = "entree" },
					{ 0.74, p = V(0, 0.012, 0), r = V(1, 0, 0), e = "sortie" },
					{ 0.95 },
				},
				mainG = {
					{ 0, p = V(-0.27, -2.42, 2.37), doigts = OUVERTE }, -- la main reste en bas, sous l ecran, pendant que l arme bascule (positions calculees dans le repere de l arme)
					{ 0.1, p = V(-0.25, -2.38, 2.2), doigts = OUVERTE, e = "lineaire" },
					{ 0.2, p = V(-0.18, -2.21, 1.63), doigts = OUVERTE, e = "lineaire" },
					{ 0.3, p = V(-0.1, -1.67, 0.89), doigts = OUVERTE, e = "lineaire" },
					{ 0.37, p = V(-0.07, -1.5, 0.56), doigts = OUVERTE, e = "lineaire" },
					{ 0.44, p = V(-0.05, -1.03, 0.13), doigts = OUVERTE, e = "lineaire" },
					{ 0.5, p = V(-0.03, -0.35, -0.09), doigts = OUVERTE, e = "lineaire" },
					{ 0.55, p = V(0, 0, 0), ferme = 1, e = "entree" },
					{ 0.95 },
				},
			},
			ranger = {
				duree = 0.55, garde = true,
				arme = { { 0 }, { 0.1, p = V(0, -0.03, 0), r = V(-2, 0, 0) }, { 0.32, p = V(0.12, 0.3, 0.5), r = V(50, 0, -8), e = "entree" }, { 0.55, p = EPAULE.p, r = EPAULE.r } },
				mainG = { { 0 }, { 0.12, p = V(-0.06, -0.1, 0.05), doigts = OUVERTE }, { 0.32, p = V(-0.35, -0.95, 0.51), doigts = OUVERTE }, { 0.55, p = V(-0.25, 0, 1.2), doigts = OUVERTE } },
			},
		},
		-- D : l'arme monte penchee vers toi, la main gauche claque le couteau du disjoncteur, la dynamo s'emballe, puis prise en main.
		D = {
			nom = "Rearmement du disjoncteur",
			sortir = {
				duree = 1.3, pret = 1.08, fondu = 0,
				arme = {
					{ 0, p = BAS_PENCHE.p, r = BAS_PENCHE.r },
					{ 0.4, p = V(-0.06, 0.01, -0.3), r = V(3, 6, 12), e = "sortie" },
					{ 0.64, p = V(-0.06, 0, -0.3), r = V(2.5, 6, 12) },
					{ 0.72, p = V(-0.06, -0.035, -0.3), r = V(0, 6, 10), e = "entree" },
					{ 0.86, p = V(-0.05, 0, -0.28), r = V(2.5, 5, 11), e = "sortie" },
					{ 1.1, p = V(0, -0.015, 0), r = V(-1, 0, 0) },
					{ 1.3 },
				},
				mainG = {
					{ 0, vers = "Couteau", p = V(-0.45, -0.3, 0.5), r = PAUME, doigts = POUCE },
					{ 0.42, vers = "Couteau", p = V(-0.22, 0.08, 0.06), r = PAUME, doigts = POUCE, e = "sortie" },
					{ 0.58, vers = "Couteau", p = V(-0.2, 0.11, 0.06), r = PAUME, doigts = POUCE },
					{ 0.65, vers = "Couteau", p = V(-0.2, 0.05, 0.06), r = PAUME, doigts = POUCE, e = "entree" },
					{ 0.7, vers = "Couteau", p = V(-0.2, -0.06, 0.08), r = PAUME, doigts = POUCE, e = "lineaire" },
					{ 0.84, vers = "Couteau", p = V(-0.2, -0.055, 0.08), r = PAUME, doigts = POUCE },
					{ 1.0, p = V(-0.08, -0.06, 0.06), doigts = OUVERTE },
					{ 1.12, ferme = 0.85, e = "sortie" },
					{ 1.3 },
				},
				pieces = {
					Couteau = { { 0 }, { 0.645 }, { 0.7, r = V(20, 0, 0), e = "lineaire" }, { 0.9, r = V(20, 0, 0) }, { 1.04, e = "rebond" }, { 1.3 } },
					Induit = { axe = AXE, { 0, a = 0 }, { 0.7, a = 0 }, { 1.3, a = 1080, e = "sortie" } },
				},
			},
			ranger = {
				duree = 0.5, garde = true,
				arme = { { 0 }, { 0.08, p = V(0, 0.02, 0), r = V(2, 0, 4) }, { 0.5, p = BAS_PENCHE.p, r = BAS_PENCHE.r, e = "entree" } },
				mainG = { { 0 }, { 0.12, p = V(-0.06, -0.05, 0.05), doigts = OUVERTE }, { 0.5, p = V(-0.3, -0.4, 0.3), doigts = OUVERTE } },
			},
		},
	},
	-- ETAPE 3 : RECHARGE. Le serveur donne 2,4 s (une proposition) : le moteur etire le geste sur cette duree.
	-- Reperes (repere de l'arme, studs a l'ecran) : pompe sous la main gauche ; couteau du disjoncteur au-dessus du rail, vers l'arriere ;
	-- dynamo (Induit) sous le rail, juste devant la main droite ; hublots sur le dessus du rail.
	recharge = {
		-- A : la main gauche ne lache pas la pompe. Arme penchee pour montrer les hublots, trois coups de pompe, la dynamo accelere a chaque coup.
		A = {
			nom = "Trois coups de pompe",
			recharger = {
				duree = 2.4,
				arme = {
					{ 0 },
					{ 0.12, p = V(0, -0.02, 0.01), r = V(-2, 0, 0) },
					{ 0.42, p = V(-0.05, 0.07, 0.03), r = V(7, 5, 20), e = "sortie" },
					{ 0.5, p = V(-0.05, 0.07, 0.03), r = V(7, 5, 20) },
					{ 0.59, p = V(-0.05, 0.065, -0.025), r = V(5.5, 5, 20), e = "entree" },
					{ 0.8, p = V(-0.05, 0.075, 0.04), r = V(8, 5, 21), e = "sortie" },
					{ 0.92, p = V(-0.05, 0.07, 0.03), r = V(7, 5, 20) },
					{ 1.01, p = V(-0.05, 0.065, -0.03), r = V(5.5, 5, 20), e = "entree" },
					{ 1.22, p = V(-0.05, 0.075, 0.04), r = V(8, 5, 21), e = "sortie" },
					{ 1.34, p = V(-0.05, 0.07, 0.03), r = V(7, 5, 20) },
					{ 1.43, p = V(-0.05, 0.06, -0.04), r = V(5, 5, 20), e = "entree" },
					{ 1.68, p = V(-0.05, 0.08, 0.05), r = V(9, 5, 22), e = "sortie" },
					{ 1.98, p = V(-0.05, 0.07, 0.03), r = V(7, 5, 20) },
					{ 2.24, p = V(0, -0.02, 0), r = V(-1, 0, 0) },
					{ 2.4 },
				},
				mainG = {
					{ 0 },
					{ 0.44, ferme = 0.9 },
					{ 0.5, ferme = 0.9 },
					{ 0.58, p = V(0, 0, -0.07), ferme = 0.9, e = "entree" },
					{ 0.64, p = V(0, 0, -0.07), ferme = 0.9 },
					{ 0.78, p = V(0, 0, 0.006), ferme = 0.9, e = "sortie" },
					{ 0.92, ferme = 0.9 },
					{ 1.0, p = V(0, 0, -0.07), ferme = 0.9, e = "entree" },
					{ 1.06, p = V(0, 0, -0.07), ferme = 0.9 },
					{ 1.2, p = V(0, 0, 0.006), ferme = 0.9, e = "sortie" },
					{ 1.34, ferme = 0.9 },
					{ 1.42, p = V(0, 0, -0.085), ferme = 1, e = "entree" },
					{ 1.5, p = V(0, 0, -0.085), ferme = 1 },
					{ 1.66, p = V(0, 0, 0.008), ferme = 0.9, e = "sortie" },
					{ 1.8, ferme = 0.9 },
					{ 2.4 },
				},
				pieces = {
					Pompe = {
						{ 0 }, { 0.5 },
						{ 0.58, p = V(0, 0, -0.07), e = "entree" }, { 0.64, p = V(0, 0, -0.07) }, { 0.78, p = V(0, 0, 0.006), e = "sortie" }, { 0.92 },
						{ 1.0, p = V(0, 0, -0.07), e = "entree" }, { 1.06, p = V(0, 0, -0.07) }, { 1.2, p = V(0, 0, 0.006), e = "sortie" }, { 1.34 },
						{ 1.42, p = V(0, 0, -0.085), e = "entree" }, { 1.5, p = V(0, 0, -0.085) }, { 1.66, p = V(0, 0, 0.008), e = "sortie" }, { 1.8 },
						{ 2.4 },
					},
					Induit = { axe = AXE, { 0, a = 0 }, { 0.58, a = 0 }, { 1.0, a = 300, e = "sortie" }, { 1.42, a = 900, e = "sortie" }, { 2.4, a = 2700, e = "sortie" } },
				},
			},
		},
		-- B : l'idee du FINI.md. La main gauche quitte la pompe, le pouce rabat le couteau du disjoncteur et le tient ferme pendant que la
		-- dynamo s'emballe ; quand il lache, le couteau se rouvre d'un coup.
		B = {
			nom = "Disjoncteur tenu au pouce",
			recharger = {
				duree = 2.4,
				arme = {
					{ 0 },
					{ 0.1, p = V(0, -0.015, 0.01), r = V(-1.5, 0, 0) },
					{ 0.5, p = V(-0.07, 0.03, -0.2), r = V(4, 6, 16), e = "sortie" },
					{ 0.9, p = V(-0.07, 0.025, -0.2), r = V(3.5, 6, 16) },
					{ 0.98, p = V(-0.07, -0.012, -0.2), r = V(1, 6, 14), e = "entree" },
					{ 1.16, p = V(-0.07, 0.03, -0.2), r = V(4, 6, 16), e = "sortie" },
					{ 1.66, p = V(-0.07, 0.03, -0.2), r = V(4, 6, 16) },
					{ 1.74, p = V(-0.07, 0.045, -0.19), r = V(5.5, 6, 16), e = "sortie" },
					{ 2.14, p = V(0, -0.02, 0), r = V(-1, 0, 0) },
					{ 2.4 },
				},
				mainG = {
					{ 0 },
					{ 0.14, p = V(-0.05, -0.04, 0.05), doigts = OUVERTE },
					{ 0.56, vers = "Couteau", p = V(-0.22, 0.08, 0.06), r = PAUME, doigts = POUCE, e = "sortie" },
					{ 0.84, vers = "Couteau", p = V(-0.2, 0.11, 0.06), r = PAUME, doigts = POUCE },
					{ 0.92, vers = "Couteau", p = V(-0.2, 0.05, 0.06), r = PAUME, doigts = POUCE, e = "entree" },
					{ 0.98, vers = "Couteau", p = V(-0.2, -0.06, 0.08), r = PAUME, doigts = POUCE, e = "lineaire" },
					{ 1.62, vers = "Couteau", p = V(-0.2, -0.055, 0.08), r = PAUME, doigts = POUCE },
					{ 1.72, vers = "Couteau", p = V(-0.22, 0.12, 0.06), r = PAUME, doigts = OUVERTE, e = "sortie" },
					{ 2.1, p = V(-0.06, -0.05, 0.05), doigts = OUVERTE },
					{ 2.24, ferme = 0.85, e = "entree" },
					{ 2.4 },
				},
				pieces = {
					Couteau = { { 0 }, { 0.925 }, { 0.98, r = V(20, 0, 0), e = "lineaire" }, { 1.63, r = V(20, 0, 0) }, { 1.78, e = "rebond" }, { 2.4 } },
					Induit = { axe = AXE, { 0, a = 0 }, { 0.98, a = 0 }, { 1.66, a = 1700, e = "lineaire" }, { 2.4, a = 2600, e = "sortie" } },
				},
			},
		},
		-- C : l'arme se leve pour montrer la dynamo, sous le rail. La main gauche la lance a la main, deux grands coups de paume.
		C = {
			nom = "Dynamo lancee a la main",
			recharger = {
				duree = 2.4,
				arme = {
					{ 0 },
					{ 0.1, p = V(0, -0.02, 0.01), r = V(-2, 0, 0) },
					{ 0.52, p = V(-0.16, 0.3, 0.3), r = V(54, 8, -10), e = "sortie" },
					{ 0.7, p = V(-0.16, 0.29, 0.3), r = V(53, 8, -10) },
					{ 0.76, p = V(-0.16, 0.27, 0.3), r = V(51, 8, -11), e = "entree" },
					{ 0.98, p = V(-0.16, 0.3, 0.3), r = V(54, 8, -10), e = "sortie" },
					{ 1.12, p = V(-0.16, 0.29, 0.3), r = V(53, 8, -10) },
					{ 1.18, p = V(-0.16, 0.265, 0.3), r = V(50.5, 8, -11), e = "entree" },
					{ 1.42, p = V(-0.16, 0.3, 0.3), r = V(54, 8, -10), e = "sortie" },
					{ 1.8, p = V(-0.16, 0.3, 0.3), r = V(54, 8, -10) },
					{ 2.16, p = V(0, -0.03, 0), r = V(-2, 0, 0), e = "entree" },
					{ 2.3, p = V(0, 0.008, 0), r = V(0.5, 0, 0), e = "sortie" },
					{ 2.4 },
				},
				mainG = {
					{ 0 },
					{ 0.16, p = V(-0.06, -0.04, 0.05), doigts = OUVERTE },
					{ 0.62, vers = "Induit", p = V(-0.25, 0.14, 0), doigts = OUVERTE, e = "sortie" },
					{ 0.7, vers = "Induit", p = V(-0.24, 0.13, 0), doigts = OUVERTE },
					{ 0.76, vers = "Induit", p = V(-0.18, 0, 0), doigts = OUVERTE, e = "entree" },
					{ 0.86, vers = "Induit", p = V(-0.21, -0.15, 0.02), doigts = OUVERTE, e = "sortie" },
					{ 1.1, vers = "Induit", p = V(-0.24, 0.13, 0), doigts = OUVERTE },
					{ 1.18, vers = "Induit", p = V(-0.18, 0, 0), doigts = OUVERTE, e = "entree" },
					{ 1.28, vers = "Induit", p = V(-0.21, -0.16, 0.02), doigts = OUVERTE, e = "sortie" },
					{ 1.6, vers = "Induit", p = V(-0.32, -0.1, 0), doigts = OUVERTE },
					{ 2.02, p = V(-0.06, -0.05, 0.05), doigts = OUVERTE },
					{ 2.2, ferme = 0.9, e = "entree" },
					{ 2.4 },
				},
				pieces = {
					Induit = { axe = AXE, { 0, a = 0 }, { 0.76, a = 0 }, { 0.86, a = 220, e = "lineaire" }, { 1.18, a = 560, e = "sortie" }, { 1.28, a = 900, e = "lineaire" }, { 2.4, a = 3100, e = "sortie" } },
				},
			},
		},
		-- D : d'une seule main. La main gauche lache, l'arme monte puis claque vers le bas : le couteau se referme tout seul sous le choc,
		-- la dynamo part. La main gauche rattrape la pompe, puis le couteau se rouvre.
		D = {
			nom = "Coup sec d'une main",
			recharger = {
				duree = 2.4,
				arme = {
					{ 0 },
					{ 0.1, p = V(0, -0.03, 0.02), r = V(-4, 0, 0) },
					{ 0.42, p = V(0.02, 0.14, 0.06), r = V(34, 0, -6), e = "sortie" },
					{ 0.56, p = V(0.02, 0.15, 0.07), r = V(36, 0, -6) },
					{ 0.68, p = V(0, -0.07, -0.02), r = V(-9, 0, 4), e = "entree" },
					{ 0.82, p = V(0, -0.02, 0), r = V(-3, 0, 6), e = "sortie" },
					{ 1.06, p = V(-0.04, 0.03, 0), r = V(4, 4, 18) },
					{ 1.7, p = V(-0.04, 0.035, 0), r = V(5, 4, 19) },
					{ 2.08, p = V(0, -0.02, 0), r = V(-1, 0, 0) },
					{ 2.4 },
				},
				mainG = {
					{ 0 },
					{ 0.08, p = V(-0.05, -0.04, 0.04), doigts = OUVERTE },
					{ 0.42, p = V(-0.18, -0.7, 0.45), doigts = OUVERTE },
					{ 0.56, p = V(-0.18, -0.74, 0.47), doigts = OUVERTE },
					{ 0.7, p = V(-0.2, -0.02, 0.2), doigts = OUVERTE, e = "lineaire" },
					{ 0.98, p = V(-0.06, -0.05, 0.05), doigts = OUVERTE },
					{ 1.1, ferme = 1, e = "entree" },
					{ 1.34, ferme = 0.85 },
					{ 2.4 },
				},
				pieces = {
					Couteau = { { 0 }, { 0.66 }, { 0.71, r = V(20, 0, 0), e = "entree" }, { 0.77, r = V(14, 0, 0) }, { 0.84, r = V(20, 0, 0) }, { 1.62, r = V(20, 0, 0) }, { 1.78, e = "rebond" }, { 2.4 } },
					Induit = { axe = AXE, { 0, a = 0 }, { 0.7, a = 0 }, { 1.5, a = 1500, e = "sortie" }, { 2.4, a = 2500, e = "sortie" } },
				},
			},
		},
	},
}
