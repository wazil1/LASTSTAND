--!nonstrict
-- MOTEUR D'ANIMATION DES ARMES SPECIALES (code commun, chef Studio). Cote client seulement, rien a envoyer sur Roblox.
-- Il place, a chaque image : l'arme devant la camera, les deux mains articulees, les avant-bras et les pieces mobiles.
-- Chaque arme decrit SES gestes dans son module (voir laststand-copie/animations/CONSIGNES.md pour le format complet).
-- Les pieces mobiles sont deplacees par le C0 de leur Motor6D ; les modules d'effets, eux, ecrivent Transform.
-- Les deux s'ajoutent sans se gener (doc Motor6D : C0 est applique tout de suite, Transform apres PreSimulation).
local RS = game:GetService("RunService")
local Replicated = game:GetService("ReplicatedStorage")
local HttpService = game:GetService("HttpService")
local Gants = require(script.Parent:WaitForChild("Gants"))
local V = Vector3.new
local ZERO = Vector3.zero
local rad = math.rad

local Moteur = {}
Moteur.ECHELLE = 0.3
Moteur.MAIN = CFrame.new(0.82, -0.94, -1.39) * CFrame.Angles(rad(3), rad(5), 0) -- ou se pose MainDroite devant la camera
Moteur.ETAPES = { "mains", "sortie", "recharge", "tir", "visee", "repos", "inspection", "vide" }
Moteur.TITRES = {
	mains = "MAINS ET PORT", sortie = "SORTIE ET RANGEMENT", recharge = "RECHARGE", tir = "TIR", visee = "VISEE",
	repos = "REPOS, MARCHE, COURSE", inspection = "INSPECTION", vide = "CHARGEUR VIDE",
}

-- Tant que l'utilisateur n'a rien choisi pour ces etapes : le minimum pour que l'arme reste jouable.
Moteur.TIR_PROVISOIRE = { nom = "provisoire", tir = { duree = 0.3, arme = { { 0 }, { 0.04, p = V(0, 0.03, 0.12), r = V(4, 0, 0), e = "sortie" }, { 0.3 } } } }
Moteur.VISEE_PROVISOIRE = { nom = "provisoire", p = V(-0.3, 0.06, 0.1) }

local function euler(r) -- degres (X lever, Y tourner, Z rouler) vers CFrame
	return CFrame.fromEulerAnglesYXZ(rad(r.X), rad(r.Y), rad(r.Z))
end
-- Direction ou deplacement Blender (celui des FINI.md) vers le repere de l'arme en main, en studs a l'ecran.
function Moteur.blender(x, y, z, echelle)
	return V(-y, z, -x) * (echelle or Moteur.ECHELLE)
end

local COURBES = {
	lineaire = function(u) return u end,
	doux = function(u) return u * u * (3 - 2 * u) end,
	entree = function(u) return u * u end, -- part doucement, arrive vite (un choc)
	sortie = function(u) return 1 - (1 - u) * (1 - u) end, -- part vite, se pose doucement
	rebond = function(u) local s = 1.7 local v = u - 1 return 1 + (s + 1) * v * v * v + s * v * v end, -- depasse puis revient
	elastique = function(u) return if u >= 1 then 1 else 1 - math.exp(-6 * u) * math.cos(u * 14) end, -- ressort
	sec = function(u) return if u >= 1 then 1 else 0 end, -- saute a la fin
}

-- MODULES DES ARMES ------------------------------------------------------------------------------------------------
function Moteur.moduleDe(code)
	return (code:gsub("%-amelioree$", ""))
end
function Moteur.donnees(code)
	local s = script.Parent:FindFirstChild(Moteur.moduleDe(code))
	if not s then
		return nil, "pas de module"
	end
	local ok, d = pcall(require, s)
	if not ok then
		warn("Animations " .. code .. " : " .. tostring(d))
		return nil, tostring(d)
	end
	return d
end
local function estAmelioree(code)
	return code:find("%-amelioree$") ~= nil
