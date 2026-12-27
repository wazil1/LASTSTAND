--!nonstrict
-- ARMES SPECIALES (copie de travail) : touches, tirs, effets et etats. CODE COMMUN : seul le chef Studio y touche.
-- Tout ce qui bouge (tenue, mains, sortie, recharge, tir...) est dans ReplicatedStorage.AnimationsSpeciales : Moteur + un module par arme.
-- Touches : 5 sortir ou ranger ; 6 arme suivante ; clic tirer ; clic droit viser ; R recharger ; N inspecter ; 1 / 2 / molette armes normales.
-- Essais (copie seulement) : 0 variante suivante ; 7 rejouer le geste ; 8 ralenti ; 9 sans mort.
-- Attributs du joueur pour les essais : ArmeVoulueLS (code), AnimEtapeLS, AnimVarianteLS, AnimFigeLS ("sortir:0.35").
local RunService = game:GetService("RunService")
local RS = game:GetService("ReplicatedStorage")
local UIS = game:GetService("UserInputService")
local joueur = game:GetService("Players").LocalPlayer
local remote = RS:WaitForChild("ArmeSpeciale")
local dossier = RS:WaitForChild("ArmesSpeciales")
local Branchement = require(RS:WaitForChild("Effets"):WaitForChild("Branchement"))
local Anim = RS:WaitForChild("AnimationsSpeciales")
local Moteur = require(Anim:WaitForChild("Moteur"))
local Gants = require(Anim:WaitForChild("Gants"))

local ESSAIS = true -- touches 0, 7, 8 et ligne d'aide : a mettre a false avant toute version jouable
local NOMS = {
	["52A-patin"] = "PATIN", ["52C-catenaire"] = "CATENAIRE", ["54B-croc"] = "CROC", ["54C-azote"] = "AZOTE",
	["55C-bonbonne"] = "BONBONNE", ["57B-chalumeau"] = "CHALUMEAU", ["57B-chalumeau-amelioree"] = "CHALUMEAU +",
	["58A-gyroscope"] = "GYROSCOPE", ["58A-gyroscope-amelioree"] = "GYROSCOPE +",
}

local liste = {}
for _, m in dossier:GetChildren() do
	table.insert(liste, m.Name)
end
table.sort(liste)
task.spawn(function() -- les images des armes mettent du temps a arriver : les demander d'avance
	pcall(function()
		game:GetService("ContentProvider"):PreloadAsync(dossier:GetChildren())
	end)
end)

local rang, code, mot, effet = 1, nil, nil, nil -- mot : l'arme en main, animee par le Moteur
local dernier, tenu, flamme = 0, false, false
local rechargeA = -10
local pretA = 0 -- heure a partir de laquelle on peut tirer (fin de la sortie)
local sortant = false -- geste de rangement en cours
local viseK = 0
local gants = nil
local ralenti = 1
local vues = {} -- armes deja prises pendant cette partie : la premiere prise a son geste
local demo = nil -- { vise =, vitesse =, course =, vide =, fin = } pendant une demonstration

-- ESSAI EN COURS ---------------------------------------------------------------------------------------------------
local function essaiDe(nom)
	local d = Moteur.donnees(nom)
	if not d or not ESSAIS then
		return nil
	end
	local etape = joueur:GetAttribute("AnimEtapeLS") or d.etape
	if not etape then
		return nil
	end
	local l = Moteur.lettres(d, nom, etape)
	local v = joueur:GetAttribute("AnimVarianteLS")
	if not table.find(l, v) then
		v = (d.choix and d.choix[etape]) or l[1]
	end
	return { etape = etape, variante = v, lettres = l, donnees = d }
end

