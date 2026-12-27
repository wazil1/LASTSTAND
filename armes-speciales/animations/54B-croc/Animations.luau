--!nonstrict
-- 54B CROC : gestes de l'arme. Seule la discussion du Croc modifie ce fichier. Format : ../CONSIGNES.md
local V = Vector3.new

-- Prise validee (mains B) : main gauche centree sur la corde, doigts refermes.
local PRISE = { 0.7, 0.75, 0.8, 0.85, 0.5 }
local OUVERTE = { -0.55, -0.5, -0.45, -0.4, -0.6 }
local function mains(extra)
	local t = { droite = 29, gauche = 29, snap = "MainGauche", bas = -0.06, g = V(0, 0, 0.06), doigtsG = PRISE, doigtsD = 0.4 }
	for k, v in extra do
		t[k] = v
	end
	return t
end

-- Poses hors de l'ecran (l'arme pivote autour de la main droite)
local BAS = { p = V(0.1, -0.78, 0.2), r = V(-42, 0, -8) } -- sous l'ecran, bouche vers le bas
local COTE = { p = V(1.0, -0.75, 0.3), r = V(-10, 8, -78) } -- en bas a droite, couchee, tambour vers le joueur
local EPAULE = { p = V(0.5, 0.05, 0.75), r = V(78, -12, -20) } -- bouche au ciel, par-dessus l'epaule droite
local CIEL = { p = V(0.16, 0.14, -0.06), r = V(54, -8, -24) } -- croc au ciel, arme dressee a droite de l'ecran (sortie C validee, recharge D)
local GUET = V(-0.5, -0.15, 0.9) -- main gauche qui attend l'arme, en bas, sans passer devant le tambour
-- Main gauche en attente, loin de la poignee (repere de l'arme)
local LOIN = V(-0.32, -0.42, 0.4)

-- RECHARGE (2,6 s cote serveur : une proposition) -----------------------------------------------------------------
local Z0 = V(0, 0, 0)
local function K(t, pose, dp, dr, e) -- cle d'arme : une pose de base, plus un ecart
	return { t, p = pose.p + (dp or Z0), r = pose.r + (dr or Z0), e = e }
end
local MONTRE = { p = V(-0.1, 0.38, 0.04), r = V(12, 12, -36) } -- arme relevee et roulee : le tambour face au joueur
local BARILLET = { p = V(-0.08, 0.36, 0.02), r = V(8, 20, -30) } -- un peu plus tournee : la vitre gauche de face
local ATELIER = { p = V(-0.12, 0.4, 0.03), r = V(13, 14, -36) } -- comme MONTRE, un peu plus haute : tambour, volant, ressort et chien gauches a vue
local SOUS = V(-0.02, -0.2, 0) -- paume sous le tambour (depuis son axe, repere de l'arme)
local EN_BAS = V(-0.08, -1.3, 0.22) -- tambour sorti de l'ecran par le bas (arme en MONTRE)
local CHUTE = V(-0.05, -0.78, 0.97) -- tambour tombe hors de l'ecran quand l'arme est dressee (CIEL)
local TAMB = V(0, -0.09, 0.495) -- de la poignee avant a l'axe du tambour : pour une main qui ne suit pas le tambour
local LACHE = V(-0.03, -0.05, 0.03) -- la main gauche quitte la poignee

-- Variante C : la manivelle. Trois poussees lancent les volants, qui ralentissent ; les bielles suivent.
local POUSSEES = { 0.66, 1.06, 1.46 }
local function elan(t)
	local s = 0
	for _, t0 in POUSSEES do
		if t > t0 then
			s += 1 - math.exp(-(t - t0) / 0.3)
		end
	end
	return s
end
local function volant()
	local cles, fin = { axe = V(1, 0, 0) }, elan(2.6)
	for i = 0, 65 do
		local t = i * 0.04
		table.insert(cles, { t, a = -1440 * elan(t) / fin, e = "lineaire" })
	end
	return cles
end
local function bielle()
	local cles, fin = {}, elan(2.6)
	for i = 0, 65 do
		local t = i * 0.04
		local a = math.rad(1440 * elan(t) / fin)
		table.insert(cles, { t, p = V(0, 0.012 * math.sin(a), 0.03 * (math.cos(a) - 1)), e = "lineaire" })
	end
	return cles
end
local function chien(retard) -- tombe, puis se rearme d'un cran a chaque poussee
	local d = retard or 0
	return {
		axe = V(1, 0, 0),
		{ 0, a = 0 },
		{ 0.3 + d, a = 0 },
		{ 0.38 + d, a = -24, e = "entree" },
		{ 0.72 + d, a = -24 },
		{ 0.84 + d, a = -16, e = "rebond" },
		{ 1.12 + d, a = -16 },
		{ 1.24 + d, a = -8, e = "rebond" },
		{ 1.52 + d, a = -8 },
		{ 1.64 + d, a = 0, e = "rebond" },
		{ 2.6, a = 0 },
	}
end

return {
	etape = "visee", -- l'etape que l'utilisateur est en train de choisir
	choix = { mains = "B", sortie = "C", recharge = "D", tir = "D" }, -- seulement ce que l'utilisateur a valide
	groupes = { Tambour = { "Tambour", "Vitre", "Nuage", "Mains", "Glacons_Tambour", "Lueur_Tambour" } },
	mains = {
		A = { nom = "Etat d'avant : main a plat sous la poignee cordee", droite = 29, gauche = 29, snap = "MainGauche" },
		B = mains({ nom = "Poigne serree : doigts refermes sur la corde" }),
		C = mains({ nom = "Arme remontee : on voit la main droite sur la crosse", doigtsD = { 0.1, 0.6, 0.65, 0.7, 0.4 }, tenue = { p = V(-0.06, 0.2, 0.04) } }),
		D = mains({
			nom = "Arme penchee : le tambour tourne vers toi, coude sorti",
			doigtsD = { 0.1, 0.6, 0.65, 0.7, 0.4 },
			coudeG = V(-0.35, -0.1, 0),
			tenue = { p = V(-0.1, 0.12, 0.02), r = V(0, 0, -14) },
		}),
	},
	sortie = {
		-- A : la plus sobre. Monte d'en bas, depasse un peu, se pose. La main gauche arrive apres l'arme.
		A = {
			nom = "Montee franche : d'en bas, courte et seche",
			sortir = {
				duree = 0.62, pret = 0.46,
				arme = {
					{ 0, p = BAS.p, r = BAS.r },
					{ 0.3, p = V(0, 0.04, -0.02), r = V(5.5, 0, 2), e = "sortie" },
					{ 0.45, p = V(0, -0.02, 0.005), r = V(-1.2, 0, -0.4) },
					{ 0.62 },
				},
				mainG = {
					{ 0, p = LOIN, doigts = OUVERTE },
					{ 0.14, p = LOIN * 0.8, doigts = OUVERTE },
					{ 0.37, p = V(0, -0.025, 0.01), ferme = 0.15, e = "sortie" },
					{ 0.5 },
				},
			},
			ranger = {
				duree = 0.42, garde = true,
				arme = { { 0 }, { 0.09, p = V(0, 0.025, -0.01), r = V(3.5, 0, 0) }, { 0.42, p = BAS.p, r = BAS.r, e = "entree" } },
				mainG = { { 0 }, { 0.11, p = V(-0.06, -0.08, 0.06), doigts = OUVERTE }, { 0.42, p = LOIN, doigts = OUVERTE } },
			},
		},
		-- B : arrive par la droite, couchee, le tambour face au joueur ; elle se redresse en se posant dans la main.
		B = {
			nom = "Par le cote : le tambour passe devant toi",
			sortir = {
				duree = 0.74, pret = 0.58,
				arme = {
					{ 0, p = COTE.p, r = COTE.r },
					{ 0.26, p = V(0.12, 0.06, 0), r = V(4, 10, -38), e = "sortie" },
					{ 0.47, p = V(-0.015, 0.015, -0.01), r = V(1.5, -2, 5), e = "doux" },
					{ 0.6, p = V(0, -0.018, 0), r = V(-0.8, 0, -1) },
					{ 0.74 },
				},
				mainG = {
					{ 0, p = V(-0.4, -0.25, 0.35), doigts = OUVERTE },
					{ 0.3, p = V(-0.2, -0.2, 0.22), doigts = OUVERTE },
					{ 0.5, p = V(0, -0.03, 0.01), ferme = 0.1, e = "sortie" },
					{ 0.62 },
				},
			},
			ranger = {
				duree = 0.46, garde = true,
				arme = { { 0 }, { 0.1, p = V(-0.02, 0.01, 0), r = V(1, -3, 5) }, { 0.46, p = COTE.p, r = COTE.r, e = "entree" } },
				mainG = { { 0 }, { 0.12, p = V(-0.08, -0.08, 0.05), doigts = OUVERTE }, { 0.46, p = V(-0.4, -0.25, 0.35), doigts = OUVERTE } },
			},
		},
		-- C : la main droite la descend de l'epaule, croc au ciel, un temps d'arret, puis elle tombe dans la main gauche.
		C = {
			nom = "Croc au ciel : descend de l'epaule et tombe dans la main",
			sortir = {
				duree = 1.0, pret = 0.84,
				arme = {
					{ 0, p = EPAULE.p, r = EPAULE.r },
					{ 0.3, p = CIEL.p, r = CIEL.r, e = "sortie" },
					{ 0.46, p = CIEL.p + V(-0.01, 0.01, -0.01), r = CIEL.r + V(3, 0, -1) },
					{ 0.72, p = V(0, -0.045, -0.01), r = V(-3.5, 0, 1.5), e = "entree" },
					{ 0.86, p = V(0, 0.012, 0), r = V(1, 0, -0.5) },
					{ 1.0 },
				},
				mainG = {
					{ 0, p = GUET, doigts = OUVERTE },
					{ 0.46, p = GUET * 0.9, doigts = OUVERTE },
					{ 0.7, p = V(0, -0.04, 0.01), doigts = OUVERTE, e = "entree" },
					{ 0.8, ferme = 0.2 },
					{ 0.9 },
				},
			},
			ranger = {
				duree = 0.55, garde = true,
				arme = {
					{ 0 },
					{ 0.1, p = V(0, -0.02, 0), r = V(-2, 0, 0) },
					{ 0.34, p = CIEL.p, r = CIEL.r, e = "sortie" },
					{ 0.55, p = EPAULE.p, r = EPAULE.r, e = "entree" },
				},
				mainG = { { 0 }, { 0.1, doigts = OUVERTE }, { 0.34, p = GUET * 0.9, doigts = OUVERTE }, { 0.55, p = GUET, doigts = OUVERTE } },
			},
		},
		-- D : la piece vedette. L'arme monte penchee, la main gauche lance le tambour (un tour), les volants demarrent, puis prise.
		D = {
			nom = "Tambour lance : la main gauche le fait tourner d'un tour",
			sortir = {
				duree = 1.05, pret = 0.86,
				arme = {
					{ 0, p = BAS.p, r = BAS.r },
					{ 0.28, p = V(-0.05, 0.13, 0.03), r = V(9, 4, -30), e = "sortie" },
					{ 0.42, p = V(-0.05, 0.12, 0.03), r = V(8, 4, -31) },
					{ 0.5, p = V(-0.04, 0.095, 0.03), r = V(6, 3, -27), e = "entree" },
					{ 0.8, p = V(0, -0.02, 0), r = V(-1, 0, 2), e = "doux" },
					{ 0.92, p = V(0, 0.006, 0), r = V(0.4, 0, -0.5) },
					{ 1.05 },
				},
				mainG = {
					{ 0, p = LOIN, doigts = OUVERTE },
					{ 0.2, p = LOIN * 0.7, doigts = OUVERTE },
					{ 0.4, vers = "Tambour", p = V(-0.1, 0.12, 0.1), doigts = OUVERTE, e = "sortie" },
					{ 0.5, vers = "Tambour", p = V(-0.1, -0.1, -0.06), ferme = -0.2, e = "entree" },
					{ 0.64, p = V(-0.08, -0.14, 0.08), doigts = OUVERTE },
					{ 0.84, p = V(0, -0.03, 0.01), ferme = 0.15, e = "sortie" },
					{ 0.95 },
				},
				pieces = {
					Tambour = { axe = V(1, 0, 0), { 0, a = 0 }, { 0.42, a = 0 }, { 1.0, a = 360, e = "sortie" }, { 1.05, a = 360 } },
					Volant_G = { axe = V(1, 0, 0), { 0, a = 0 }, { 0.3, a = 0 }, { 1.05, a = -720, e = "sortie" } },
					Volant_D = { axe = V(1, 0, 0), { 0, a = 0 }, { 0.3, a = 0 }, { 1.05, a = -720, e = "sortie" } },
				},
			},
			ranger = {
				duree = 0.45, garde = true,
				arme = { { 0 }, { 0.1, p = V(0, 0.02, 0), r = V(3, 0, -6) }, { 0.45, p = BAS.p, r = BAS.r, e = "entree" } },
				mainG = { { 0 }, { 0.11, p = V(-0.06, -0.08, 0.06), doigts = OUVERTE }, { 0.45, p = LOIN, doigts = OUVERTE } },
			},
		},
	},
	recharge = {
		-- A : la plus classique. L'arme se releve, la main prend le tambour par dessous, le sort par le bas, en remonte un neuf, le claque.
		A = {
			nom = "Par le bas : tambour vide sorti, tambour neuf claque",
			recharger = {
				duree = 2.6,
				arme = {
					{ 0 },
					{ 0.1, p = V(0, -0.02, 0), r = V(-2, 0, 0) },
					K(0.42, MONTRE, V(0, 0.02, 0), V(2, 0, -3), "sortie"),
					K(0.56, MONTRE),
					K(0.66, MONTRE, V(0, -0.012, 0), V(-1, 0, 2), "entree"),
					K(0.9, MONTRE, V(0, 0.03, 0), V(2, 0, -2), "sortie"),
					K(1.75, MONTRE, V(0, 0.02, 0), V(1, 2, -4)),
					K(1.96, MONTRE),
					K(2.05, MONTRE, V(0, 0.05, 0), V(4, 0, 3), "entree"),
					K(2.2, MONTRE, V(0, -0.01, 0), V(-1, 0, 0)),
					{ 2.44, p = V(0, -0.025, 0), r = V(-1.5, 0, 1) },
					{ 2.6 },
				},
				mainG = {
					{ 0 },
					{ 0.13, p = LACHE, doigts = OUVERTE },
					{ 0.5, vers = "Tambour", p = SOUS + V(-0.03, -0.06, 0), doigts = OUVERTE, e = "sortie" },
					{ 0.58, vers = "Tambour", p = SOUS, ferme = 0.45 },
					{ 2.03, vers = "Tambour", p = SOUS, ferme = 0.45 },
					{ 2.13, vers = "Tambour", p = SOUS + V(0, -0.01, 0), ferme = 0.15 },
					{ 2.27, vers = "Tambour", p = SOUS + V(-0.05, -0.08, 0), doigts = OUVERTE },
					{ 2.5, p = V(0, -0.03, 0.01), ferme = 0.15, e = "sortie" },
					{ 2.58 },
				},
				pieces = {
					Tambour = {
						axe = V(1, 0, 0),
						{ 0, a = 0 },
						{ 0.57, a = 0 },
						{ 0.66, a = -28, e = "entree" }, -- deverrouille d'un quart de tour
						{ 0.9, p = V(-0.02, -0.3, 0.03), a = -28, e = "sortie" }, -- tire vers le bas
						{ 1.18, p = EN_BAS, a = -28, e = "entree" }, -- sort de l'ecran
						{ 1.55, p = EN_BAS, a = 120 }, -- echange, hors de l'ecran
						{ 1.92, p = V(-0.02, -0.26, 0.03), a = 30, e = "sortie" }, -- le neuf, presente dessous
						{ 2.03, p = V(0, 0.012, 0), a = 30, e = "entree" }, -- claque
						{ 2.11, a = 30 },
						{ 2.22, a = 0, e = "entree" }, -- verrouille
						{ 2.6, a = 0 },
					},
				},
			},
		},
		-- B : le tambour sort sur le cote comme un barillet, la main le lance (deux tours, on voit les mains de zombie tourner), puis le reclaque.
		B = {
			nom = "Barillet : il sort sur le cote, deux tours, claque de la paume",
			recharger = {
				duree = 2.6,
				arme = {
					{ 0 },
					{ 0.1, p = V(0.01, -0.015, 0), r = V(-1.5, -2, 2) },
					K(0.4, BARILLET, V(0, 0.015, 0), V(1, 3, -3), "sortie"),
					K(0.54, BARILLET),
					K(0.7, BARILLET, V(-0.012, 0, 0), V(0, -1.5, -2)),
					K(0.98, BARILLET),
					K(1.08, BARILLET, V(0, -0.02, 0), V(-2, 0, -3), "entree"),
					K(1.3, BARILLET, V(0, 0.005, 0), V(0.5, 0, 0)),
					K(1.78, BARILLET),
					K(1.9, BARILLET, V(0.035, 0, 0), V(0, -5, 7), "entree"),
					K(2.08, BARILLET, V(-0.01, 0, 0), V(0, 1.5, -2)),
					{ 2.42, p = V(0, -0.02, 0), r = V(-1, 0, 0.5) },
					{ 2.6 },
				},
				mainG = {
					{ 0 },
					{ 0.13, p = LACHE, doigts = OUVERTE },
					{ 0.5, vers = "Tambour", p = V(-0.06, -0.25, 0), doigts = OUVERTE, e = "sortie" },
					{ 0.57, vers = "Tambour", p = V(-0.05, -0.19, 0), ferme = 0.45 },
					{ 0.74, vers = "Tambour", p = V(-0.05, -0.19, 0), ferme = 0.45 },
					{ 0.86, vers = "Tambour", p = V(-0.08, -0.22, 0.03), doigts = OUVERTE },
					{ 0.99, vers = "Tambour", p = V(-0.1, 0.2, 0.06), ferme = -0.3, e = "sortie" },
					{ 1.08, vers = "Tambour", p = V(-0.1, -0.2, -0.04), ferme = 0.25, e = "entree" },
					{ 1.3, vers = "Tambour", p = V(-0.28, -0.42, 0.1), doigts = OUVERTE, e = "sortie" },
					{ 1.6, vers = "Tambour", p = V(-0.3, -0.36, 0.1), doigts = OUVERTE },
					{ 1.79, vers = "Tambour", p = V(-0.24, 0, 0), doigts = OUVERTE },
					{ 1.89, vers = "Tambour", p = V(-0.13, 0, 0), doigts = OUVERTE, e = "entree" },
					{ 2.02, vers = "Tambour", p = V(-0.13, 0, 0), ferme = -0.2 },
					{ 2.38, p = V(0, -0.03, 0.01), ferme = 0.15, e = "sortie" },
					{ 2.5 },
				},
				pieces = {
					Tambour = {
						axe = V(1, 0, 0),
						{ 0, a = 0 },
						{ 0.58, a = 0 },
						{ 0.73, p = V(-0.2, -0.015, 0), a = 0, e = "rebond" },
						{ 1.03, p = V(-0.2, -0.015, 0), a = 0 },
						{ 1.76, p = V(-0.2, -0.015, 0), a = -720, e = "sortie" },
						{ 1.8, p = V(-0.2, -0.015, 0), a = -720 },
						{ 1.9, p = V(0.012, 0, 0), a = -720, e = "entree" },
						{ 1.98, a = -720 },
						{ 2.6, a = -720 },
					},
				},
			},
		},
		-- C : pas d'echange. La main reste sous le tambour et le remonte de trois crans (un tiers de tour chacun) ; a chaque cran les volants repartent et les chiens se rearment.
		C = {
			nom = "Remontoir : trois crans tires sous le tambour, les volants repartent",
			recharger = {
				duree = 2.6,
				arme = {
					{ 0 },
					{ 0.1, p = V(0, -0.02, 0), r = V(-2, 0, 0) },
					K(0.44, ATELIER, V(0, 0.02, 0), V(2, 0, -2), "sortie"),
					K(0.58, ATELIER),
					K(0.8, ATELIER, V(0, -0.018, 0.012), V(-2, 0, -1.5), "entree"),
					K(0.98, ATELIER),
					K(1.2, ATELIER, V(0, -0.018, 0.012), V(-2, 0, -1.5), "entree"),
					K(1.38, ATELIER),
					K(1.6, ATELIER, V(0, -0.022, 0.014), V(-2.5, 0, -2), "entree"),
					K(1.8, ATELIER, V(0, 0.01, 0), V(1, 0, 0)),
					K(2.02, ATELIER),
					{ 2.42, p = V(0, -0.025, 0), r = V(-1.5, 0, 1) },
					{ 2.6 },
				},
				mainG = {
					{ 0 },
					{ 0.13, p = LACHE, doigts = OUVERTE },
					{ 0.56, vers = "Tambour", p = V(-0.04, -0.25, -0.1), doigts = OUVERTE, e = "sortie" },
					{ 0.66, vers = "Tambour", p = V(-0.03, -0.19, -0.09), ferme = 0.35 },
					{ 0.8, vers = "Tambour", p = V(-0.03, -0.2, 0.07), ferme = 0.45, e = "entree" },
					{ 0.96, vers = "Tambour", p = V(-0.05, -0.26, -0.02), ferme = -0.2 },
					{ 1.06, vers = "Tambour", p = V(-0.03, -0.19, -0.09), ferme = 0.35 },
					{ 1.2, vers = "Tambour", p = V(-0.03, -0.2, 0.07), ferme = 0.45, e = "entree" },
					{ 1.36, vers = "Tambour", p = V(-0.05, -0.26, -0.02), ferme = -0.2 },
					{ 1.46, vers = "Tambour", p = V(-0.03, -0.19, -0.09), ferme = 0.35 },
					{ 1.6, vers = "Tambour", p = V(-0.03, -0.2, 0.07), ferme = 0.45, e = "entree" },
					{ 1.8, vers = "Tambour", p = V(-0.08, -0.3, 0.05), doigts = OUVERTE, e = "sortie" },
					{ 2.24, p = V(0, -0.03, 0.01), ferme = 0.15, e = "sortie" },
					{ 2.36 },
				},
				pieces = {
					Volant_G = volant(),
					Volant_D = volant(),
					Bielle_G = bielle(),
					Bielle_D = bielle(),
					Chien_G = chien(0),
					Chien_D = chien(0.03),
					Tambour = {
						axe = V(1, 0, 0),
						{ 0, a = 0 },
						{ 0.67, a = 0 },
						{ 0.82, a = -120, e = "rebond" },
						{ 1.07, a = -120 },
						{ 1.22, a = -240, e = "rebond" },
						{ 1.47, a = -240 },
						{ 1.62, a = -360, e = "rebond" },
						{ 2.6, a = -360 },
					},
				},
			},
		},
		-- D : reprend la sortie validee. Arme dressee, croc au ciel ; le tambour vide tombe tout seul, le neuf est claque par dessous, puis l'arme retombe dans la main.
		D = {
			nom = "Croc au ciel : le vide tombe, le neuf claque par dessous",
			recharger = {
				duree = 2.6,
				arme = {
					{ 0 },
					{ 0.1, p = V(0, -0.03, 0), r = V(-3, 0, 0) },
					K(0.44, CIEL, V(0, 0.02, 0), V(4, 0, -1), "sortie"),
					K(0.58, CIEL),
					K(0.66, CIEL, V(0, -0.01, 0), V(-1, 0, 1.5), "entree"),
					K(0.8, CIEL, V(0, 0.02, 0), V(1.5, 0, 0)),
					K(1.62, CIEL, V(0, 0.01, 0), V(1, 0, -1)),
					K(1.7, CIEL, V(0, 0.07, 0), V(4, 0, 2), "entree"),
					K(1.86, CIEL, V(0, -0.01, 0), V(-1, 0, 0)),
					K(1.98, CIEL),
					{ 2.26, p = V(0, -0.045, -0.01), r = V(-3.5, 0, 1.5), e = "entree" },
					{ 2.42, p = V(0, 0.012, 0), r = V(1, 0, -0.5) },
					{ 2.6 },
				},
				mainG = {
					{ 0 },
					{ 0.13, p = LACHE, doigts = OUVERTE },
					{ 0.56, p = TAMB + V(-0.17, 0.04, 0.04), doigts = OUVERTE, e = "sortie" },
					{ 0.64, p = TAMB + V(-0.13, 0, 0), ferme = 0.2, e = "entree" },
					{ 0.78, p = TAMB + V(-0.2, -0.1, 0.1), doigts = OUVERTE },
					{ 1.05, p = TAMB + CHUTE + V(-0.1, 0, 0), doigts = OUVERTE, e = "entree" },
					{ 1.3, vers = "Tambour", p = SOUS, ferme = 0.45 },
					{ 1.69, vers = "Tambour", p = SOUS, ferme = 0.45 },
					{ 1.8, vers = "Tambour", p = SOUS + V(0, -0.01, 0), ferme = 0.2 },
					{ 1.96, p = GUET * 0.5, doigts = OUVERTE },
					{ 2.24, p = V(0, -0.04, 0.01), doigts = OUVERTE, e = "entree" },
					{ 2.34, ferme = 0.2 },
					{ 2.46 },
				},
				pieces = {
					Tambour = {
						axe = V(1, 0, 0),
						{ 0, a = 0 },
						{ 0.61, a = 0 },
						{ 0.68, p = V(-0.02, -0.06, 0), a = -10, e = "entree" },
						{ 1.0, p = CHUTE, a = -200, e = "entree" },
						{ 1.3, p = CHUTE, a = 100 },
						{ 1.62, p = V(-0.03, -0.3, 0.12), a = 40, e = "sortie" },
						{ 1.7, p = V(0, 0.015, 0), a = 40, e = "entree" },
						{ 1.78, a = 40 },
						{ 1.9, a = 0, e = "entree" },
						{ 2.6, a = 0 },
					},
				},
			},
		},
	},
	-- TIR. Les chiens, les volants, les detentes et le tambour sont deja animes par l'effet de tir (un canon apres l'autre) :
	-- ici, seulement le recul de l'arme (ressort, CONSIGNES § 10) et le geste des mains.
	tir = {
		-- A : le fusil lourd. Recule droit, leve un peu, revient net. La main gauche se crispe sur la corde.
		A = {
			nom = "Sec et lourd : recule droit, revient net",
			enVisee = 0.6,
			ressort = { p = V(0, 0.03, 0.14), r = V(5, 0, 0), hasard = V(0.4, 0.8, 0.5), raideur = 170, amorti = 16 },
			tir = {
				duree = 0.3,
				mainG = { { 0 }, { 0.05, ferme = 1, e = "entree" }, { 0.16, ferme = 0.95 }, { 0.3 } },
			},
		},
		-- B : la ruade. La bouche monte haut, l'arme roule, rebondit deux fois avant de se calmer. La main gauche glisse.
		B = {
			nom = "Ruade : la bouche monte haut et l'arme rebondit",
			enVisee = 0.5,
			ressort = { p = V(0.01, 0.05, 0.1), r = V(10, -1.5, -4), hasard = V(0.8, 1.5, 1.5), raideur = 125, amorti = 9 },
			tir = {
				duree = 0.5,
				arme = { { 0 }, { 0.08, r = V(0, 0, -3.5), e = "sortie" }, { 0.24, r = V(0, 0, 1.8) }, { 0.5 } },
				mainG = { { 0 }, { 0.06, p = V(0, -0.01, 0.035), ferme = 1, e = "entree" }, { 0.26, p = V(0, 0, 0.01), ferme = 0.9 }, { 0.5 } },
			},
		},
		-- C : le coup dans l'epaule. Presque pas de montee : l'arme part droit vers toi, puis le croc replonge en avant, comme une morsure.
		C = {
			nom = "Morsure : coup droit dans l'epaule, puis le croc replonge",
			enVisee = 0.7,
			ressort = { p = V(0, 0.005, 0.24), r = V(1.5, 0, 0), hasard = V(0.3, 0.5, 0.3), raideur = 250, amorti = 22 },
			tir = {
				duree = 0.42,
				arme = { { 0 }, { 0.1 }, { 0.2, p = V(0, -0.02, -0.035), r = V(-3.5, 0, 0), e = "entree" }, { 0.42 } },
				mainG = { { 0 }, { 0.05, ferme = 1, e = "entree" }, { 0.22, p = V(0, 0, -0.01), ferme = 0.9 }, { 0.42 } },
			},
		},
		-- D : deux canons, deux coups differents. Le canon gauche jette l'arme a droite, le droit la jette a gauche.
		D = {
			nom = "Une-deux : un coup la jette a droite, le suivant a gauche",
			enVisee = 0.6,
			ressort = { p = V(0, 0.02, 0.11), r = V(3.5, 0, 0), hasard = V(0.3, 0.3, 0.3), raideur = 180, amorti = 15 },
			tirs = {
				{
					duree = 0.4,
					arme = { { 0 }, { 0.06, p = V(0.035, 0, 0), r = V(0, -3.5, -7), e = "sortie" }, { 0.22, p = V(-0.005, 0, 0), r = V(0, 0.8, 1.5) }, { 0.4 } },
					mainG = { { 0 }, { 0.05, ferme = 1, e = "entree" }, { 0.2, ferme = 0.9 }, { 0.4 } },
				},
				{
					duree = 0.4,
					arme = { { 0 }, { 0.06, p = V(-0.035, 0, 0), r = V(0, 3.5, 7), e = "sortie" }, { 0.22, p = V(0.005, 0, 0), r = V(0, -0.8, -1.5) }, { 0.4 } },
					mainG = { { 0 }, { 0.05, ferme = 1, e = "entree" }, { 0.2, ferme = 0.9 }, { 0.4 } },
				},
			},
		},
	},
	-- VISEE (clic droit) : deplacement de l'arme. Le point de visee et la cible restent degages (regle 8).
	visee = {
		-- A : l'arme vient au centre, sous le point de visee, canons droits : on vise par dessus les deux canons.
		A = { nom = "Epaulee : au centre, on vise par dessus les canons", p = V(-0.9, 0.3, 0.16), r = V(-2, -9, 0) },
		-- B : arme penchee sur le flanc, a droite du centre : le tambour et ses mains de zombie restent en vue pendant la visee.
		B = { nom = "De biais : arme couchee, le tambour reste en vue", p = V(-0.55, 0.4, 0.1), r = V(-1, -6, -42) },
		-- C : l'arme se serre contre le joueur, basse a droite : tout le centre est libre, meme avec le nuage de bouche.
		C = { nom = "A la hanche : basse et serree, tout le centre libre", p = V(-0.2, -0.06, 0.22), r = V(2, -3, 0) },
		-- D : l'arme monte haut et pres de l'oeil, le croc de bouche sert de guidon juste sous la cible.
		D = { nom = "Au croc : haute et proche, le crochet sert de guidon", p = V(-0.92, 0.44, 0.34), r = V(-3, -10, 0) },
	},
}