end
-- Variantes d'une etape : { A = {...}, B = {...} } ; la version amelioree peut avoir les siennes dans d.amelioree[etape].
function Moteur.variantes(d, code, etape)
	local a = estAmelioree(code) and d.amelioree and d.amelioree[etape]
	return a or d[etape] or {}
end
function Moteur.lettres(d, code, etape)
	local l = {}
	for nom in Moteur.variantes(d, code, etape) do
		table.insert(l, nom)
	end
	table.sort(l)
	return l
end
-- essai = { etape = , variante = } : ce que l'utilisateur est en train de regarder.
function Moteur.variante(d, code, etape, essai)
	local toutes = Moteur.variantes(d, code, etape)
	if essai and essai.etape == etape and essai.variante and toutes[essai.variante] then
		return toutes[essai.variante], essai.variante
	end
	local choix = (estAmelioree(code) and d.amelioree and d.amelioree.choix and d.amelioree.choix[etape]) or (d.choix and d.choix[etape])
	if choix and toutes[choix] then
		return toutes[choix], choix
	end
	if etape == "mains" then -- il faut toujours une tenue
		local l = Moteur.lettres(d, code, etape)
		return toutes[l[1]], l[1]
	end
	return nil, nil
end

-- POSES DE MAINS DU JEU ------------------------------------------------------------------------------------------
local poses, centres = {}, nil
local function lirePose(n)
	local FPS = Gants.FPS()
	if not centres then
		centres = {}
		for tag, g in HttpService:JSONDecode(require(FPS:WaitForChild("common"))).groups do
			local lo, hi = V(50, 50, 50), V(-50, -50, -50)
			for _, r in g[1] do
				local p = V(r[1], r[2], r[3])
				lo, hi = lo:Min(p), hi:Max(p)
			end
			centres[tag] = (lo + hi) / 2
		end
	end
	if not poses[n] then
		local data = HttpService:JSONDecode(require(FPS:WaitForChild(string.format("ls%02d", n))))
		local cle
		for _, clip in data.clips do
			if clip.id == "idle" then
				cle = clip.keys[1]
			end
		end
		local function mat(j) -- ordre des cles de Rig : W L R F B D X I A C
			return CFrame.new(table.unpack(data.mats[cle[j + 1]]))
		end
		poses[n] = { G = mat(2), D = mat(3), A = mat(9), C = mat(10) }
	end
	return poses[n], centres
end

-- PISTES ---------------------------------------------------------------------------------------------------------
-- Cle : { t, p = Vector3, r = Vector3 (degres), e = courbe, ... }. Une piste est une liste de cles triees.
local function encadrer(cles, t)
	local n = #cles
	if t <= cles[1][1] then
		return cles[1], cles[1], 0
	end
	for i = 2, n do
		if t < cles[i][1] then
			local a, b = cles[i - 1], cles[i]
			local u = (t - a[1]) / math.max(1e-6, b[1] - a[1])
			return a, b, (COURBES[b.e or "doux"] or COURBES.doux)(u)
		end
	end
	return cles[n], cles[n], 0
end
local function mixer(a, b, u)
	return a + (b - a) * u
end
local cinq = table.create(5, 0)
local function doigtsDe(cle, base)
	if cle.doigts then
		return cle.doigts
	elseif cle.ferme then
		return { cle.ferme, cle.ferme, cle.ferme, cle.ferme, cle.ferme }
	end
	return base
end

