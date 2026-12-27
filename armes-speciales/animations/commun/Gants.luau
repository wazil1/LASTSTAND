--!nonstrict
-- GANTS (code commun, chef Studio) : les gants et manches du jeu de base, avec des doigts qui se plient.
-- Memes sommets, memes couleurs et meme tissu que ReplicatedStorage.FPS.Rig (groupes L, R, I, A, C de FPS.common) :
-- on coupe seulement chaque gant en phalanges, parce que le jeu les a modelisees separement. Rien n'est envoye sur Roblox.
--   local g = Gants.creer(idTenue)                 -- 59 a 62, la tenue de la classe jouee (Gants.tenue() la devine)
--   g.placer("G", cfMain, k, doigts)               -- main gauche ; doigts = { index, majeur, annulaire, auriculaire, pouce }
--   g.manche("G", cfManche, k, allonge)            -- avant-bras
-- doigts : 0 = pose du jeu (deja refermee sur une poignee), 1 = poing serre, -1 = main ouverte a plat.
local AS = game:GetService("AssetService")
local HttpService = game:GetService("HttpService")
local RS = game:GetService("ReplicatedStorage")
local V = Vector3.new
local Gants = {}

-- Couleurs de tenue, copiees de FPS.Rig (table manches).
local TENUES = {
	[59] = { "202426", "303636", "484d48", "676d5a", "515744", "71765e", "8b917c" },
	[60] = { "251e19", "46372d", "685440", "785037", "513626", "886343", "a37a58" },
	[61] = { "242c2a", "455650", "819587", "728b78", "42594c", "829b85", "9fb59d" },
	[62] = { "151e26", "273949", "526573", "46566a", "293440", "556c7e", "687f93" },
}
Gants.ECLAT = 1 -- 1 = couleurs exactes du jeu ; au-dessus : gants eclaircis (reglage commun, choix de l'utilisateur)

-- Centre des morceaux qui font chaque phalange, dans le repere du gant (mesure sur FPS.common).
-- Tout morceau absent de ces listes reste avec la paume.
local function doigtG(z) -- main gauche : doigts alignes sur Z, ils montent en se refermant
	return {
		morceaux = { { V(0.069, 0.193, z) }, { V(0.154, 0.253, z) }, { V(0.162, 0.334, z) } },
		pivots = { V(0.005, 0.176, z), V(0.143, 0.203, z), V(0.176, 0.298, z) },
		axe = Vector3.zAxis, ferme = { 28, 34, 26 }, ouvre = { -8, -42, -46 },
	}
end
local function doigtD(y, z) -- main droite : doigts empiles sur Y
	return {
		morceaux = { { V(0.107, y, z) }, { V(0.022, y, z - 0.03) }, { V(-0.067, y, z) } },
		pivots = { V(0.142, y, z + 0.04), V(0.083, y, z - 0.035), V(-0.042, y, z - 0.025) },
		axe = Vector3.yAxis, ferme = { 10, 14, 18 }, ouvre = { -30, -62, -66 },
	}
end
local DOIGTS = { "index", "majeur", "annulaire", "auriculaire", "pouce" }
Gants.DOIGTS = DOIGTS
local PLAN = {
	G = {
		source = "L", paume = V(0.055, 0.285, -1.17), poignet = V(-0.205, 0.185, -0.925), manche = "A",
		doigts = {
			index = doigtG(-1.304), majeur = doigtG(-1.213), annulaire = doigtG(-1.122), auriculaire = doigtG(-1.031),
			pouce = {
				morceaux = {
					{ V(-0.205, 0.323, -1.077), V(-0.232, 0.347, -1.132), V(-0.274, 0.355, -1.122), V(-0.265, 0.379, -1.151) },
					{ V(-0.184, 0.419, -1.184), V(-0.256, 0.403, -1.18), V(-0.247, 0.427, -1.209) },
					{ V(-0.191, 0.43, -1.258), V(-0.151, 0.446, -1.283) },
				},
				pivots = { V(-0.206, 0.265, -1.04), V(-0.205, 0.38, -1.13), V(-0.172, 0.44, -1.24) },
				axe = V(0, -0.72, -0.69).Unit, ferme = { 14, 26, 30 }, ouvre = { -24, -14, -10 },
			},
		},
	},
	D = {
		source = "R", paume = V(0.03, -0.055, -0.06), poignet = V(0.129, -0.065, 0.187), manche = "C",
		doigts = {
			index = { -- maillage a part dans le jeu (groupe I) : le doigt de la detente
				source = "I",
				morceaux = { { V(0.162, 0.106, -0.157), V(0.181, 0.094, -0.137) }, { V(0.112, 0.122, -0.262) }, { V(0.052, 0.123, -0.309) } },
				pivots = { V(0.175, 0.094, -0.1), V(0.15, 0.115, -0.232), V(0.082, 0.123, -0.3) },
				axe = Vector3.yAxis, ferme = { 12, 34, 40 }, ouvre = { -12, -22, -34 },
			},
			majeur = doigtD(0.01, -0.212), annulaire = doigtD(-0.07, -0.132), auriculaire = doigtD(-0.148, -0.054),
			pouce = {
				morceaux = { { V(0.004, 0.058, 0.13) }, { V(-0.095, 0.115, 0.043) }, { V(-0.105, 0.114, -0.093) } },
				pivots = { V(0.05, 0.03, 0.14), V(-0.07, 0.1, 0.12), V(-0.105, 0.115, -0.03) },
				axe = V(0, -1, 0), ferme = { 6, 16, 24 }, ouvre = { -22, -16, -8 },
			},
		},
	},
}
Gants.PLAN = PLAN

-- Les mains du jeu sont dans ReplicatedStorage.FPS ; le banc de la 2e fenetre Studio les apporte dans ServerStorage.BANC_FPS.
function Gants.FPS()
	return RS:FindFirstChild("FPS") or game:GetService("ServerStorage"):FindFirstChild("BANC_FPS") or RS:WaitForChild("FPS")
end
function Gants.atelier() -- matieres du jeu (Gunsmith) ; le banc de la 2e fenetre les apporte dans ServerStorage.BANC_GUNSMITH
	return RS:FindFirstChild("Gunsmith") or game:GetService("ServerStorage"):FindFirstChild("BANC_GUNSMITH") or RS:WaitForChild("Gunsmith")
end

local commun = nil
local function geometrie()
	commun = commun or HttpService:JSONDecode(require(Gants.FPS():WaitForChild("common")))
	return commun
end

-- Devine la tenue du joueur d'apres la couleur du gant que le jeu a deja fabrique.
function Gants.tenue(rig)
	local gant = rig and rig:FindFirstChild("L")
	local ok, id = pcall(function()
		local m = gant.MeshContent.Object
		local somme, n = V(0, 0, 0), 0
		for _, c in m:GetColors() do
			local q = m:GetColor(c)
			somme += V(q.R, q.G, q.B)
			n += 1
		end
		local moy = somme / n
		local mieux, ecart = 59, math.huge
		for t, teintes in TENUES do
			local s = V(0, 0, 0)
			for i = 1, 4 do
				local q = Color3.fromHex(teintes[i])
				s += V(q.R, q.G, q.B) / 4
			end
			local e = (s - moy).Magnitude
			if e < ecart then
				mieux, ecart = t, e
			end
		end
		return mieux
	end)
	return if ok then id else 59
end

-- Coupe un groupe du jeu en morceaux separes (sommets confondus soudes).
local function morceaux(g)
	local pere, cle = {}, {}
	for i, v in g[1] do
		pere[i] = i
	end
	local function racine(a)
		while pere[a] ~= a do
			pere[a] = pere[pere[a]]
			a = pere[a]
		end
		return a
	end
	for i, v in g[1] do
		local k = string.format("%.4f %.4f %.4f", v[1], v[2], v[3])
		if cle[k] then
			pere[racine(i)] = racine(cle[k])
		else
			cle[k] = i
		end
	end
	for _, f in g[2] do
		pere[racine(f[1] + 1)] = racine(f[2] + 1)
		pere[racine(f[2] + 1)] = racine(f[3] + 1)
	end
	local parts = {}
	for i, v in g[1] do
		local r = racine(i)
		local p = V(v[1], v[2], v[3])
		local e = parts[r]
		if not e then
			e = { bas = p, haut = p, faces = {} }
			parts[r] = e
		end
		e.bas, e.haut = e.bas:Min(p), e.haut:Max(p)
	end
	for _, f in g[2] do
		table.insert(parts[racine(f[1] + 1)].faces, f)
	end
	local liste = {}
	for _, e in parts do
		if #e.faces > 0 then
			e.centre = (e.bas + e.haut) / 2
			table.insert(liste, e)
		end
	end
	return liste
end

local function maillage(sommets, faces, palette, lisse)
	local Acier = require(Gants.atelier():WaitForChild("Acier"))
	local bas, haut = V(50, 50, 50), V(-50, -50, -50)
	local sert = {}
	for _, f in faces do
		for j = 1, 3 do
			local i = f[j] + 1
			if not sert[i] then
				local v = sommets[i]
				local p = V(v[1], v[2], v[3])
				sert[i] = p
				bas, haut = bas:Min(p), haut:Max(p)
			end
		end
	end
	local centre = (bas + haut) / 2
	-- La reserve de memoire des maillages modifiables est parfois pleine un instant (le jeu fabrique ses propres armes au debut de la partie) :
	-- on reessaie au lieu de laisser le joueur sans mains.
	local mesh = nil
	for essai = 1, 12 do
		local ok, m = pcall(function()
			return AS:CreateEditableMesh()
		end)
		if ok and m then
			mesh = m
			break
		end
		task.wait(0.25)
	end
	if not mesh then
		error("reserve de memoire des maillages pleine (3 s d'essais)", 0)
	end
	local surface = Acier.surface(mesh, true, nil, centre)
	local ids, normale, sommes = {}, {}, {}
	for i, p in sert do
		ids[i] = mesh:AddVertex(p - centre)
	end
	if lisse then
		for _, f in faces do
			local a, b, c = sert[f[1] + 1], sert[f[2] + 1], sert[f[3] + 1]
			local n = (b - a):Cross(c - a)
			if n.Magnitude > 1e-9 then
				for j = 1, 3 do
					sommes[f[j] + 1] = (sommes[f[j] + 1] or Vector3.zero) + n.Unit
				end
			end
		end
		for i, n in sommes do
			normale[i] = mesh:AddNormal(if n.Magnitude > 0.0001 then n.Unit else Vector3.yAxis)
		end
	end
	for _, f in faces do
		local a, b, c = f[1] + 1, f[2] + 1, f[3] + 1
		local face = mesh:AddTriangle(ids[a], ids[b], ids[c])
		surface(face, palette[f[4] + 1], sert[a], sert[b], sert[c])
		if normale[a] and normale[b] and normale[c] then
			mesh:SetFaceNormals(face, { normale[a], normale[b], normale[c] })
		else
			local n = mesh:AddNormal()
			mesh:SetFaceNormals(face, { n, n, n })
		end
	end
	-- Contenu fige : ne prend pas sur la reserve de memoire des maillages modifiables du jeu.
	local garde = nil
	local contenu
	local ok, etat, c = pcall(function()
		return AS:CreateDataModelContentAsync(Content.fromObject(mesh))
	end)
	if ok and etat == Enum.CreateContentResult.Success then
		contenu = c
	else
		garde = AS:CreateEditableMeshAsync(Content.fromObject(mesh), { FixedSize = true })
		contenu = Content.fromObject(garde)
	end
	local part = AS:CreateMeshPartAsync(contenu, { CollisionFidelity = Enum.CollisionFidelity.Box })
	mesh:Destroy()
	part.DoubleSided = true
	part.Color = Color3.new(1, 1, 1)
	Acier.toile(part)
	part.Anchored, part.CanCollide, part.CanQuery, part.CanTouch, part.CastShadow = true, false, false, false, false
	return part, centre, garde
end

local function anglesDe(d, x)
	local a = {}
	for i = 1, 3 do
		a[i] = math.rad(if x >= 0 then d.ferme[i] * x else d.ouvre[i] * -x)
	end
	return a
end

function Gants.creer(id)
	local commun = geometrie()
	local palette = {}
	for i, c in commun.palette do
		palette[i] = Color3.fromHex(c)
	end
	for i, c in TENUES[id] or TENUES[59] do
		local q = Color3.fromHex(c)
		local e = Gants.ECLAT
		palette[i + 7] = Color3.new(math.min(1, q.R * e), math.min(1, q.G * e), math.min(1, q.B * e))
	end
	local modele = Instance.new("Model")
	modele.Name = "MainsSpeciales"
	local gardes = {}
	local mains = { G = {}, D = {} } -- { part, centre, doigt, rang, taille }
	local manches = {}
	local function piece(cote, nom, sommets, faces, doigt, rang, lisse)
		if #faces == 0 then
			return
		end
		local part, centre, garde = maillage(sommets, faces, palette, lisse)
		part.Name = nom
		part.Parent = modele
		if garde then
			table.insert(gardes, garde)
		end
		local e = { part = part, centre = centre, doigt = doigt, rang = rang, taille = part.Size }
		if doigt == "manche" then
			manches[cote] = e
		else
			table.insert(mains[cote], e)
		end
	end
	local function abandon() -- rien ne doit rester si la fabrication echoue en route
		modele:Destroy()
		for _, m in gardes do
			m:Destroy()
		end
	end
	local fait, pourquoi = pcall(function()
	for cote, plan in PLAN do
		local tas = {} -- faces rangees par "source/doigt/rang"
		for _, source in if cote == "D" then { "R", "I" } else { "L" } do
			local g = commun.groups[source]
			for _, m in morceaux(g) do
				local doigt, rang, mieux = nil, nil, 0.02
				for nom, d in plan.doigts do
					if (d.source or plan.source) == source then
						for r, centres in d.morceaux do
							for _, c in centres do
								local e = (c - m.centre).Magnitude
								if e < mieux then
									doigt, rang, mieux = nom, r, e
								end
							end
						end
					end
				end
				local cle = source .. "/" .. (doigt or "paume") .. "/" .. (rang or 0)
				local t = tas[cle] or { source = source, doigt = doigt, rang = rang, faces = {} }
				tas[cle] = t
				for _, f in m.faces do
					table.insert(t.faces, f)
				end
			end
		end
		for cle, t in tas do
			piece(cote, (cle:gsub("/", "_")), commun.groups[t.source][1], t.faces, t.doigt, t.rang, true)
		end
		piece(cote, "Manche_" .. cote, commun.groups[plan.manche][1], commun.groups[plan.manche][2], "manche", nil, false)
	end
	end)
	if not fait then
		abandon()
		error(pourquoi, 0)
	end

	local g = { modele = modele, mains = mains, manches = manches, id = id }
	local lot, cfs = {}, {}
	local function mettre(part, cf)
		table.insert(lot, part)
		table.insert(cfs, cf)
	end
	function g.placer(cote, cf, k, doigts)
		local plan = PLAN[cote]
		local T = {}
		for i, nom in DOIGTS do
			local d = plan.doigts[nom]
			local a = anglesDe(d, doigts and doigts[i] or 0)
			local t = CFrame.identity
			T[nom] = {}
			for r = 1, 3 do
				local p = d.pivots[r]
				t = t * CFrame.new(p) * CFrame.fromAxisAngle(d.axe, a[r]) * CFrame.new(-p)
				T[nom][r] = t
			end
		end
		for _, e in mains[cote] do
			local t = if e.doigt then T[e.doigt][e.rang] else CFrame.identity
			local c = t * CFrame.new(e.centre)
			if e.k ~= k then
				e.k = k
				e.part.Size = e.taille * k
			end
			mettre(e.part, cf * (c.Rotation + c.Position * k))
		end
	end
	function g.manche(cote, cf, k, allonge)
		local e = manches[cote]
		if not e then
			return
		end
		local f = allonge or 1
		local jz = PLAN[cote].poignet.Z
		local c = V(e.centre.X, e.centre.Y, jz + (e.centre.Z - jz) * f)
		if e.k ~= k or e.f ~= f then
			e.k, e.f = k, f
			e.part.Size = V(e.taille.X, e.taille.Y, e.taille.Z * f) * k
		end
		mettre(e.part, cf * CFrame.new(c * k))
	end
	function g.montrer(cote, oui)
		local t = if oui then 0 else 1
		for _, e in mains[cote] do
			e.part.LocalTransparencyModifier = t
		end
		if manches[cote] then
			manches[cote].part.LocalTransparencyModifier = t
		end
	end
	function g.appliquer()
		if #lot > 0 then
			workspace:BulkMoveTo(lot, cfs, Enum.BulkMoveMode.FireCFrameChanged)
			table.clear(lot)
			table.clear(cfs)
		end
	end
	function g.detruire()
		modele:Destroy()
		for _, m in gardes do
			m:Destroy()
		end
	end
	return g
end

return Gants
