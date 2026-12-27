--!nonstrict
-- 52C CATENAIRE : gestes de l'arme. Seule la discussion de la Catenaire modifie ce fichier. Format : ../CONSIGNES.md
-- Reperes du modele (studs du modele, x 0,3 a l'ecran) : dessous du transformateur y = -0,84 (attache MainGauche, z = -1,10) ;
-- bloc « 72 V » de z = -0,9 a -0,4, dessous a y = -1,10 ; fusibles et dynamos au-dessus de y = -0,3.
local V = Vector3.new
local X = V(1, 0, 0) -- axe des dynamos, des bras du pantographe et de l'interrupteur (Y de Blender)

-- Doigts de la main gauche : { index, majeur, annulaire, auriculaire, pouce }
local OUVERTE = { -0.55, -0.5, -0.45, -0.4, -0.6 }
local POINTE = { -0.85, 0.7, 0.8, 0.85, 0.3 } -- l'index tendu, les autres replies : pour basculer l'interrupteur

-- Poses hors de l'ecran (l'arme pivote autour de la main droite)
local BAS = { p = V(0.08, -0.85, 0.2), r = V(-44, 0, -6) } -- sous l'ecran, bouche vers le bas
local COTE = { p = V(1.05, -0.7, 0.3), r = V(-8, 10, -70) } -- en bas a droite, couchee, dynamos vers le joueur
local EPAULE = { p = V(0.5, 0.1, 0.8), r = V(80, -12, -18) } -- bouche au ciel, par-dessus l'epaule droite
-- Main gauche en attente, loin de la prise (decalage depuis la prise, repere de l'arme)
local LOIN = V(-0.3, -0.45, 0.4)
-- Arme presentee : relevee et roulee, la face gauche (dynamos, fusibles, interrupteur) tournee vers le joueur
local MONTRE = { p = V(-0.1, 0.24, 0.02), r = V(6, 10, -28) }
-- Arme de profil : bouche tournee vers la gauche, le pantographe et la face gauche se lisent en entier
local PROFIL = { p = V(-0.2, 0.16, 0.05), r = V(10, 34, -14) }
-- Bout de l'index sur l'interrupteur gauche (decalage du creux de la main depuis le pivot de l'interrupteur).
-- La main vient par dessous, doigts vers le haut, paume vers l'arme (DRESSEE) : elle ne passe pas devant les dynamos ni les fusibles.
local DOIGT = V(-0.02, -0.22, -0.06)
local DRESSEE = V(0, 180, 90)

-- RECHARGE. Les fusibles glissent sur leur axe incline (haut et arriere). Le fusible arriere de chaque cote (G1, D1) est
-- grille par dessin : on n'y touche pas, il sert de repere fixe a la main. On change G2 et G3, ceux qui s'eteignent au tir.
-- Essais au banc : une main qui pince par le haut ou par le cote cache toute l'arme (elle passe devant l'oeil). Ce qui marche :
-- arme de profil (CHARGE), main DRESSEE venue par dessous, l'index crochete l'anneau ; les fusibles et le transformateur restent visibles.
local U = V(0, 0.888, 0.46)
local TIRE = U * 0.2 -- fusible sorti de sa bride
local CHARGE = { p = V(-0.2, 0.2, 0.05), r = V(8, 30, -20) }
local CROCHET = { 0.35, 0.9, 0.9, 0.9, 0.5 } -- l'index en crochet dans l'anneau, les autres doigts replies
local CROCHET2 = { 0.35, 0.35, 0.9, 0.9, 0.5 } -- index et majeur : deux anneaux
local TENDU = { -0.6, 0.9, 0.9, 0.9, 0.3 } -- l'index tendu avant de crocheter
-- Creux de la main (depuis le pivot de G1, fixe) quand l'index est dans l'anneau de G2
local H2 = V(-0.05, 0.07, -0.015)
local APPROCHE = V(-0.03, -0.07, 0.02) -- la main arrive par dessous
local LACHE = V(-0.08, -0.1, 0.08) -- la main quitte la prise
local POCHE = V(-0.4, -0.8, 0.3) -- depuis G1 : main hors de l'ecran, en bas : jette le fusible et en prend un neuf
-- Doigts a plat sur la grande dynamo (main DRESSEE), haut de la course ; la main descend de COURSE pour la lancer
local VOLANT = V(-0.1, -0.12, 0)
local COURSE = V(0, -0.15, 0)
local function K(t, pose, dp, dr, e)
	return { t, p = pose.p + (dp or V(0, 0, 0)), r = pose.r + (dr or V(0, 0, 0)), e = e }
end

-- Pantographe : les deux bras se referment (griffes presque jointes) puis s'ouvrent. Angles en degres, bras du haut ; le bas est en miroir.
local function bras(signe, cles)
	local t = { axe = X }
	for _, c in cles do
		table.insert(t, { c[1], a = signe * c[2], e = c[3] })
	end
	return t
end
local FERME = -11 -- bras du haut referme (griffes a 0,06 stud du modele l'une de l'autre)

return {
	etape = "recharge",
	choix = { mains = "B", sortie = "C" },
	groupes = {
		Dynamo_Grande_G = { "Dynamo_Grande_G", "Dynamo_Grande_D" },
		Dynamo_Petite_G = { "Dynamo_Petite_G", "Dynamo_Petite_D" },
		Interrupteur_G = { "Interrupteur_G", "Interrupteur_D" },
		Fusible_G2 = { "Fusible_G2", "Verre_G2" },
		Fusible_G3 = { "Fusible_G3", "Verre_G3" },
	},
	mains = {
		-- A : l'etat d'avant les animations (pose du M4A1 a droite, poing du Striker a gauche sur l'attache MainGauche).
		-- Vu de cote au banc : le poing se referme sur la cuve du transformateur et la cache, le pouce monte sur la petite dynamo.
		A = { nom = "Etat actuel : poing ferme sur le transformateur", droite = 3, gauche = 44, snap = "MainGauche", bas = 0 },
		-- B (CHOISIE) : main gauche a plat, en coupe sous le transformateur, l'avant-bras arrive de la gauche (facon COD).
		B = { nom = "Main a plat sous le transformateur, bras de cote", droite = 3, gauche = 3, snap = "MainGauche", bas = -0.03,
			g = V(0, 0, 0.04), doigtsG = { -0.15, -0.15, -0.15, -0.15, -0.1 }, coudeG = V(-0.6, 0.15, 0.2) },
		-- C : la main gauche recule sous le bloc « 72 V », prise courte, coude rentre ; le transformateur reste entierement libre.
		C = { nom = "Prise courte sous le bloc 72 V", droite = 3, gauche = 3, snap = "MainGauche", bas = -0.085,
			g = V(0, 0, 0.2), doigtsG = 0.15 },
		-- D : arme relevee et un peu penchee : la main droite se voit dans la crosse evidee, les dynamos font face au joueur.
		D = { nom = "Arme relevee, les deux mains visibles", droite = 3, gauche = 3, snap = "MainGauche", bas = -0.03,
			g = V(0, 0, 0.04), doigtsG = { -0.15, -0.15, -0.15, -0.15, -0.1 }, coudeG = V(-0.25, 0, 0.1),
			tenue = { p = V(-0.06, 0.22, -0.02), r = V(2, 3, -8) } },
	},
	sortie = {
		-- A : la plus sobre. Monte d'en bas, depasse un peu, s'affaisse (arme lourde), se pose. La main gauche arrive apres l'arme.
		A = {
			nom = "Montee franche : d'en bas, courte et lourde",
			sortir = {
				duree = 0.66, pret = 0.5,
				arme = {
					{ 0, p = BAS.p, r = BAS.r },
					{ 0.32, p = V(0, 0.045, -0.02), r = V(5, 0, 1.5), e = "sortie" },
					{ 0.48, p = V(0, -0.025, 0.006), r = V(-1.4, 0, -0.4) },
					{ 0.66 },
				},
				mainG = {
					{ 0, p = LOIN, doigts = OUVERTE },
					{ 0.16, p = LOIN * 0.8, doigts = OUVERTE },
					{ 0.4, p = V(0, -0.025, 0.01), ferme = 0.1, e = "sortie" },
					{ 0.54 },
				},
			},
			ranger = {
				duree = 0.44, garde = true,
				arme = { { 0 }, { 0.1, p = V(0, 0.025, -0.01), r = V(3, 0, 0) }, { 0.44, p = BAS.p, r = BAS.r, e = "entree" } },
				mainG = { { 0 }, { 0.12, p = V(-0.06, -0.08, 0.06), doigts = OUVERTE }, { 0.44, p = LOIN, doigts = OUVERTE } },
			},
		},
		-- B : l'arme monte griffes fermees ; a l'arrivee le pantographe se deploie d'un coup de ressort et l'arme tressaute.
		B = {
			nom = "Pantographe : les griffes se deploient a l'arrivee",
			sortir = {
				duree = 0.9, pret = 0.8,
				arme = {
					{ 0, p = BAS.p, r = BAS.r },
					{ 0.34, p = PROFIL.p + V(0, 0.03, 0), r = PROFIL.r + V(3, 2, -2), e = "sortie" }, -- arrive de profil, griffes fermees
					{ 0.5, p = PROFIL.p, r = PROFIL.r },
					{ 0.58, p = PROFIL.p + V(0, 0.02, 0.03), r = PROFIL.r + V(2.6, 0, 0.6), e = "entree" }, -- le coup de ressort des bras secoue l'arme
					{ 0.68, p = PROFIL.p, r = PROFIL.r },
					{ 0.82, p = V(0.006, -0.012, -0.004), r = V(-0.8, -1.5, 0.6) },
					{ 0.9 },
				},
				mainG = {
					{ 0, p = LOIN, doigts = OUVERTE },
					{ 0.18, p = LOIN * 0.75, doigts = OUVERTE },
					{ 0.42, p = V(0, -0.02, 0.01), ferme = 0.1, e = "sortie" },
					{ 0.56, ferme = 0.35 }, -- la main serre quand les bras claquent
					{ 0.8 },
				},
				pieces = {
					Bras_Haut = bras(1, { { 0, FERME }, { 0.5, FERME }, { 0.57, 7, "entree" }, { 0.68, -2.5 }, { 0.8, 1 }, { 0.9, 0 } }),
					Bras_Bas = bras(-1, { { 0, FERME }, { 0.52, FERME }, { 0.59, 7, "entree" }, { 0.7, -2.5 }, { 0.82, 1 }, { 0.9, 0 } }),
				},
			},
			ranger = {
				duree = 0.56, garde = true,
				arme = { { 0 }, { 0.2, p = V(0, 0.02, -0.01), r = V(2.5, 0, 0) }, { 0.56, p = BAS.p, r = BAS.r, e = "entree" } },
				mainG = { { 0 }, { 0.22, p = V(-0.05, -0.07, 0.05), doigts = OUVERTE }, { 0.56, p = LOIN, doigts = OUVERTE } },
				pieces = {
					Bras_Haut = bras(1, { { 0, 0 }, { 0.05, 3 }, { 0.18, FERME, "entree" }, { 0.56, FERME } }),
					Bras_Bas = bras(-1, { { 0, 0 }, { 0.06, 3 }, { 0.2, FERME, "entree" }, { 0.56, FERME } }),
				},
			},
		},
		-- C (CHOISIE) : l'arme arrive par la droite, couchee, face gauche vers le joueur ; l'index bascule l'interrupteur,
		-- les dynamos demarrent (la grande dans un sens, la petite dans l'autre), puis l'arme se pose dans la main.
		C = {
			nom = "Mise sous tension : l'interrupteur lance les dynamos",
			sortir = {
				duree = 1.2, pret = 1.02,
				arme = {
					{ 0, p = COTE.p, r = COTE.r },
					{ 0.3, p = MONTRE.p, r = MONTRE.r, e = "sortie" },
					{ 0.47, p = MONTRE.p + V(0.004, -0.006, 0), r = MONTRE.r + V(-0.6, 0, 1) },
					{ 0.53, p = MONTRE.p + V(0.02, 0.006, 0), r = MONTRE.r + V(0.6, 1.5, -2.5), e = "entree" }, -- le doigt pousse
					{ 0.66, p = MONTRE.p, r = MONTRE.r },
					{ 0.94, p = V(0, -0.025, 0.004), r = V(-1.2, 0, 0.8), e = "doux" },
					{ 1.08, p = V(0, 0.006, 0), r = V(0.4, 0, -0.2) },
					{ 1.2 },
				},
				mainG = {
					{ 0, vers = "Interrupteur_G", p = DOIGT + V(-0.1, -0.5, 0.2), r = DRESSEE, doigts = OUVERTE },
					{ 0.3, vers = "Interrupteur_G", p = DOIGT + V(-0.03, -0.07, 0.03), r = DRESSEE, doigts = POINTE, e = "sortie" },
					{ 0.46, vers = "Interrupteur_G", p = DOIGT + V(-0.02, -0.05, 0.02), r = DRESSEE, doigts = POINTE },
					{ 0.51, vers = "Interrupteur_G", p = DOIGT, r = DRESSEE, doigts = POINTE, e = "entree" },
					{ 0.62, vers = "Interrupteur_G", p = DOIGT + V(-0.02, -0.04, 0.01), r = DRESSEE, doigts = POINTE },
					{ 0.78, p = V(-0.1, -0.2, 0.2), r = V(0, 60, 40), doigts = OUVERTE },
					{ 0.98, p = V(0, -0.02, 0.01), ferme = 0.1, e = "sortie" },
					{ 1.1 },
				},
				pieces = {
					Interrupteur_G = { axe = X, { 0, a = -40 }, { 0.49, a = -40 }, { 0.53, a = 7, e = "entree" }, { 0.6, a = 0 }, { 1.2, a = 0 } },
					Dynamo_Grande_G = { axe = X, { 0, a = 0 }, { 0.53, a = 0 }, { 1.2, a = 720, e = "sortie" } },
					Dynamo_Petite_G = { axe = X, { 0, a = 0 }, { 0.55, a = 0 }, { 1.2, a = -1080, e = "sortie" } },
				},
			},
			ranger = {
				duree = 0.62, garde = true,
				arme = {
					{ 0 },
					{ 0.18, p = V(-0.03, 0.06, 0), r = V(2, 4, -10) },
					{ 0.26, p = V(-0.02, 0.065, 0), r = V(2.4, 5, -12) },
					{ 0.62, p = COTE.p, r = COTE.r, e = "entree" },
				},
				mainG = {
					{ 0 },
					{ 0.17, vers = "Interrupteur_G", p = DOIGT + V(-0.02, -0.03, 0.01), r = DRESSEE, doigts = POINTE },
					{ 0.22, vers = "Interrupteur_G", p = DOIGT + V(0, 0.01, 0), r = DRESSEE, doigts = POINTE, e = "entree" },
					{ 0.32, vers = "Interrupteur_G", p = DOIGT + V(-0.03, -0.05, 0.02), r = DRESSEE, doigts = POINTE },
					{ 0.62, vers = "Interrupteur_G", p = DOIGT + V(-0.1, -0.5, 0.2), r = DRESSEE, doigts = OUVERTE },
				},
				pieces = {
					Interrupteur_G = { axe = X, { 0, a = 0 }, { 0.2, a = 0 }, { 0.24, a = -46, e = "entree" }, { 0.3, a = -40 }, { 0.62, a = -40 } },
				},
			},
		},
		-- D : la main droite la descend de l'epaule, bouche au ciel, un temps d'arret, puis elle tombe de tout son poids
		-- dans la main gauche ; les dynamos tournent d'un cran sous le choc et reviennent.
		D = {
			nom = "De l'epaule : elle tombe de tout son poids dans la main",
			sortir = {
				duree = 1.0, pret = 0.84,
				arme = {
					{ 0, p = EPAULE.p, r = EPAULE.r },
					{ 0.3, p = V(0.14, 0.14, -0.04), r = V(46, -7, -20), e = "sortie" },
					{ 0.44, p = V(0.13, 0.15, -0.05), r = V(49, -7, -21) },
					{ 0.7, p = V(0, -0.055, -0.01), r = V(-4, 0, 1.6), e = "entree" },
					{ 0.85, p = V(0, 0.012, 0), r = V(1, 0, -0.5) },
					{ 1.0 },
				},
				mainG = {
					{ 0, p = V(-0.45, -0.2, 0.85), doigts = OUVERTE },
					{ 0.36, p = V(-0.2, -0.28, 0.6), doigts = OUVERTE },
					{ 0.62, p = V(-0.02, -0.06, 0.05), doigts = OUVERTE, e = "sortie" },
					{ 0.72, p = V(0, -0.012, 0), ferme = 0.3 },
					{ 0.9 },
				},
				pieces = {
					Dynamo_Grande_G = { axe = X, { 0, a = 0 }, { 0.68, a = 0 }, { 0.76, a = 34, e = "sortie" }, { 0.9, a = -7 }, { 1.0, a = 0 } },
					Dynamo_Petite_G = { axe = X, { 0, a = 0 }, { 0.69, a = 0 }, { 0.78, a = -52, e = "sortie" }, { 0.92, a = 10 }, { 1.0, a = 0 } },
				},
			},
			ranger = {
				duree = 0.52, garde = true,
				arme = { { 0 }, { 0.1, p = V(0, -0.02, 0), r = V(-2, 0, 0) }, { 0.52, p = EPAULE.p, r = EPAULE.r, e = "entree" } },
				mainG = { { 0 }, { 0.12, p = V(-0.05, -0.08, 0.06), doigts = OUVERTE }, { 0.52, p = V(-0.45, -0.2, 0.85), doigts = OUVERTE } },
			},
		},
	},
	-- RECHARGE : 2,2 s cote serveur (une proposition). Pendant tout le geste l'arme est de profil (CHARGE) : face gauche vers le joueur.
	recharge = {
		-- A : un seul fusible, geste pose. L'index crochete l'anneau, arrache (l'arme tressaute), jette, ramene un neuf, l'aligne, l'enfonce.
		A = {
			nom = "Un fusible : arrache par l'anneau, un neuf enfonce",
			recharger = {
				duree = 2.2,
				arme = {
					{ 0 },
					{ 0.1, p = V(0, -0.02, 0), r = V(-2, 0, 0) },
					K(0.4, CHARGE, V(0, 0.02, 0), V(2, 2, -3), "sortie"),
					K(0.52, CHARGE),
					K(0.62, CHARGE, V(0, 0.03, 0.012), V(2.5, 0, -3), "entree"), -- l'arme suit le fusible qu'on arrache
					K(0.8, CHARGE, V(0, -0.008, 0), V(-0.6, 0, 1)),
					K(1.5, CHARGE),
					K(1.63, CHARGE, V(0, -0.022, -0.006), V(-2, 0, 2.5), "entree"), -- poussee par le fusible qu'on enfonce
					K(1.8, CHARGE, V(0, 0.006, 0), V(0.5, 0, -0.5)),
					{ 2.04, p = V(0, -0.025, 0), r = V(-1.5, 0, 1) },
					{ 2.2 },
				},
				mainG = {
					{ 0 },
					{ 0.12, p = LACHE, doigts = OUVERTE },
					{ 0.42, vers = "Fusible_G1", p = H2 + APPROCHE, r = DRESSEE, doigts = TENDU, e = "sortie" },
					{ 0.5, vers = "Fusible_G1", p = H2, r = DRESSEE, doigts = CROCHET },
					{ 0.55, vers = "Fusible_G1", p = H2, r = DRESSEE, doigts = CROCHET },
					{ 0.62, vers = "Fusible_G1", p = H2 + TIRE * 1.15, r = DRESSEE, doigts = CROCHET, e = "entree" },
					{ 0.72, vers = "Fusible_G1", p = H2 + TIRE + V(-0.03, 0, 0.02), r = DRESSEE, doigts = CROCHET },
					{ 0.92, vers = "Fusible_G1", p = POCHE, r = DRESSEE, doigts = CROCHET, e = "entree" },
					{ 1.2, vers = "Fusible_G1", p = POCHE, r = DRESSEE, doigts = CROCHET },
					{ 1.46, vers = "Fusible_G1", p = H2 + TIRE * 1.1, r = DRESSEE, doigts = CROCHET, e = "sortie" },
					{ 1.54, vers = "Fusible_G1", p = H2 + TIRE, r = DRESSEE, doigts = CROCHET },
					{ 1.62, vers = "Fusible_G1", p = H2, r = DRESSEE, doigts = CROCHET, e = "entree" },
					{ 1.7, vers = "Fusible_G1", p = H2, r = DRESSEE, doigts = CROCHET },
					{ 1.82, vers = "Fusible_G1", p = H2 + APPROCHE * 1.3, r = DRESSEE, doigts = OUVERTE },
					{ 2.08, p = V(0, -0.03, 0.01), ferme = 0.1, e = "sortie" },
					{ 2.18 },
				},
				pieces = {
					Fusible_G2 = {
						{ 0 },
						{ 0.55 },
						{ 0.62, p = TIRE * 1.15, e = "entree" },
						{ 0.72, p = TIRE + V(-0.03, 0, 0.02), r = V(0, 0, 12) },
						{ 0.92, p = POCHE - H2, r = V(0, 0, 30), v = 0, e = "entree" }, -- jete, hors de l'ecran
						{ 1.2, p = POCHE - H2 }, -- le neuf
						{ 1.46, p = TIRE * 1.1, e = "sortie" },
						{ 1.54, p = TIRE },
						{ 1.62, p = U * -0.008, e = "entree" },
						{ 1.7 },
						{ 2.2 },
					},
				},
			},
		},
		-- B : les deux fusibles d'un coup, a deux doigts ; deux neufs renfonces ensemble, en deux crans (clac, clac). Plus brutal.
		B = {
			nom = "Les deux d'un coup : arraches a deux doigts, renfonces clac, clac",
			recharger = {
				duree = 2.2,
				arme = {
					{ 0 },
					{ 0.08, p = V(0, -0.02, 0), r = V(-2, 0, 0) },
					K(0.34, CHARGE, V(0, 0.02, 0), V(2, 2, -3), "sortie"),
					K(0.44, CHARGE),
					K(0.53, CHARGE, V(0, 0.05, 0.02), V(4.5, 0, -5), "entree"), -- arrachage : l'arme est tiree vers le haut
					K(0.76, CHARGE, V(0, -0.014, 0), V(-1.2, 0, 1.5)),
					K(1.3, CHARGE),
					K(1.42, CHARGE, V(0, -0.02, -0.005), V(-2, 0, 2), "entree"), -- clac : a mi-course
					K(1.56, CHARGE, V(0, 0.004, 0), V(0.4, 0, 0)),
					K(1.67, CHARGE, V(0, -0.03, -0.008), V(-3, 0, 3.5), "entree"), -- clac : a fond
					K(1.86, CHARGE, V(0, 0.008, 0), V(0.6, 0, -0.6)),
					{ 2.05, p = V(0, -0.025, 0), r = V(-1.5, 0, 1) },
					{ 2.2 },
				},
				mainG = {
					{ 0 },
					{ 0.1, p = LACHE, doigts = OUVERTE },
					{ 0.36, vers = "Fusible_G1", p = H2 + APPROCHE, r = DRESSEE, doigts = { -0.6, -0.6, 0.9, 0.9, 0.3 }, e = "sortie" },
					{ 0.44, vers = "Fusible_G1", p = H2, r = DRESSEE, doigts = CROCHET2 },
					{ 0.47, vers = "Fusible_G1", p = H2, r = DRESSEE, doigts = CROCHET2 },
					{ 0.54, vers = "Fusible_G1", p = H2 + TIRE * 1.6, r = DRESSEE, doigts = CROCHET2, e = "entree" },
					{ 0.64, vers = "Fusible_G1", p = H2 + TIRE * 1.4 + V(-0.04, 0, 0.02), r = DRESSEE, doigts = CROCHET2 },
					{ 0.84, vers = "Fusible_G1", p = POCHE, r = DRESSEE, doigts = CROCHET2, e = "entree" },
					{ 1.08, vers = "Fusible_G1", p = POCHE, r = DRESSEE, doigts = CROCHET2 },
					{ 1.3, vers = "Fusible_G1", p = H2 + TIRE * 1.1, r = DRESSEE, doigts = CROCHET2, e = "sortie" },
					{ 1.36, vers = "Fusible_G1", p = H2 + TIRE, r = DRESSEE, doigts = CROCHET2 },
					{ 1.42, vers = "Fusible_G1", p = H2 + TIRE * 0.45, r = DRESSEE, doigts = CROCHET2, e = "entree" },
					{ 1.58, vers = "Fusible_G1", p = H2 + TIRE * 0.55, r = DRESSEE, doigts = CROCHET2 },
					{ 1.67, vers = "Fusible_G1", p = H2, r = DRESSEE, doigts = CROCHET2, e = "entree" },
					{ 1.75, vers = "Fusible_G1", p = H2, r = DRESSEE, doigts = CROCHET2 },
					{ 1.87, vers = "Fusible_G1", p = H2 + APPROCHE * 1.3, r = DRESSEE, doigts = OUVERTE },
					{ 2.1, p = V(0, -0.03, 0.01), ferme = 0.1, e = "sortie" },
					{ 2.19 },
				},
				pieces = {
					Fusible_G2 = {
						{ 0 },
						{ 0.47 },
						{ 0.54, p = TIRE * 1.6, e = "entree" },
						{ 0.64, p = TIRE * 1.4 + V(-0.04, 0, 0.02), r = V(0, 0, 12) },
						{ 0.84, p = POCHE - H2, r = V(0, 0, 30), v = 0, e = "entree" },
						{ 1.08, p = POCHE - H2 },
						{ 1.3, p = TIRE * 1.1, e = "sortie" },
						{ 1.36, p = TIRE },
						{ 1.42, p = TIRE * 0.45, e = "entree" },
						{ 1.58, p = TIRE * 0.55 },
						{ 1.67, p = U * -0.008, e = "entree" },
						{ 1.75 },
						{ 2.2 },
					},
					Fusible_G3 = {
						{ 0 },
						{ 0.48 },
						{ 0.55, p = TIRE * 1.6, e = "entree" },
						{ 0.65, p = TIRE * 1.4 + V(-0.04, 0, 0.02), r = V(0, 0, 12) },
						{ 0.85, p = POCHE - H2, r = V(0, 0, 30), v = 0, e = "entree" },
						{ 1.09, p = POCHE - H2 },
						{ 1.31, p = TIRE * 1.1, e = "sortie" },
						{ 1.37, p = TIRE },
						{ 1.43, p = TIRE * 0.45, e = "entree" },
						{ 1.59, p = TIRE * 0.55 },
						{ 1.68, p = U * -0.008, e = "entree" },
						{ 1.76 },
						{ 2.2 },
					},
				},
			},
		},
		-- C : l'idee du FINI.md en entier. L'index coupe l'interrupteur (les griffes se referment), la main change un fusible,
		-- rallume : les griffes se rouvrent et les dynamos repartent.
		C = {
			nom = "Coupe, change, rallume : les dynamos repartent",
			recharger = {
				duree = 2.2,
				arme = {
					{ 0 },
					{ 0.08, p = V(0, -0.02, 0), r = V(-2, 0, 0) },
					K(0.28, CHARGE, V(0, 0.02, 0), V(2, 2, -3), "sortie"),
					K(0.36, CHARGE, V(0.015, 0.004, 0), V(0.5, 1.2, -2), "entree"), -- le doigt coupe
					K(0.5, CHARGE),
					K(0.76, CHARGE, V(0, 0.03, 0.012), V(2.5, 0, -3), "entree"), -- arrache
					K(0.92, CHARGE, V(0, -0.008, 0), V(-0.6, 0, 1)),
					K(1.4, CHARGE),
					K(1.52, CHARGE, V(0, -0.022, -0.006), V(-2, 0, 2.5), "entree"), -- enfonce
					K(1.66, CHARGE),
					K(1.82, CHARGE, V(0.018, 0.006, 0), V(0.6, 1.5, -2.5), "entree"), -- le doigt rallume
					K(1.92, CHARGE),
					{ 2.1, p = V(0, -0.025, 0.004), r = V(-1.5, 0, 1) },
					{ 2.2 },
				},
				mainG = {
					{ 0 },
					{ 0.1, p = LACHE, doigts = OUVERTE },
					{ 0.29, vers = "Interrupteur_G", p = DOIGT + V(-0.02, -0.05, 0.02), r = DRESSEE, doigts = POINTE, e = "sortie" },
					{ 0.34, vers = "Interrupteur_G", p = DOIGT, r = DRESSEE, doigts = POINTE, e = "entree" },
					{ 0.42, vers = "Interrupteur_G", p = DOIGT + V(-0.02, -0.04, 0.01), r = DRESSEE, doigts = POINTE },
					{ 0.62, vers = "Fusible_G1", p = H2 + APPROCHE, r = DRESSEE, doigts = TENDU },
					{ 0.68, vers = "Fusible_G1", p = H2, r = DRESSEE, doigts = CROCHET },
					{ 0.71, vers = "Fusible_G1", p = H2, r = DRESSEE, doigts = CROCHET },
					{ 0.77, vers = "Fusible_G1", p = H2 + TIRE * 1.15, r = DRESSEE, doigts = CROCHET, e = "entree" },
					{ 0.98, vers = "Fusible_G1", p = POCHE, r = DRESSEE, doigts = CROCHET, e = "entree" },
					{ 1.16, vers = "Fusible_G1", p = POCHE, r = DRESSEE, doigts = CROCHET },
					{ 1.38, vers = "Fusible_G1", p = H2 + TIRE * 1.1, r = DRESSEE, doigts = CROCHET, e = "sortie" },
					{ 1.44, vers = "Fusible_G1", p = H2 + TIRE, r = DRESSEE, doigts = CROCHET },
					{ 1.51, vers = "Fusible_G1", p = H2, r = DRESSEE, doigts = CROCHET, e = "entree" },
					{ 1.58, vers = "Fusible_G1", p = H2, r = DRESSEE, doigts = CROCHET },
					{ 1.76, vers = "Interrupteur_G", p = DOIGT + V(-0.02, -0.05, 0.02), r = DRESSEE, doigts = POINTE },
					{ 1.81, vers = "Interrupteur_G", p = DOIGT, r = DRESSEE, doigts = POINTE, e = "entree" },
					{ 1.9, vers = "Interrupteur_G", p = DOIGT + V(-0.02, -0.04, 0.01), r = DRESSEE, doigts = POINTE },
					{ 2.12, p = V(0, -0.03, 0.01), ferme = 0.1, e = "sortie" },
					{ 2.2 },
				},
				pieces = {
					Interrupteur_G = { axe = X, { 0, a = 0 }, { 0.32, a = 0 }, { 0.36, a = -46, e = "entree" }, { 0.42, a = -40 },
						{ 1.79, a = -40 }, { 1.83, a = 7, e = "entree" }, { 1.9, a = 0 }, { 2.2, a = 0 } },
					Fusible_G2 = {
						{ 0 },
						{ 0.71 },
						{ 0.77, p = TIRE * 1.15, e = "entree" },
						{ 0.98, p = POCHE - H2, r = V(0, 0, 30), v = 0, e = "entree" },
						{ 1.16, p = POCHE - H2 },
						{ 1.38, p = TIRE * 1.1, e = "sortie" },
						{ 1.44, p = TIRE },
						{ 1.51, p = U * -0.008, e = "entree" },
						{ 1.58 },
						{ 2.2 },
					},
					Dynamo_Grande_G = { axe = X, { 0, a = 0 }, { 1.83, a = 0 }, { 2.2, a = 360, e = "sortie" } },
					Dynamo_Petite_G = { axe = X, { 0, a = 0 }, { 1.85, a = 0 }, { 2.2, a = -720, e = "sortie" } },
					Bras_Haut = bras(1, { { 0, 0 }, { 0.36, 0 }, { 0.48, FERME, "sortie" }, { 1.83, FERME }, { 1.9, 6, "entree" }, { 2.02, -2 }, { 2.2, 0 } }),
					Bras_Bas = bras(-1, { { 0, 0 }, { 0.38, 0 }, { 0.5, FERME, "sortie" }, { 1.85, FERME }, { 1.92, 6, "entree" }, { 2.04, -2 }, { 2.2, 0 } }),
				},
			},
		},
		-- D : sans toucher aux fusibles. La main relance la grande dynamo a la volee, trois coups de plus en plus forts.
		D = {
			nom = "A la volee : trois coups de main relancent la dynamo",
			recharger = {
				duree = 2.2,
				arme = {
					{ 0 },
					{ 0.08, p = V(0, -0.02, 0), r = V(-2, 0, 0) },
					K(0.32, CHARGE, V(0, 0.02, 0), V(2, 2, -3), "sortie"),
					K(0.44, CHARGE),
					K(0.56, CHARGE, V(0, -0.03, 0), V(-2.5, 0, 3), "entree"), -- coup 1
					K(0.78, CHARGE, V(0, 0.008, 0), V(0.6, 0, -1)),
					K(0.98, CHARGE, V(0, -0.038, 0), V(-3, 0, 4), "entree"), -- coup 2
					K(1.2, CHARGE, V(0, 0.01, 0), V(0.8, 0, -1)),
					K(1.4, CHARGE, V(0, -0.05, 0), V(-4, 0, 5), "entree"), -- coup 3, le plus fort
					K(1.66, CHARGE, V(0, 0.012, 0), V(1, 0, -1.5)),
					K(1.8, CHARGE),
					{ 2.06, p = V(0, -0.025, 0), r = V(-1.5, 0, 1) },
					{ 2.2 },
				},
				mainG = {
					{ 0 },
					{ 0.1, p = LACHE, doigts = OUVERTE },
					{ 0.4, vers = "Dynamo_Grande_G", p = VOLANT + V(-0.04, 0.03, 0), r = DRESSEE, doigts = OUVERTE, e = "sortie" },
					{ 0.46, vers = "Dynamo_Grande_G", p = VOLANT, r = DRESSEE, doigts = OUVERTE },
					{ 0.56, vers = "Dynamo_Grande_G", p = VOLANT + COURSE, r = DRESSEE, doigts = OUVERTE, e = "entree" },
					{ 0.7, vers = "Dynamo_Grande_G", p = VOLANT + COURSE + V(-0.07, 0.02, 0), r = DRESSEE, doigts = OUVERTE },
					{ 0.88, vers = "Dynamo_Grande_G", p = VOLANT + V(-0.02, 0.01, 0), r = DRESSEE, doigts = OUVERTE },
					{ 0.98, vers = "Dynamo_Grande_G", p = VOLANT + COURSE, r = DRESSEE, doigts = OUVERTE, e = "entree" },
					{ 1.12, vers = "Dynamo_Grande_G", p = VOLANT + COURSE + V(-0.07, 0.02, 0), r = DRESSEE, doigts = OUVERTE },
					{ 1.3, vers = "Dynamo_Grande_G", p = VOLANT + V(-0.02, 0.02, 0), r = DRESSEE, doigts = OUVERTE },
					{ 1.4, vers = "Dynamo_Grande_G", p = VOLANT + COURSE * 1.25, r = DRESSEE, doigts = OUVERTE, e = "entree" },
					{ 1.6, vers = "Dynamo_Grande_G", p = VOLANT + COURSE * 1.6 + V(-0.1, 0, 0.04), r = DRESSEE, doigts = OUVERTE },
					{ 2.08, p = V(0, -0.03, 0.01), ferme = 0.1, e = "sortie" },
					{ 2.18 },
				},
				pieces = {
					Dynamo_Grande_G = { axe = X, { 0, a = 0 }, { 0.46, a = 0 }, { 0.56, a = 130, e = "entree" }, { 0.88, a = 215, e = "sortie" },
						{ 0.98, a = 440, e = "entree" }, { 1.3, a = 610, e = "sortie" }, { 1.4, a = 960, e = "entree" }, { 2.2, a = 2160, e = "sortie" } },
					Dynamo_Petite_G = { axe = X, { 0, a = 0 }, { 0.48, a = 0 }, { 0.58, a = -195, e = "entree" }, { 0.9, a = -320, e = "sortie" },
						{ 1.0, a = -660, e = "entree" }, { 1.32, a = -915, e = "sortie" }, { 1.42, a = -1440, e = "entree" }, { 2.2, a = -3240, e = "sortie" } },
				},
			},
		},
	},
}