-- CREATION -------------------------------------------------------------------------------------------------------
-- opts = { essai = {etape, variante}, idTenue = 59..62, mains = false pour cacher }
function Moteur.creer(code, opts)
	opts = opts or {}
	local d, erreur = Moteur.donnees(code)
	if not d then
		return nil, erreur
	end
	local essai = opts.essai
	local M = Moteur.variante(d, code, "mains", essai)
	assert(M, code .. " : aucune variante de mains")
	local tenue = M.tenue or {}

	local dossier = Replicated:FindFirstChild("ArmesSpeciales") or Replicated:FindFirstChild("ArmesEssai") or Replicated:WaitForChild("ArmesSpeciales")
	local source = dossier:FindFirstChild(code) -- ArmesEssai : la 2e fenetre Studio (banc seulement)
	assert(source, "arme absente : " .. code)
	local arme = source:Clone()
	local echelle = Moteur.ECHELLE * (tenue.echelle or 1)
	arme:ScaleTo(echelle)
	for _, x in arme:GetDescendants() do
		if x:IsA("PointLight") then
			x.Range *= echelle -- ScaleTo ne reduit pas les lampes
		elseif x:IsA("BasePart") then
			x.CanCollide, x.CanQuery, x.CanTouch, x.CastShadow = false, false, false, false
		end
	end
	local pivot = arme:GetPivot()
	local attaches, pieces, racine = {}, {}, nil
	for _, x in arme:GetDescendants() do
		if x:IsA("Attachment") and not attaches[x.Name] then
			attaches[x.Name] = pivot:PointToObjectSpace(x.WorldPosition)
		elseif x:IsA("BasePart") then
			if x.Name == "Racine" then
				racine = x
			end
			pieces[x.Name] = pieces[x.Name] or { part = x, repos = pivot:ToObjectSpace(x.CFrame) }
		end
	end
	for _, x in arme:GetDescendants() do
		if x:IsA("Motor6D") and x.Part1 and pieces[x.Part1.Name] and pieces[x.Part1.Name].part == x.Part1 then
			local e = pieces[x.Part1.Name]
			e.m6, e.c0 = x, x.C0
			e.support = pivot:ToObjectSpace(x.Part0.CFrame)
		end
	end
	for _, e in pieces do -- pivot de la piece, dans le repere de l'arme (studs a l'ecran)
		e.pivot = if e.m6 then (e.support * e.c0).Position else e.repos.Position
	end
	-- Clones : une piece en double (fusible neuf dans la main, chargeur neuf...). Caches tant qu'une cle ne dit pas v = 1.
	local clones = {}
	local function cloner(nom, modele)
		local o = pieces[modele]
		assert(o, code .. " : piece a cloner absente : " .. tostring(modele))
		local p = o.part:Clone()
		for _, x in p:GetChildren() do
			if x:IsA("JointInstance") or x:IsA("WeldConstraint") then
				x:Destroy()
			end
		end
		p.Name = nom
		p.Anchored = true
		p.LocalTransparencyModifier = 1
		local e = { part = p, repos = o.repos, pivot = o.pivot, clone = true, vu = 0 }
		pieces[nom] = e
		clones[nom] = e
	end
	for nom, modele in d.clones or {} do
		cloner(nom, modele)
	end
	local groupes = d.groupes or {}

	-- Prise en main : l'attache MainDroite tombe au point MAIN, deplace par la tenue de la variante.
	local md = attaches.MainDroite or ZERO
	local decal = CFrame.new(tenue.p or ZERO) * Moteur.MAIN * euler(tenue.r or ZERO)
	local prise = decal * CFrame.new(-md)
	local grip = decal.Position -- l'arme pivote autour de la main droite

	-- MAINS au repos, dans le repere de l'arme
	local g = opts.gants
	local k = M.k or 1
	local reposMain, manche = {}, {}
	do
		local pd, c = lirePose(M.droite or 3)
		local gant = pd.D * c.R
		local F = CFrame.new(md - V(0, gant.Y, gant.Z) * k) * (M.d or CFrame.identity)
		local function poser(cote, pose, avant, decalage, r)
			local w = F * (pose.Rotation + pose.Position * k + decalage)
			if r then -- retouche en degres, autour du creux de la main
				local q = w * (Gants.PLAN[cote].paume * k)
				w = CFrame.new(q) * euler(r) * CFrame.new(-q) * w
			end
			reposMain[cote] = w
			manche[cote] = w * (avant.Rotation + avant.Position * k)
		end
		if M.droite then
			poser("D", pd.D, pd.C, M.dp or ZERO, M.dr)
		end
		if M.gauche then
			local pg = lirePose(M.gauche)
			local gantG = pg.G * c.L
			local decalage = M.g or ZERO
			local cible = M.snap and (attaches[M.snap] or (pieces[M.snap] and pieces[M.snap].pivot))
			if cible then -- la main vient chercher la poignee qu'on a creee sur l'arme
				local ici = F:PointToObjectSpace(cible)
				decalage += V(0, ici.Y + (M.bas or -0.09) - gantG.Y * k, ici.Z - gantG.Z * k)
			end
			poser("G", pg.G, pg.A, decalage, M.gr)
		end
	end
	local paume = {}
	for cote, w in reposMain do
		paume[cote] = w * (Gants.PLAN[cote].paume * k)
	end
	local doigtsRepos = {
		G = if type(M.doigtsG) == "number" then { M.doigtsG, M.doigtsG, M.doigtsG, M.doigtsG, M.doigtsG } else M.doigtsG or { 0, 0, 0, 0, 0 },
		D = if type(M.doigtsD) == "number" then { M.doigtsD, M.doigtsD, M.doigtsD, M.doigtsD, M.doigtsD } else M.doigtsD or { 0, 0, 0, 0, 0 },
	}
	-- Bras au repos, dans le repere de la camera : le coude reste a peu pres en place quand la main bouge.
	local bras = {}
	for cote, w in reposMain do
		local j = Gants.PLAN[cote].poignet * k
		local s = prise * manche[cote]
		local poignet = prise * (w * j)
		local coude = s * (j + V(-0.03, -0.05, -1.34) * k) + ((if cote == "G" then M.coudeG else M.coudeD) or ZERO)
		if (if cote == "G" then M.coudeG else M.coudeD) then -- avant-bras reoriente vers le coude demande
			local a, b = (s * (j + V(-0.03, -0.05, -1.34) * k) - poignet).Unit, (coude - poignet).Unit
			s = CFrame.new(poignet) * CFrame.fromRotationBetweenVectors(a, b) * CFrame.new(-poignet) * s
		end
		bras[cote] = { s = s, poignet = poignet, coude = coude, j = j }
	end

	local o = { code = code, donnees = d, arme = arme, gants = g, prise = prise, echelle = echelle, pieces = pieces, attaches = attaches }
	o.etat = { vise = 0, vitesse = 0, course = false, vide = false, ralenti = 1 }
	local Tir = Moteur.variante(d, code, "tir", essai) or Moteur.TIR_PROVISOIRE
	local Visee = Moteur.variante(d, code, "visee", essai) or Moteur.VISEE_PROVISOIRE
	local Repos = Moteur.variante(d, code, "repos", essai)
	local Vide = Moteur.variante(d, code, "vide", essai)
	local Sortie = Moteur.variante(d, code, "sortie", essai)
	local Recharge = Moteur.variante(d, code, "recharge", essai)
	local Inspection = Moteur.variante(d, code, "inspection", essai)
	o.variantes = { mains = M, tir = Tir, visee = Visee, repos = Repos, vide = Vide, sortie = Sortie, recharge = Recharge, inspection = Inspection }

	-- Evaluation d'une piste de l'arme : p et r s'ajoutent (repere de la camera, l'arme pivote autour de la main droite).
	local function pisteArme(cles, t)
		local a, b, u = encadrer(cles, t)
		return mixer(a.p or ZERO, b.p or ZERO, u), mixer(a.r or ZERO, b.r or ZERO, u)
	end
	-- Point vise par une cle de main : une attache, une piece (elle est suivie si elle bouge) ou la place au repos.
	local deltas = {} -- [nom de piece] = CFrame de deplacement, repere de l'arme
	local function point(nom)
		local e = pieces[nom]
		if e then
			local q = deltas[nom]
			return if q then q * e.pivot else e.pivot
		end
		if attaches[nom] then
			return attaches[nom]
		end
		if not o.averti then
			o.averti = true
			warn("Animations " .. code .. " : point inconnu : " .. tostring(nom))
		end
		return ZERO
	end
	local function posMain(cote, cle)
		return (if cle.vers then point(cle.vers) else paume[cote]) + (cle.p or ZERO)
	end
	local function pisteMain(cote, cles, t)
		local a, b, u = encadrer(cles, t)
		local da, db = doigtsDe(a, doigtsRepos[cote]), doigtsDe(b, doigtsRepos[cote])
		local q = table.create(5, 0)
		for i = 1, 5 do
			q[i] = mixer(da[i], db[i], math.clamp(u, 0, 1))
		end
		return mixer(posMain(cote, a), posMain(cote, b), u), mixer(a.r or ZERO, b.r or ZERO, u), q
	end

	-- CLIPS ----------------------------------------------------------------------------------------------------
	local clip, temps, vitesse, fini, options = nil, 0, 1, nil, nil
	local fondu, dureeFondu, avant = 1, 0.08, nil -- passage doux d'un geste a l'autre
	local dernier = { arme = { ZERO, ZERO }, G = nil, D = nil }
	local evt = 0
	local tirClip, tirT, tirRang = nil, 0, 0
	-- Ressort de recul : chaque tir donne une impulsion ; des tirs rapproches s'additionnent, l'arme revient toute seule.
	local R = Tir and Tir.ressort
	local rsP, rsV, rsRP, rsRV, rsElan = ZERO, ZERO, ZERO, ZERO, 1
	if R then
		local w = math.sqrt(R.raideur or 170)
		local z = math.clamp((R.amorti or 16) / (2 * w), 0.05, 0.99)
		local q = math.sqrt(1 - z * z)
		rsElan = w / math.exp(-z * math.atan2(q, z) / q) -- vitesse a donner pour que le sommet du mouvement vaille p et r
	end
	local horloge = 0
	local pas, videK, courseK, marcheK = 0, 0, 0, 0

	local function noter()
		avant = { arme = { dernier.arme[1], dernier.arme[2] }, G = dernier.G, D = dernier.D }
		fondu = 0
	end
	-- jouer(clip, { duree = secondes voulues, boucle = , fin = fonction, fondu = secondes })
	function o.jouer(nouveau, opt)
		noter()
		opt = opt or {}
		clip, temps, options, fini, evt = nouveau, 0, opt, opt.fin, 0
		dureeFondu = opt.fondu or (nouveau and nouveau.fondu) or 0.08
		vitesse = if nouveau and opt.duree then nouveau.duree / opt.duree else 1
		if nouveau == nil then
			vitesse = 1
		end
	end
	function o.enCours()
		return clip
	end
	function o.stop()
		if clip then
			o.jouer(nil)
		end
	end
	function o.sortir(premiere)
		local c = (premiere and Inspection and Inspection.premiere) or (Sortie and Sortie.sortir)
		if c then
			o.jouer(c, { fondu = 0 })
			return c.pret or c.duree
		end
		return 0
	end
	function o.ranger(fin)
		local c = Sortie and Sortie.ranger
		if c then
			o.jouer(c, { fin = fin })
			return true
		end
		return false
	end
	function o.recharger(duree, vide)
		local c = Recharge and ((vide and Recharge.rechargerVide) or Recharge.recharger)
		if c then
			o.jouer(c, { duree = duree })
			return true
		end
		return false
	end
	function o.inspecter()
		if Inspection and Inspection.inspecter then
			o.jouer(Inspection.inspecter)
		end
	end
	function o.tirer()
		local liste = Tir and (Tir.tirs or (Tir.tir and { Tir.tir }))
		if liste then
			tirRang = tirRang % #liste + 1
			tirClip, tirT = liste[tirRang], 0
		end
		if R then
			local h = R.hasard or ZERO
			local function alea(x)
				return (math.random() * 2 - 1) * x
			end
			rsV += (R.p or ZERO) * rsElan
			rsRV += ((R.r or ZERO) + V(alea(h.X), alea(h.Y), alea(h.Z))) * rsElan
		end
	end

	-- Fige un geste a l'instant t : pour les planches. nomClip : "sortir", "ranger", "recharger", "tir", "inspecter", "premiere"...
	function o.clipNomme(nom)
		for _, v in { Sortie or {}, Recharge or {}, Tir or {}, Inspection or {}, Repos or {}, Vide or {} } do
			if v[nom] then
				return v[nom]
			end
		end
		if nom == "tir" and Tir and Tir.tirs then
			return Tir.tirs[1]
		end
		return nil
	end
	local fige = nil
	function o.figer(nom, t)
		fige = if nom then { nom = nom, t = t } else nil
	end

	local ordre = {} -- pieces deplacees a l'image precedente, a remettre en place
	local function poserPiece(nom, cf, vu)
		local e = pieces[nom]
		if not e then
			return
		end
		if e.m6 then
			-- deplacement dans le repere de l'arme, ramene dans celui de la piece qui porte (Racine)
			e.m6.C0 = e.support:Inverse() * cf * e.support * e.c0
		elseif not e.clone and not e.prevenu and cf ~= CFrame.identity then
			e.prevenu = true
			warn("Animations " .. code .. " : " .. nom .. " est soudee, seule une piece mobile ou un clone peut bouger")
		end
		if vu ~= nil and e.vu ~= vu then
			e.vu = vu
			e.part.LocalTransparencyModifier = 1 - vu
			for _, x in e.part:GetDescendants() do
				if x:IsA("Decal") then
					x.LocalTransparencyModifier = 1 - vu
				end
			end
		end
	end

	-- UNE IMAGE. cam : CFrame de la camera. bras : retard = Vector2 (inertie de la souris).
	function o.maj(dt, cam, retard)
		local e = o.etat
		dt *= e.ralenti
		horloge += dt
		local c, t = clip, 0
		if c then
			temps += dt * vitesse
			if temps >= c.duree then
				if c.boucle or (options and options.boucle) then
					temps %= c.duree
					evt = 0
				else
					temps = c.duree
				end
			end
			t = temps
			if c.evenements then
				while evt < #c.evenements and c.evenements[evt + 1][1] <= t do
					evt += 1
					local f = c.evenements[evt][2]
					if type(f) == "function" then
						task.spawn(f, o)
					elseif opts.evenement then
						task.spawn(opts.evenement, f, o)
					end
				end
			end
		end
		fondu = if dureeFondu <= 0 then 1 else math.min(1, fondu + dt / dureeFondu)
		local figeC = nil
		if fige then
			c, t, fondu = nil, fige.t, 1
			local x = o.clipNomme(fige.nom)
			if x and fige.nom == "tir" then
				figeC = x
			else
				c = x
			end
		end
		local f = COURBES.doux(fondu)

		-- 1. pieces (d'abord, les mains peuvent les suivre)
		table.clear(deltas)
		local vus, dans = {}, {}
		local function unePiece(nom, piste, tt, ajout)
			local a, b, u = encadrer(piste, tt)
			local pv = if piste.pivot then piste.pivot else pieces[nom] and pieces[nom].pivot or ZERO
			if a.dans or b.dans then
				dans[nom] = { a, b, u, pv }
			else
				local rot = euler(mixer(a.r or ZERO, b.r or ZERO, u))
				if piste.axe then
					rot = CFrame.fromAxisAngle(piste.axe.Unit, rad(mixer(a.a or 0, b.a or 0, u))) * rot
				end
				local m = CFrame.new(pv + mixer(a.p or ZERO, b.p or ZERO, u)) * rot * CFrame.new(-pv)
				for _, n in groupes[nom] or { nom } do
					deltas[n] = if ajout and deltas[n] then deltas[n] * m else m
				end
				deltas[nom] = deltas[nom] or m
			end
			local v = if u >= 1 then b.v else a.v
			if v ~= nil then
				for _, n in groupes[nom] or { nom } do
					vus[n] = v
				end
			end
		end
		if c and c.pieces then
			for nom, piste in c.pieces do
				unePiece(nom, piste, t, false)
			end
		end
		local ct, tt = nil, 0
		if figeC then
			ct, tt = figeC, t
		elseif tirClip then
			tirT += dt
			if tirT >= tirClip.duree then
				tirClip = nil
			else
				ct, tt = tirClip, tirT
			end
		end
		if ct and ct.pieces then
			for nom, piste in ct.pieces do
				unePiece(nom, piste, tt, true)
			end
		end

		-- 2. l'arme : sommes des couches
		local p, r = ZERO, ZERO
		if c and c.arme then
			p, r = pisteArme(c.arme, t)
		end
		if fondu < 1 and avant then
			p, r = mixer(avant.arme[1], p, f), mixer(avant.arme[2], r, f)
		end
		dernier.arme[1], dernier.arme[2] = p, r
		if ct and ct.arme then
			local a, b = pisteArme(ct.arme, tt)
			local kv = 1 - (1 - (Tir and Tir.enVisee or 0.6)) * e.vise
			p += a * kv
			r += b * kv
		end
		if R then
			local k, c = R.raideur or 170, R.amorti or 16
			local reste = math.min(dt, 0.1)
			while reste > 0 do -- petits pas : meme mouvement a 30 ou a 240 images par seconde
				local h = math.min(reste, 1 / 240)
				rsV += (-k * rsP - c * rsV) * h
				rsP += rsV * h
				rsRV += (-k * rsRP - c * rsRV) * h
				rsRP += rsRV * h
				reste -= h
			end
			local sp, sr = rsP, rsRP
			if fige and fige.nom == "ressort" then -- pour les planches : t = part du sommet (1 = recul maximal)
				sp, sr = (R.p or ZERO) * fige.t, (R.r or ZERO) * fige.t
			end
			local kv = 1 - (1 - (Tir.enVisee or 0.6)) * e.vise
			p += sp * kv
			r += sr * kv
		end
		if Visee then
			p += (Visee.p or ZERO) * e.vise
			r += (Visee.r or ZERO) * e.vise
		end
		videK += ((if e.vide then 1 else 0) - videK) * (1 - math.exp(-10 * dt))
		if Vide and Vide.pose then
			p += (Vide.pose.p or ZERO) * videK
			r += (Vide.pose.r or ZERO) * videK
		end
		local calme = 1 - 0.85 * e.vise
		courseK += ((if e.course and not clip then 1 else 0) - courseK) * (1 - math.exp(-9 * dt))
		marcheK += (math.min(e.vitesse / 16, 1.3) - marcheK) * (1 - math.exp(-10 * dt))
		local marche = Repos and Repos.marche or { amp = 0.03, freq = 0.55 }
		pas += dt * e.vitesse * marche.freq
		local am = marche.amp * math.min(marcheK, 1) * (1 - 0.7 * e.vise)
		p += V(math.sin(pas) * am, -math.abs(math.cos(pas)) * am, 0)
		if marche.roule then
			r += V(0, 0, math.sin(pas) * marche.roule * marcheK * calme)
		end
		if Repos then
			if Repos.course then
				local q = Repos.course
				local s = pas * (q.freq or 1)
				p += ((q.p or ZERO) + V(math.sin(s), -math.abs(math.cos(s)), 0) * (q.amp or 0.03)) * courseK
				r += ((q.r or ZERO) + V(0, math.sin(s), math.sin(s)) * (q.balance or 2)) * courseK
			end
			if Repos.souffle then -- respiration : { p = amplitude, r = amplitude, periode = }
				local s = math.sin(horloge * 2 * math.pi / (Repos.souffle.periode or 3.5))
				p += (Repos.souffle.p or ZERO) * s * calme
				r += (Repos.souffle.r or ZERO) * s * calme
			end
		end
		local x = retard or Vector2.zero
		local W = CFrame.Angles(-x.X, -x.Y, 0) * CFrame.new(grip + p) * euler(r) * CFrame.new(-grip) * prise
		arme:PivotTo(cam * W)

		-- 3. les mains
		local delta = {}
		for cote, w0 in reposMain do
			local pos, rot, doigts = paume[cote], ZERO, doigtsRepos[cote]
			local piste = c and (if cote == "G" then c.mainG else c.mainD)
			if piste then
				pos, rot, doigts = pisteMain(cote, piste, t)
			end
			if fondu < 1 and avant and avant[cote] then
				local a = avant[cote]
				local q = table.create(5, 0)
				for i = 1, 5 do
					q[i] = mixer(a[3][i], doigts[i], f)
				end
				pos, rot, doigts = mixer(a[1], pos, f), mixer(a[2], rot, f), q
			end
			dernier[cote] = { pos, rot, doigts }
			local pt = ct and (if cote == "G" then ct.mainG else ct.mainD)
			if pt then
				local a, b, q = pisteMain(cote, pt, tt)
				pos += a - paume[cote]
				rot += b
				doigts = table.clone(doigts)
				for i = 1, 5 do
					doigts[i] += q[i] - doigtsRepos[cote][i]
				end
			end
			local m = CFrame.new(pos) * euler(rot) * CFrame.new(-paume[cote]) -- deplacement dans le repere de l'arme
			delta[cote] = m
			if g then
				local w = m * w0
				g.placer(cote, cam * W * w, k, doigts)
				local B = bras[cote]
				local poignet = W * (w * B.j)
				local coude = B.coude + (poignet - B.poignet) * 0.35
				local a, b = B.coude - B.poignet, coude - poignet
				local q = if b.Magnitude > 0.01 then CFrame.fromRotationBetweenVectors(a.Unit, b.Unit) else CFrame.identity
				g.manche(cote, cam * CFrame.new(poignet) * q * CFrame.new(-B.poignet) * B.s, k, if cote == "G" then M.allongeG or 1.8 else M.allongeD or 1)
			end
		end

		-- 4. pieces tenues dans une main : cle { t, dans = "mainG", p =, r = }
		for nom, q in dans do
			local function cf(cle)
				local cote = if cle.dans == "mainG" then "G" elseif cle.dans == "mainD" then "D" else nil
				if cote and delta[cote] then
					return delta[cote] * CFrame.new(paume[cote] + (cle.p or ZERO)) * euler(cle.r or ZERO)
				end
				return CFrame.new(q[4] + (cle.p or ZERO)) * euler(cle.r or ZERO)
			end
			local m = cf(q[1]):Lerp(cf(q[2]), math.clamp(q[3], 0, 1)) * CFrame.new(-q[4])
			for _, n in groupes[nom] or { nom } do
				deltas[n] = m
			end
		end
		for n in ordre do
			if not deltas[n] then
				poserPiece(n, CFrame.identity, if vus[n] ~= nil then vus[n] elseif pieces[n] and pieces[n].clone then 0 else 1)
				ordre[n] = nil
			end
		end
		for n, m in deltas do
			local clone = pieces[n] and pieces[n].clone
			poserPiece(n, m, if vus[n] ~= nil then vus[n] elseif clone then 0 else 1)
			ordre[n] = true
		end
		for n, q in clones do
			if q.vu > 0 then
				q.part.CFrame = cam * W * (deltas[n] or CFrame.identity) * q.repos
			end
		end
		if g then
			g.appliquer()
		end
		if c and c == clip and not c.boucle and not (options and options.boucle) and temps >= c.duree then
			local suite = fini
			if not c.garde then -- garde = true : reste sur la derniere cle (rangement)
				o.jouer(nil, { fondu = 0.06 })
			else
				fini = nil
			end
			if suite then
				suite()
			end
		end
	end

	function o.montrer(parent)
		arme.Parent = parent
		for _, q in clones do
			q.part.Parent = arme
		end
		if g then
			g.montrer("G", reposMain.G ~= nil and opts.mains ~= false)
			g.montrer("D", reposMain.D ~= nil and opts.mains ~= false)
			g.modele.Parent = parent
		end
	end
	function o.detruire()
		if g then
			g.modele.Parent = nil -- les gants sont gardes pour l'arme suivante
		end
		arme:Destroy()
	end
	return o
end

return Moteur