-- AFFICHAGE --------------------------------------------------------------------------------------------------------
local ecran = Instance.new("ScreenGui")
ecran.Name = "ArmeSpecialeHUD"
ecran.ResetOnSpawn = false
ecran.DisplayOrder = 50
ecran.IgnoreGuiInset = true
local texte = Instance.new("TextLabel")
texte.AnchorPoint = Vector2.new(1, 1)
texte.Position = UDim2.new(1, -36, 1, -4)
texte.Size = UDim2.fromOffset(900, 14)
texte.BackgroundTransparency = 1
texte.Font = Enum.Font.RobotoMono
texte.TextSize = 11
texte.TextColor3 = Color3.fromRGB(190, 255, 110)
texte.TextStrokeTransparency = 0.4
texte.TextXAlignment = Enum.TextXAlignment.Right
texte.Text = ""
texte.Parent = ecran
local titre = texte:Clone() -- quelle variante on regarde
titre.AnchorPoint = Vector2.new(0.5, 0)
titre.Position = UDim2.new(0.5, 0, 0, 44)
titre.TextSize = 16
titre.TextXAlignment = Enum.TextXAlignment.Center
titre.Size = UDim2.fromOffset(900, 20)
titre.Parent = ecran
-- Point de visee : le jeu cache son viseur au clic droit (il compte sur la mire de l'arme normale).
local point = Instance.new("Frame")
point.Name = "PointVisee"
point.AnchorPoint = Vector2.new(0.5, 0.5)
point.Position = UDim2.fromScale(0.5, 0.5)
point.Size = UDim2.fromOffset(4, 4)
point.BackgroundColor3 = Color3.new(1, 1, 1)
point.BorderSizePixel = 0
point.Visible = false
Instance.new("UICorner", point).CornerRadius = UDim.new(1, 0)
local bord = Instance.new("UIStroke", point)
bord.Color, bord.Transparency = Color3.new(0, 0, 0), 0.4
point.Parent = ecran
ecran.Parent = joueur:WaitForChild("PlayerGui")

local function possible()
	return joueur:GetAttribute("EnMission") ~= nil and joueur:GetAttribute("EtatVie") == "Debout" and joueur.Character ~= nil
end
local function libre() -- pas dans un menu ni dans le chat
	return UIS.MouseBehavior == Enum.MouseBehavior.LockCenter
end

-- PRENDRE ET RANGER ------------------------------------------------------------------------------------------------
local function ranger(dire) -- tout de suite, sans geste
	tenu, flamme, sortant, demo = false, false, false, nil
	if effet then
		effet.detruire() -- avant l'arme
		effet = nil
	end
	if mot then
		mot.detruire()
		mot = nil
	end
	if code and dire ~= false then
		remote:FireServer("ranger")
	end
	code = nil
	joueur:SetAttribute("SpecialeNomLS", nil)
	texte.Text, titre.Text = "", ""
	point.Visible = false
end

local function mesGants()
	local rig = joueur:WaitForChild("PlayerGui"):FindFirstChild("RigLS", true)
	local id = joueur:GetAttribute("PersonnageLS") -- 59 a 62 : la tenue de la classe jouee
	if type(id) ~= "number" or id < 59 or id > 62 then
		id = Gants.tenue(rig)
	end
	if gants and gants.id ~= id then
		gants.detruire()
		gants = nil
	end
	if not gants then
		local ok, g = pcall(Gants.creer, id)
		if ok then
			gants = g
		else
			warn("Gants des armes speciales : " .. tostring(g))
		end
	end
	return gants
end

local sansMains = 0
local prendre
function prendre(n, sansGeste)
	ranger(false)
	if not possible() then
		return
	end
	rang = n
	local nom = liste[n]
	local mains = mesGants()
	local m, erreur = Moteur.creer(nom, { essai = essaiDe(nom), gants = mains })
	if m and not mains then -- gants pas fabriques (memoire pleine un instant) : on reprend l'arme un peu plus tard, sans rejouer la sortie
		sansMains += 1
		if sansMains <= 4 then
			task.delay(2, function()
				if code == nom and not gants then
					prendre(n, true)
				end
			end)
		end
	elseif mains then
		sansMains = 0
	end
	if not m then
		warn("Arme speciale " .. nom .. " : " .. tostring(erreur))
		return
	end
	mot, code = m, nom
	joueur:SetAttribute("SpecialeNomLS", NOMS[nom] or nom)
	effet = nil
	mot.montrer(workspace)
	effet = Branchement.prendre(mot.arme, true) -- apres ScaleTo, les lampes et Parent ; tir "avec les idees", choix de l'utilisateur
	mot.effet = effet
	local premiere = not vues[nom]
	vues[nom] = true
	pretA = os.clock() + (if sansGeste then 0 else mot.sortir(premiere))
	mot.maj(0, workspace.CurrentCamera.CFrame) -- en place avant la premiere image
	dernier = os.clock()
	remote:FireServer("prendre", nom)
end

-- Range avec son geste, puis fait la suite (arme normale ou arme suivante).
local function rangerAvecGeste(suite)
	if sortant then
		return
	end
	tenu = false
	if effet then
		effet.lacher()
		flamme = false
	end
	local function fin()
		sortant = false
		ranger(suite == nil)
		if suite then
			suite()
		end
	end
	if mot and mot.ranger(fin) then
		sortant = true
	else
		fin()
	end
end

-- TIRER ET RECHARGER -----------------------------------------------------------------------------------------------
local function occupe()
	return sortant or os.clock() < pretA
end
local function recharger()
	local reste, taille = joueur:GetAttribute("SpecialeChargeur"), joueur:GetAttribute("SpecialeTaille")
	if type(reste) == "number" and type(taille) == "number" and reste >= taille then
		return -- chargeur plein
	end
	if code and effet and not occupe() and not joueur:GetAttribute("SpecialeRecharge") and os.clock() - rechargeA > 0.6 then
		rechargeA = os.clock()
		effet.lacher()
		flamme = false
		effet.recharger()
		remote:FireServer("recharger", code)
	end
end
-- Le geste de recharge dure exactement le temps donne par le serveur.
joueur:GetAttributeChangedSignal("SpecialeRecharge"):Connect(function()
	local due = joueur:GetAttribute("SpecialeRecharge")
	if due and mot then
		mot.recharger(math.max(0.2, due - workspace:GetServerTimeNow()), (joueur:GetAttribute("SpecialeChargeur") or 1) <= 0)
	end
end)

local function tirer()
	if not (code and mot and effet) or not possible() or occupe() then
		return false
	end
	if joueur:GetAttribute("SpecialeRecharge") then
		return false
	end
	local reste = joueur:GetAttribute("SpecialeChargeur")
	if type(reste) == "number" and reste <= 0 then
		recharger()
		return false
	end
	local r = Branchement.ARMES[code]
	local cadence = if r.continu then 0.1 else r.cadence
	if os.clock() - dernier < cadence then
		return false
	end
	dernier = os.clock()
	if not (r.continu and flamme) then
		if mot.enCours() then
			mot.stop() -- tirer coupe une inspection
		end
		effet.appuyer(Branchement.viser({ mot.arme, joueur.Character }, 250))
	end
	flamme = r.continu == true
	mot.tirer()
	local c = workspace.CurrentCamera.CFrame
	remote:FireServer("tir", code, c.Position, c.LookVector)
	return true
end

-- DEMONSTRATION de l'etape en cours (touche 7) : le geste seul, sans tirer ni depenser de munitions.
local function demontrer()
	if not mot then
		return
	end
	local e = essaiDe(code)
	local etape = e and e.etape
	demo = nil
	if etape == "sortie" then
		if not mot.ranger(function() if mot then mot.sortir(false) end end) then
			mot.sortir(false)
		end
	elseif etape == "recharge" then
		mot.recharger(nil, false)
	elseif etape == "tir" then
		local m = mot
		task.spawn(function()
			for _ = 1, 4 do
				if mot ~= m then
					return
				end
				effet.appuyer(Branchement.viser({ m.arme, joueur.Character }, 250))
				m.tirer()
				task.wait(math.max(0.25, Branchement.ARMES[code].cadence) / ralenti)
			end
			if mot == m then
				effet.lacher()
			end
		end)
	elseif etape == "visee" then
		demo = { vise = true, fin = os.clock() + 2 }
	elseif etape == "repos" then
		demo = { vitesse = 16, fin = os.clock() + 2.5, puis = { vitesse = 23, course = true, fin = os.clock() + 5 } }
	elseif etape == "inspection" then
		mot.inspecter()
	elseif etape == "vide" then
		demo = { vide = true, fin = os.clock() + 2 }
	end
end

-- TOUCHES ----------------------------------------------------------------------------------------------------------
local contexte = Instance.new("InputContext")
contexte.Name = "ArmesSpeciales"
contexte.Priority = 3000
local function touche(nom, k, f)
	local a = Instance.new("InputAction")
	a.Name = nom
	a.Type = Enum.InputActionType.Bool
	local b = Instance.new("InputBinding")
	b.KeyCode = k
	b.Parent = a
	a.Parent = contexte
	a.Pressed:Connect(f)
end
touche("Sortir", Enum.KeyCode.Five, function()
	if code then
		rangerAvecGeste()
	elseif possible() and libre() then
		prendre(rang)
	end
end)
touche("Suivante", Enum.KeyCode.Six, function()
	if not (possible() and libre()) then
		return
	end
	if code then
		local suivant = rang % #liste + 1
		joueur:SetAttribute("AnimVarianteLS", nil)
		rangerAvecGeste(function()
			prendre(suivant)
		end)
	else
		prendre(rang)
	end
end)
touche("Inspecter", Enum.KeyCode.N, function()
	if mot and not occupe() and not mot.enCours() and libre() then
		mot.inspecter()
	end
end)
if ESSAIS then
	touche("EssaiVariante", Enum.KeyCode.Zero, function()
		local e = code and essaiDe(code)
		if e and #e.lettres > 0 then
			joueur:SetAttribute("AnimVarianteLS", e.lettres[(table.find(e.lettres, e.variante) or 0) % #e.lettres + 1])
		end
	end)
	touche("EssaiRejouer", Enum.KeyCode.Seven, demontrer)
	touche("EssaiRalenti", Enum.KeyCode.Eight, function()
		ralenti = if ralenti == 1 then 0.25 else 1
	end)
	touche("EssaiSansMort", Enum.KeyCode.Nine, function()
		remote:FireServer("essai")
	end)
	local function reprendre()
		if code then
			prendre(rang, true)
			demontrer()
		end
	end
	joueur:GetAttributeChangedSignal("AnimVarianteLS"):Connect(reprendre)
	joueur:GetAttributeChangedSignal("AnimEtapeLS"):Connect(reprendre)
	joueur:GetAttributeChangedSignal("ArmeVoulueLS"):Connect(function()
		local n = table.find(liste, joueur:GetAttribute("ArmeVoulueLS"))
		if n and possible() then
			joueur:SetAttribute("AnimVarianteLS", nil)
			prendre(n)
		end
	end)
	joueur:GetAttributeChangedSignal("AnimFigeLS"):Connect(function()
		local q = joueur:GetAttribute("AnimFigeLS")
		if mot then
			local nom, t = (q or ""):match("^(%w+):([%d%.]+)$")
			mot.figer(nom, tonumber(t))
		end
	end)
end
contexte.Parent = joueur
-- Clic, R, 1 et 2 sont deja pris par le jeu (ContextActionService dans Combat, qui les absorbe) : une InputAction
-- ne les recoit pas (essaye le 27/12). On les lit donc avec UserInputService, comme le jeu.
UIS.InputBegan:Connect(function(entree)
	if not code then
		return
	end
	if entree.UserInputType == Enum.UserInputType.MouseButton1 then
		if libre() then
			tenu = true
			tirer()
		end
	elseif entree.KeyCode == Enum.KeyCode.R then
		if libre() then
			recharger()
		end
	elseif entree.KeyCode == Enum.KeyCode.One or entree.KeyCode == Enum.KeyCode.Two then
		rangerAvecGeste()
	end
end)
UIS.InputChanged:Connect(function(entree)
	if code and entree.UserInputType == Enum.UserInputType.MouseWheel and libre() then
		rangerAvecGeste() -- la molette change d'arme normale : on rend la main au jeu
	end
end)
UIS.InputEnded:Connect(function(entree)
	if entree.UserInputType == Enum.UserInputType.MouseButton1 then
		tenu = false
		if effet then
			effet.lacher()
			flamme = false
		end
	end
end)

-- MARQUES SUR LES CIBLES (proposition) : le serveur date GelLS / VeninLS / FeuLS sur l'ennemi, on le teinte tant que ca dure.
local CS = game:GetService("CollectionService")
local TEINTES = {
	{ "FeuLS", Color3.fromRGB(255, 140, 40) },
	{ "VeninLS", Color3.fromRGB(110, 255, 90) },
	{ "GelLS", Color3.fromRGB(120, 220, 255) },
}
task.spawn(function()
	while true do
		task.wait(0.1)
		local maintenant = workspace:GetServerTimeNow()
		for _, modele in CS:GetTagged("MarqueSpecialeLS") do
			local couleur = nil
			for _, t in TEINTES do
				local fin = modele:GetAttribute(t[1])
				if type(fin) == "number" and fin > maintenant then
					couleur = t[2]
					break
				end
			end
			local marque = modele:FindFirstChild("MarqueSpecialeLS")
			if couleur then
				if not marque then
					marque = Instance.new("Highlight")
					marque.Name = "MarqueSpecialeLS"
					marque.DepthMode = Enum.HighlightDepthMode.Occluded
					marque.FillTransparency = 0.55
					marque.OutlineTransparency = 0.15
					marque.Parent = modele
				end
				marque.FillColor = couleur
				marque.OutlineColor = couleur
			elseif marque then
				marque:Destroy()
			end
		end
	end
end)
-- Catenaire : arcs vers les ennemis voisins touches (le serveur envoie les points).
remote.OnClientEvent:Connect(function(quoi, depart, points)
	if quoi ~= "arcs" or typeof(depart) ~= "Vector3" or type(points) ~= "table" then
		return
	end
	local prec = depart
	for _, pt in points do
		if typeof(pt) ~= "Vector3" then
			continue
		end
		local p = Instance.new("Part")
		p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.Transparency = true, false, false, false, 1
		p.Size = Vector3.one * 0.2
		p.Position = prec
		local a0, a1 = Instance.new("Attachment"), Instance.new("Attachment")
		a0.Parent, a1.Parent = p, p
		a1.WorldPosition = pt
		local b = Instance.new("Beam")
		b.Attachment0, b.Attachment1 = a0, a1
		b.Color = ColorSequence.new(Color3.fromRGB(190, 235, 255))
		b.LightEmission, b.Brightness = 1, 4
		b.Width0, b.Width1 = 0.45, 0.25
		b.FaceCamera = true
		b.Transparency = NumberSequence.new(0.1)
		b.Parent = p
		p.Parent = workspace
		game:GetService("Debris"):AddItem(p, 0.3)
		prec = pt
	end
end)

-- CHAQUE IMAGE -----------------------------------------------------------------------------------------------------
local avant, retard = workspace.CurrentCamera.CFrame, Vector2.zero
RunService:BindToRenderStep("ArmesSpeciales", Enum.RenderPriority.Last.Value, function(dt)
	if not possible() then
		vues = {} -- nouvelle partie : la premiere prise rejoue son geste
	end
	if not mot or not code then
		texte.Text = if joueur:GetAttribute("EssaiSansMortLS") then "MODE ESSAI : sans mort  [9]" else ""
		titre.Text = ""
		point.Visible = false
		return
	end
	if not possible() then
		ranger()
		return
	end
	if tenu and libre() then -- bouton tenu : l'arme retire a sa cadence (proposition)
		if not tirer() and (joueur:GetAttribute("SpecialeRecharge") or (joueur:GetAttribute("SpecialeChargeur") or 1) <= 0) then
			effet.lacher()
			flamme = false
		end
	end
	if not mot then
		return
	end
	local cam = workspace.CurrentCamera
	local rx, ry = (avant:Inverse() * cam.CFrame):ToOrientation()
	avant = cam.CFrame
	retard = retard:Lerp(Vector2.new(math.clamp(rx, -0.08, 0.08), math.clamp(ry, -0.08, 0.08)), 1 - math.exp(-10 * dt))
	local racine = joueur.Character:FindFirstChild("HumanoidRootPart")
	local v = if racine then (racine.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude else 0
	if demo and os.clock() > demo.fin then
		demo = demo.puis
	end
	local d = demo or {}
	local vise = d.vise or (UIS:IsMouseButtonPressed(Enum.UserInputType.MouseButton2) and libre() and not joueur:GetAttribute("SpecialeRecharge") and not occupe())
	viseK += ((if vise then 1 else 0) - viseK) * (1 - math.exp(-12 * dt))
	point.Visible = viseK > 0.5
	local e = mot.etat
	e.vise, e.ralenti = viseK, ralenti
	e.vitesse = d.vitesse or v
	e.course = d.course or (v > 19 and viseK < 0.3) -- marche 16, course 23
	e.vide = d.vide or ((joueur:GetAttribute("SpecialeChargeur") or 1) <= 0 and not joueur:GetAttribute("SpecialeRecharge"))
	mot.maj(dt, cam.CFrame, retard)
	if ESSAIS and code then
		local q = essaiDe(code)
		local x = q and q.variante and Moteur.variantes(q.donnees, code, q.etape)[q.variante]
		titre.Text = if x then string.format("%s  ·  %s  ·  %s  %s", NOMS[code], Moteur.TITRES[q.etape] or q.etape, q.variante, x.nom or "") else ""
		texte.Text = string.format("[5] ranger  [6] arme suivante  [0] variante suivante  [7] rejouer  [8] ralenti %s  [9] sans mort %s", if ralenti < 1 then "OUI" else "non", if joueur:GetAttribute("EssaiSansMortLS") then "OUI" else "non")
	end
end)
