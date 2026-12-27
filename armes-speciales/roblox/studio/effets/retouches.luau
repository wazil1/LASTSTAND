-- Retouches de studio-effets sur les modules de roblox/effets/ : { module ou groupe, texte cherché, texte mis à la place }.
-- "commun" = 54B, 54C, 55C, 57B, 58A ; "elec" = 52A, 52C. Lu par fabriquer.ps1 (disque) et collé dans Studio.
return {
	-- Même mode manuel que Arc.luau
	{ "commun", [[
	correction: CFrame?, -- sans pièce « Racine » seulement : si l'import a tourné les pièces
]], [[
	correction: CFrame?, -- sans pièce « Racine » seulement : si l'import a tourné les pièces
	manuel: boolean?, -- true : pas de connexion, appeler soi-même effet:avancer(dt)
]] },
	{ "commun", [[
	local vivant = true
	local instances]], [[
	local vivant = true
	local emises = 0
	local attentes: { { reste: number, faire: () -> () } } = {}
	local instances]] },
	{ "commun", [[
		e:Emit(math.max(1, math.round(nombre * densite)))
]], [[
		local n = math.max(1, math.round(nombre * densite))
		emises += n
		e:Emit(n)
]] },
	{ "commun", [[
	-- Une seule connexion pour toutes les animations ;]], [[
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

	-- Une seule connexion pour toutes les animations ;]] },
	{ "commun", [[
		if liaison == nil then
			liaison = RunService.PreSimulation:Connect(function(dt: number)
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
			end)
		end
]], [[
		if liaison == nil and not options.manuel then
			liaison = RunService.PreSimulation:Connect(avancer)
		end
]] },
	{ "commun", [[
		task.delay(delai, function()
]], [[
		if options.manuel then
			table.insert(attentes, { reste = delai, faire = f })
			return
		end
		task.delay(delai, function()
]] },
	{ "commun", [[
		apres = apres,
]], [[
		apres = apres,
		avancer = avancer,
		compter = compter,
]] },
	{ "commun", [[
	detruire: (self: Effet) -> (),
]], [[
	eteindre: (self: Effet) -> (),
	avancer: (self: Effet, dt: number) -> (),
	compter: (self: Effet) -> any,
	detruire: (self: Effet) -> (),
]] },
	-- GetJoints ne rend rien hors de Workspace : le module créait alors un second Motor6D
	{ "commun", [[
			for _, j in piece:GetJoints() do
				if j:IsA("Motor6D") and j.Part1 == piece then]], [[
			for _, j in modele:GetDescendants() do
				if j:IsA("Motor6D") and j.Part1 == piece then]] },
	-- eteindre, avancer, compter : mêmes noms que les modules électriques
	{ "54B-croc", [[
	function effet:detruire(): ()
]], [[
	function effet:eteindre(): ()
		if ch.vivant() then
			effet:arreter()
			allume = false
			appliquerLueurs()
		end
	end
	function effet:avancer(dt: number): ()
		ch.avancer(dt)
	end
	function effet:compter(): any
		return ch.compter()
	end
	function effet:detruire(): ()
]] },
	{ "54C-azote", [[
	function effet:detruire(): ()
]], [[
	function effet:eteindre(): ()
		if ch.vivant() then
			effet:arreter()
			allume = false
			appliquerLueurs()
		end
	end
	function effet:avancer(dt: number): ()
		ch.avancer(dt)
	end
	function effet:compter(): any
		return ch.compter()
	end
	function effet:detruire(): ()
]] },
	{ "55C-bonbonne", [[
	function effet:detruire(): ()
]], [[
	function effet:eteindre(): ()
		if ch.vivant() then
			effet:arreter()
			allume = false
			regler()
		end
	end
	function effet:avancer(dt: number): ()
		ch.avancer(dt)
	end
	function effet:compter(): any
		return ch.compter()
	end
	function effet:detruire(): ()
]] },
	{ "57B-chalumeau", [[
	function effet:detruire(): ()
]], [[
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
]] },
	{ "58A-gyroscope", [[
	function effet:detruire(): ()
]], [[
	function effet:eteindre(): ()
		if ch.vivant() then
			effet:arreter()
			allume = false
			appliquerLampes()
		end
	end
	function effet:avancer(dt: number): ()
		ch.avancer(dt)
	end
	function effet:compter(): any
		return ch.compter()
	end
	function effet:detruire(): ()
]] },
	-- Bonbonne : rien n'est validé sauf la lampe de la gueule, donc tout part éteint
	{ "55C-bonbonne", "pulsation = true,", "pulsation = false," },
	{ "55C-bonbonne", "gouttes = true,", "gouttes = false," },
	{ "55C-bonbonne", "souffle = true,", "souffle = false," },
	{ "55C-bonbonne", "fleches = true,", "fleches = false," },
	{ "55C-bonbonne", "chargeur = true,", "chargeur = false," },
	{ "55C-bonbonne", "brume = true,", "brume = false," },
	{ "55C-bonbonne", "vol = true,", "vol = false," },
	{ "55C-bonbonne", "eclats = true,", "eclats = false," },
	{ "55C-bonbonne", "flaque = true,", "flaque = false," },
	-- Électriques : options à plat comme les autres (l'ancienne table `animations` marche encore)
	{ "elec", "export type Options = Arc.OptionsCommunes & { animations: Animations? }", "export type Options = Arc.OptionsCommunes & Animations & { animations: Animations? }" },
	{ "elec", "local idees: Animations = o.animations or {}", "local idees: Animations = (o.animations or o) :: any" },
	{ "elec", [[
	effet:repos()
	return effet]], [[
	effet:eteindre() -- comme les autres armes : rien ne s'allume avant repos() ou tirer()
	return effet]] },
	{ "elec", [[
		local delai = 0
]], [[
		if not allume then
			effet:repos()
		end
		local delai = 0
]] },
	{ "elec", [[
		regie:calmer()
		allumer(1)
]], [[
		regie:calmer()
		allume = true
		allumer(1)
]] },
	{ "elec", [[
		regie:calmer()
		allumer(0)
]], [[
		regie:calmer()
		allume = false
		allumer(0)
]] },
	{ "elec", [[
	local effet = {}
]], [[
	local allume = false
	local effet = {}
]] },
	{ "elec", [[
	-- `cible` : point touché dans le monde]], [[
	-- Coupe le tir en cours, garde les arcs du repos.
	function effet.arreter(_self: any)
		if regie.fini then
			return
		end
		regie:calmer()
		allumer(if allume then 1 else 0)
	end

	-- `cible` : point touché dans le monde]] },
	-- Gyroscope : la lampe du trou noir est déjà posée par l'import ; on l'anime au tir au lieu d'en ajouter deux
	{ "58A-gyroscope", [[
	lampe("Lueur_Trou_D", ch.point(2.80, -0.32, 0.28), 1.6, 3)
	lampe("Lueur_Trou_G", ch.point(2.75, 0.30, -0.10), 1.6, 3)
]], [[
	local lampeTrou: PointLight? = nil
	local trou = ch.base:FindFirstChild("TrouNoir")
	local posee = trou and trou:FindFirstChildOfClass("PointLight")
	local forceTrou = 0
	if posee then
		lampeTrou = posee
		forceTrou = posee.Brightness
		ch.retour(function()
			posee.Brightness = forceTrou
		end)
	else
		lampe("Lueur_Trou_D", ch.point(2.80, -0.32, 0.28), 1.6, 3)
		lampe("Lueur_Trou_G", ch.point(2.75, 0.30, -0.10), 1.6, 3)
	end
]] },
	{ "58A-gyroscope", [[
		flash.Brightness = 7 * elan
]], [[
		if lampeTrou then
			lampeTrou.Brightness = forceTrou * (1 + 0.8 * elan)
		end
		for _, l in voyants do
			l.Enabled = allume
		end
		flash.Brightness = 7 * elan
]] },
	-- Gyroscope : l'éclair de départ était tout blanc et cachait la bouche ; plus petit, violet, coeur noir visible
	{ "58A-gyroscope", [[
		Color = ColorSequence.new(PRESQUE_BLANC), Brightness = 8, Lifetime = NumberRange.new(0.08), ZOffset = 0.2 * s,
		Size = suite({ { 0, 1.3 }, { 0.3, 1.8 }, { 1, 0 } }, s), Transparency = suite({ { 0, 0 }, { 1, 0.4 } }),
]], [[
		Color = couleurs({ { 0, VIOLET_HALO }, { 1, VIOLET } }), Brightness = 2, Lifetime = NumberRange.new(0.08), ZOffset = 0.2 * s,
		Size = suite({ { 0, 1.2 }, { 0.3, 1.6 }, { 1, 0 } }, s), Transparency = suite({ { 0, 0.1 }, { 1, 0.5 } }),
]] },
	{ "58A-gyroscope", "LightEmission = 1, Brightness = 5, Lifetime = NumberRange.new(0.12, 0.26),", "LightEmission = 1, Brightness = 2.5, Lifetime = NumberRange.new(0.12, 0.26)," },
	-- Images demandées dès la création : au premier tir, une bande sans son image est une plaque unie
	{ "commun", [[
	surveillance = modele.Destroying:Connect(fermer)
]], [[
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
]] },
	-- Bonbonne : sans ombre, la lampe de la gueule traverse le chargeur et verdit le tube (vue joueur)
	{ "55C-bonbonne", [[
	-- Le masque des écailles est dans l'image du tube]], [[
	lueur.Shadows = true
	-- Le masque des écailles est dans l'image du tube]] },
	-- Gyroscope : petite lampe rouge près de chaque voyant (oubliée), et force de la lampe du tube réglable
	{ "58A-gyroscope", [[
	porteeBille: number?, -- en studs (60 par défaut)
]], [[
	porteeBille: number?, -- en studs (60 par défaut)
	-- Réglages de lumière, pas des idées :
	forceTube: number?, -- lampe du tube (1,2 par défaut) ; plus faible sur l'améliorée, dont le cuivre rosit
	forceVoyant: number?, -- lampes rouges des voyants (0,5 par défaut) ; 0 : aucune
]] },
	{ "58A-gyroscope", [[
	lampe("Lueur_Tube", ch.point(4.95, 0, 0.05), 1.2, 3)
]], [[
	lampe("Lueur_Tube", ch.point(4.95, 0, 0.05), options.forceTube or 1.2, 3)
	local voyants: { PointLight } = {} -- fixes : elles ne suivent pas le tir
	local forceVoyant = options.forceVoyant or 0.5
	if forceVoyant > 0 then
		for nom, y in { Lueur_Voyant_D = -0.52, Lueur_Voyant_G = 0.52 } do
			table.insert(voyants, ch.lumiere(ch.attache(nom, ch.point(1.27, y, -0.42)), nom, Color3.fromRGB(255, 60, 35), forceVoyant, 1.1))
		end
	end
]] },
	-- Chalumeau : langues sans encoches, largeur réglable
	{ "57B-chalumeau", [[
	vacillement: boolean?, -- la flamme tremble un peu (true par défaut)
]], [[
	vacillement: boolean?, -- la flamme tremble un peu (true par défaut)
	largeurFlamme: number?, -- largeur des langues (1 par défaut)
]] },
	{ "57B-chalumeau", [[
local PAS = 5 / 3]], [[
local DEBORD = 0.012 -- chaque bande dépasse sa jonction de cette part de la longueur
local PAS = 5 / 3]] },
	{ "57B-chalumeau", "type Noeud = { attache: Attachment, u: number, depart: number }", "type Noeud = { attache: Attachment, u: number, depart: number, tete: boolean }" },
	{ "57B-chalumeau", "if n.u > 0.3 and n.u < 0.9 then", "if n.tete and n.u > 0.3 and n.u < 0.9 then" },
	{ "57B-chalumeau", [[
	local segments = if leger then 4 else 6
	local couches = if leger then 1 else 2
	for langue = 0, 2 do
		local depart = langue * math.pi * 2 / 3
		local avant: Noeud? = nil
		local vitesseAvant = 0
		for i = 0, segments do
			local u = i / segments
			local n: Noeud = { attache = ch.attache("Langue_" .. (langue + 1) .. "_" .. i, Vector3.zero), u = u, depart = depart }
			local vitesse = orienter(n)
			table.insert(noeuds, n)
			if avant then
				local u0 = avant.u
				for couche = 1, couches do
					local coeur = couche == 2
					local teintes: Couleurs, voile: Cles = {}, {}
					for q = 0, 4 do
						local w = u0 + (u - u0) * q / 4
						local chaud = if coeur then ORANGE_CLAIR else ORANGE
						table.insert(teintes, { q / 4, BLEU_LANGUE:Lerp(chaud, math.clamp((w - 0.12) / 0.18, 0, 1)) })
						table.insert(voile, { q / 4, 1 - courbe(FORCE, w) * (if coeur then 0.5 else 0.65) })
					end
					local large = (if coeur then 2.4 else 5.2) * plein
					local b = ch.faisceau(avant.attache, n.attache, if coeur then "Langue_Coeur" else "Langue", "flamme_langue", {
						Color = couleurs(teintes),
						Transparency = suite(voile),
						LightEmission = if coeur then 1 else 0.8,
						Brightness = if coeur then 1.8 else 1.5,
						Segments = if leger then 8 else 10,
						TextureLength = 1,
						TextureSpeed = 4,
						CurveSize0 = vitesseAvant * (u - u0) / 3,
						CurveSize1 = vitesse * (u - u0) / 3,
						ZOffset = if coeur then 0.02 * s else 0,
					})
					table.insert(bandes, {
						faisceau = b,
						l0 = courbe(EPAISSEUR, u0) * large * s,
						l1 = courbe(EPAISSEUR, u) * large * s,
						n0 = u0,
						n1 = u,
					})
				end
			end
			avant = n
			vitesseAvant = vitesse
		end
	end

]], [[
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

]] },
	-- Feu moins fort, choisi en jeu contre l'image validée
	{ "57B-chalumeau", "BLEU_DARD), Transparency = voileHalo, LightEmission = 1, Brightness = 2.5", "BLEU_DARD), Transparency = voileHalo, LightEmission = 1, Brightness = 0.75" },
	{ "57B-chalumeau", "ColorSequence.new(BLANC_BLEU), Transparency = voileCoeur, LightEmission = 1, Brightness = 5", "ColorSequence.new(Color3.fromRGB(135, 165, 255)), Transparency = voileCoeur, LightEmission = 1, Brightness = 0.65" },
	{ "57B-chalumeau", "LightEmission = 1, Brightness = 1.5, TextureLength = 2", "LightEmission = 1, Brightness = 0.8, TextureLength = 2" },
	{ "57B-chalumeau", "BLANC_BLEU), LightEmission = 1, Brightness = 2, Rate = 24", "BLANC_BLEU), LightEmission = 1, Brightness = 0.08, Rate = 24" },
	{ "57B-chalumeau", "BLEU_LANGUE), LightEmission = 1, Brightness = 1.5, Rate = 12", "BLEU_LANGUE), LightEmission = 1, Brightness = 0.4, Rate = 12" },
	{ "57B-chalumeau", "BRAISE), LightEmission = 1, Brightness = 1, Rate = 8", "BRAISE), LightEmission = 1, Brightness = 0.6, Rate = 8" },
	{ "57B-chalumeau", "couleurs({ { 0, ORANGE_CLAIR }, { 0.5, ORANGE }, { 1, BRAISE } }), LightEmission = 0.8, Brightness = 1.5, Rate = 7", "ColorSequence.new(Color3.fromRGB(255, 115, 45)), LightEmission = 0.6, Brightness = 0.6, Rate = 7" },
	{ "57B-chalumeau", "{ { 0, 0.6 }, { 0.5, 0.65 }, { 1, 1 } }", "{ { 0, 1 }, { 0.3, 0.84 }, { 1, 1 } }" },
	-- L'améliorée rosissait en vue joueur : ce sont ces deux lampes, pas celle du tube
	{ "58A-gyroscope", [[
	forceVoyant: number?,]], [[
	forceLampesTrou: number?, -- deux lampes du trou noir, si l'arme n'a pas la sienne (1,6 par défaut)
	forceVoyant: number?,]] },
	{ "58A-gyroscope", "ch.point(2.80, -0.32, 0.28), 1.6, 3)", "ch.point(2.80, -0.32, 0.28), options.forceLampesTrou or 1.6, 3)" },
	{ "58A-gyroscope", "ch.point(2.75, 0.30, -0.10), 1.6, 3)", "ch.point(2.75, 0.30, -0.10), options.forceLampesTrou or 1.6, 3)" },
	-- L'image de la goutte est une bille : on l'étire dans le sens du vol
	{ "55C-bonbonne", "{ { 0, 0.07, 0.03 }, { 1, 0.02 } }, s), Transparency = NumberSequence.new(0),", "{ { 0, 0.07, 0.03 }, { 1, 0.02 } }, s), Transparency = NumberSequence.new(0), Orientation = Enum.ParticleOrientation.VelocityParallel, Squash = NumberSequence.new(-0.9)," },
	{ "55C-bonbonne", "{ { 0, 0.18, 0.07 }, { 1, 0.05 } }), Transparency = NumberSequence.new(0),", "{ { 0, 0.18, 0.07 }, { 1, 0.05 } }), Transparency = NumberSequence.new(0), Orientation = Enum.ParticleOrientation.VelocityParallel, Squash = NumberSequence.new(-0.9)," },
}
