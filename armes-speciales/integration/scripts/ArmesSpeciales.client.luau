--!strict
-- ARMES SPECIALES (copie de travail, 27/12/2026) : tient une arme speciale en vue joueur pendant une mission.
-- Touches : 5 = sortir ou ranger l'arme speciale ; 6 = arme speciale suivante ; clic = tirer ; clic droit = viser ; R = recharger ;
-- 1 / 2 / molette = revenir aux armes normales ; 7 = tenue (essai) ; 8 = recul (essai) ; 9 = mode d'essai sans mort (copie seulement).
-- L'arme est un modele place dans le monde devant la camera (les particules ne se dessinent pas dans le ViewportFrame du jeu).
-- Effets : ReplicatedStorage.Effets.Branchement (equipe des armes). Degats : serveur, ServerScriptService.Survie.Speciales.
-- Les coequipiers ne voient ni l'arme ni ses effets : pas encore fait.
local RunService = game:GetService("RunService")
local RS = game:GetService("ReplicatedStorage")
local joueur = game:GetService("Players").LocalPlayer
local remote = RS:WaitForChild("ArmeSpeciale") :: RemoteEvent
local dossier = RS:WaitForChild("ArmesSpeciales")
local Branchement = (require :: any)(RS:WaitForChild("Effets"):WaitForChild("Branchement"))

local ECHELLE = 0.3
local MAIN = CFrame.new(0.82, -0.94, -1.39) * CFrame.Angles(math.rad(3), math.rad(5), 0)
local NOMS: { [string]: string } = {
	["52A-patin"] = "PATIN", ["52C-catenaire"] = "CATENAIRE", ["54B-croc"] = "CROC", ["54C-azote"] = "AZOTE",
	["55C-bonbonne"] = "BONBONNE", ["57B-chalumeau"] = "CHALUMEAU", ["57B-chalumeau-amelioree"] = "CHALUMEAU +",
	["58A-gyroscope"] = "GYROSCOPE", ["58A-gyroscope-amelioree"] = "GYROSCOPE +",
}
-- ESSAIS A FAIRE VALIDER PAR L'UTILISATEUR (retours du joueur-testeur, 27/12). Rien n'est definitif.
-- Interrupteurs : attributs du joueur, poses chez lui seulement. Touche 7 : tenue ancienne / proposee. Touche 8 : recul.
--   TenueProposeeLS = true : chaque arme prend son reglage ci-dessous. Sinon : echelle 0,3 et prise d'origine pour toutes.
--   ReculLS = true : petit recul visuel a chaque tir.
-- decalage : deplacement de la prise, en studs, dans le repere de la camera (droite, haut, arriere). echelle : facteur sur 0,3.
-- recul : { studs vers l'arriere, degres vers le haut, secondes }.
-- TENUE TRANCHEE PAR L'UTILISATEUR (28/12/2026) : Gyroscopes et Bonbonne prennent la tenue proposee d'office ; Patin garde
-- l'ancienne ; Catenaire, Croc et Azote inchanges. Reste en essai (touche 7) : le Chalumeau, a reduire un peu et a tourner.
local TENUE: { [string]: Vector3 } = {
	["55C-bonbonne"] = Vector3.new(-0.2, 0.42, 0.25),
	["58A-gyroscope"] = Vector3.new(0.3, -0.3, -0.45),
	["58A-gyroscope-amelioree"] = Vector3.new(0.3, -0.3, -0.45),
}
local TENUE_PROPOSEE_AU_DEPART = true -- ne concerne plus que le Chalumeau
local RECUL_AU_DEPART = false
type Essai = { decalage: Vector3?, echelle: number?, tourne: CFrame?, recul: { number } }
local ESSAIS: { [string]: Essai } = {
	["52A-patin"] = { recul = { 0.16, 2.2, 0.28 } },
	["52C-catenaire"] = { recul = { 0.1, 1.4, 0.2 } },
	["54B-croc"] = { recul = { 0.2, 3, 0.26 } },
	["54C-azote"] = { recul = { 0.07, 1, 0.16 } },
	["55C-bonbonne"] = { recul = { 0.05, 0.8, 0.16 } },
	["57B-chalumeau"] = { decalage = Vector3.new(0.05, 0.1, -0.1), echelle = 0.82, tourne = CFrame.Angles(0, math.rad(14), math.rad(-8)), recul = { 0.012, 0.15, 0.1 } },
	["57B-chalumeau-amelioree"] = { decalage = Vector3.new(0.05, 0.1, -0.1), echelle = 0.82, tourne = CFrame.Angles(0, math.rad(14), math.rad(-8)), recul = { 0.016, 0.2, 0.1 } },
	["58A-gyroscope"] = { recul = { 0.12, 2, 0.22 } },
	["58A-gyroscope-amelioree"] = { recul = { 0.14, 2.4, 0.24 } },
}
joueur:SetAttribute("TenueProposeeLS", TENUE_PROPOSEE_AU_DEPART)
joueur:SetAttribute("ReculLS", RECUL_AU_DEPART)
local tirA = -10 -- heure du dernier tir, pour le recul
-- Visee (proposition) : clic droit tenu, l'arme se rapproche du centre. Deplacement en studs (droite, haut, arriere).
local VISEE = Vector3.new(-0.3, 0.06, 0.1)
local viseK = 0
local rechargeA = -10 -- evite deux recharges de suite avant la reponse du serveur

-- MAINS (essai, 28/12/2026, a faire choisir par l'utilisateur sur planche de 4). Touche 0 : variante suivante (0 = sans mains).
-- On reprend les mains du jeu de base ET leurs poses : les cinq pieces rigides que ReplicatedStorage.FPS.Rig fabrique
-- (L gant gauche, R gant droit, I index, A manche gauche, C manche droite), copiees depuis PlayerGui...RigLS, et la pose de
-- repos (clip "idle") d'une arme du jeu qui ressemble a l'arme speciale, lue dans ReplicatedStorage.FPS.lsNN.
-- Familles relevees : 29 Olympia / 17 Model 1887 (crosse droite, main droite inclinee de 28 deg) ; 3 M4A1 / 12 SPAS-12
-- (poignee pistolet, main gauche sous le garde-main) ; 44 Striker / 23 AUG / 22 MP7 (poignee avant verticale) ;
-- 6 Desert Eagle / 43 Python (arme de poing, main gauche en coupe).
-- droite / gauche : numero de l'arme du jeu dont on prend la pose de chaque main. snap : attache de l'arme speciale sur
-- laquelle on aligne la main gauche en longueur. d : retouche de l'ensemble ; g : retouche de la main gauche (studs).
type Prise = { nom: string, droite: number, gauche: number?, snap: string?, bas: number?, k: number?, d: CFrame?, g: Vector3? }
local ALLONGE = { A = 1.8, C = 1 } -- la manche gauche est allongee pour que son bout sorte de l'ecran
-- Choix de l'utilisateur (28/12/2026) : prise A du Croc (pose de l'Olympia), « mais il faut que la main aille plus bas
-- chercher la poignee qu'on a creee sur l'arme, et fais pareil pour les prochaines ». Regle : la pose vient d'une arme
-- du jeu, puis la main gauche est posee sur la poignee avant de l'arme speciale (attache snap), en hauteur aussi.
-- bas : hauteur du centre du gant par rapport a l'attache (-0.09 = paume sous une poignee couchee ; 0 = poignee debout).
local MAINS: { [string]: { Prise } } = {
	["54B-croc"] = { { nom = "Olympia, main sur la poignee cordee", droite = 29, gauche = 29, snap = "MainGauche" } },
	["52A-patin"] = { { nom = "M60 + pompe du SPAS-12", droite = 38, gauche = 12, snap = "MainGauche" } },
	["52C-catenaire"] = { { nom = "M4A1 + poignee avant du Striker", droite = 3, gauche = 44, snap = "MainGauche", bas = 0 } },
	["54C-azote"] = { { nom = "AUG, poignee avant", droite = 23, gauche = 23, snap = "MainGauche", bas = 0 } },
	["57B-chalumeau"] = { { nom = "M4A1, main sous la coque", droite = 3, gauche = 3, snap = "MainGauche" } },
	["57B-chalumeau-amelioree"] = { { nom = "M4A1, main sous la coque", droite = 3, gauche = 3, snap = "MainGauche" } },
	["55C-bonbonne"] = { { nom = "deux mains sous le tube (a inventer)", droite = 3, gauche = 29, snap = "MainGauche", k = 0.6 } }, -- mains reduites : a taille 1 elles cachent l'arme
	["58A-gyroscope"] = { { nom = "arme de poing, une main", droite = 6 } },
	["58A-gyroscope-amelioree"] = { { nom = "arme de poing, une main", droite = 6 } },
}
local HttpService = game:GetService("HttpService")
local FPS = RS:WaitForChild("FPS")
local centres: { [string]: Vector3 }? = nil
local poses: { [number]: { [string]: CFrame } } = {}
local function lirePose(n: number): ({ [string]: CFrame }, { [string]: Vector3 })
	if not centres then
		local commun = HttpService:JSONDecode((require :: any)(FPS:WaitForChild("common")))
		local c: { [string]: Vector3 } = {}
		for tag, g in commun.groups do
			local lo, hi = Vector3.one * 50, Vector3.one * -50
			for _, r in g[1] do
				local p = Vector3.new(r[1], r[2], r[3])
				lo, hi = lo:Min(p), hi:Max(p)
			end
			c[tag] = (lo + hi) / 2
		end
		centres = c
	end
	if not poses[n] then
		local data = HttpService:JSONDecode((require :: any)(FPS:WaitForChild(string.format("ls%02d", n))))
		local cle: any = nil
		for _, clip in data.clips do
			if clip.id == "idle" then
				cle = clip.keys[1]
			end
		end
		local function mat(j: number): CFrame -- ordre des cles de Rig : W L R F B D X I A C
			return CFrame.new(table.unpack(data.mats[cle[j + 1]]))
		end
		local L, R = mat(2), mat(3)
		poses[n] = { L = L, R = R, I = R * mat(8), A = L * mat(9), C = R * mat(10) }
	end
	return poses[n], centres :: { [string]: Vector3 }
end
joueur:SetAttribute("MainsVarianteLS", 1)
local mains: { [string]: BasePart } = {}
local mainsRel: { [string]: CFrame } = {}
local mainsModele: Model? = nil
local function oterMains()
	if mainsModele then
		mainsModele:Destroy()
		mainsModele = nil
	end
	table.clear(mains)
	table.clear(mainsRel)
end
local function poserMains(m: Model, nom: string)
	oterMains()
	local prises = MAINS[nom]
	local prise = prises and prises[joueur:GetAttribute("MainsVarianteLS") :: number]
	local rig = joueur:WaitForChild("PlayerGui"):FindFirstChild("RigLS", true)
	if not prise or not rig then
		return
	end
	local src: { [string]: BasePart } = {}
	for _, tag in { "L", "R", "I", "A", "C" } do
		local p = rig:FindFirstChild(tag)
		if not (p and p:IsA("BasePart")) then
			return
		end
		src[tag] = p
	end
	local pivot = m:GetPivot()
	local function attache(n: string): Vector3?
		for _, d in m:GetDescendants() do
			if d:IsA("Attachment") and d.Name == n then
				return pivot:PointToObjectSpace(d.WorldPosition)
			end
		end
		return nil
	end
	local md = attache("MainDroite")
	if not md then
		return
	end
	local k = (joueur:GetAttribute("MainsEchelleLS") :: number?) or prise.k or 1
	local pd, c = lirePose(prise.droite)
	local gantD = pd.R * c.R -- centre du gant droit dans le repere de l'arme du jeu (origine : sa poignee)
	-- repere de l'arme du jeu, pose sur l'arme speciale : le gant droit vient sur l'attache MainDroite
	local F = CFrame.new(md - Vector3.new(0, gantD.Y, gantD.Z) * k) * ((joueur:GetAttribute("MainsEssaiD") :: CFrame?) or prise.d or CFrame.identity)
	local modele = Instance.new("Model")
	modele.Name = "MainsSpeciales"
	local function piece(tag: string, pose: CFrame, decal: Vector3, main: CFrame?): CFrame
		local w = pose * CFrame.new(c[tag])
		local rel = F * (w.Rotation + w.Position * k + decal)
		local p = src[tag]:Clone()
		p.Size *= k
		local f = ALLONGE[tag]
		if f and f ~= 1 and main then -- manche : allongee du cote oppose a la main
			local long = p.Size.Z
			local sens = if rel:VectorToObjectSpace(rel.Position - main.Position).Z >= 0 then 1 else -1
			p.Size = Vector3.new(p.Size.X, p.Size.Y, long * f)
			rel *= CFrame.new(0, 0, sens * long * (f - 1) / 2)
		end
		p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
		p.CFrame = pivot * rel
		p.Parent = modele
		mains[tag], mainsRel[tag] = p, rel
		return rel
	end
	local droite = piece("R", pd.R, Vector3.zero)
	piece("I", pd.I, Vector3.zero)
	piece("C", pd.C, Vector3.zero, droite)
	if prise.gauche then
		local pg = lirePose(prise.gauche)
		local gantG = pg.L * c.L
		local decal = (joueur:GetAttribute("MainsEssaiG") :: Vector3?) or prise.g or Vector3.zero
		local cible = prise.snap and attache(prise.snap)
		if cible then
			local ici = F:PointToObjectSpace(cible)
			decal += Vector3.new(0, ici.Y + (prise.bas or -0.09) - gantG.Y * k, ici.Z - gantG.Z * k)
		end
		local gauche = piece("L", pg.L, decal)
		piece("A", pg.A, decal, gauche)
	end
	modele.Parent = workspace
	mainsModele = modele
end

local liste: { string } = {}
for _, m in dossier:GetChildren() do
	table.insert(liste, m.Name)
end
table.sort(liste)

task.spawn(function() -- les images des armes mettent du temps a arriver : les demander d'avance
	pcall(function()
		game:GetService("ContentProvider"):PreloadAsync(dossier:GetChildren())
	end)
end)

local rang = 1
local code: string? = nil
local arme: Model? = nil
local effet: any = nil
local prise = MAIN
local dernier = 0
local tenu = false
local flamme = false -- Chalumeau : la flamme est deja allumee

local ecran = Instance.new("ScreenGui")
ecran.Name = "ArmeSpecialeHUD"
ecran.ResetOnSpawn = false
ecran.DisplayOrder = 50
local texte = Instance.new("TextLabel")
texte.AnchorPoint = Vector2.new(1, 1)
texte.Position = UDim2.new(1, -36, 1, -4) -- sous le compteur, plus sur l'arme
texte.Size = UDim2.fromOffset(520, 14)
texte.BackgroundTransparency = 1
texte.Font = Enum.Font.RobotoMono
texte.TextSize = 11
texte.TextColor3 = Color3.fromRGB(190, 255, 110)
texte.TextStrokeTransparency = 0.4
texte.TextXAlignment = Enum.TextXAlignment.Right
texte.Text = ""
texte.Parent = ecran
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
ecran.IgnoreGuiInset = true
ecran.Parent = joueur:WaitForChild("PlayerGui")

local function possible(): boolean
	return joueur:GetAttribute("EnMission") ~= nil and joueur:GetAttribute("EtatVie") == "Debout" and joueur.Character ~= nil
end

local function ranger(dire: boolean?)
	tenu, flamme = false, false
	oterMains()
	if effet then
		effet.detruire() -- avant l'arme
		effet = nil
	end
	if arme then
		arme:Destroy()
		arme = nil
	end
	if code and dire ~= false then
		remote:FireServer("ranger")
	end
	code = nil
	joueur:SetAttribute("SpecialeNomLS", nil)
	texte.Text = ""
end

local function prendre(n: number)
	ranger(false)
	if not possible() then
		return
	end
	rang = n
	local nom = liste[n]
	local m = (dossier:FindFirstChild(nom) :: Model):Clone()
	local essai = ESSAIS[nom]
	local propose = joueur:GetAttribute("TenueProposeeLS") == true
	-- TenueEssaiLS / EchelleEssaiLS : reglage a la volee pendant un essai (prioritaires)
	local decalage = joueur:GetAttribute("TenueEssaiLS") or (if propose and essai then essai.decalage else nil) or TENUE[nom] or Vector3.zero
	local tourne = (joueur:GetAttribute("TourneEssaiLS") :: CFrame?) or (if propose and essai then essai.tourne else nil) or CFrame.identity
	local echelle = ECHELLE * (joueur:GetAttribute("EchelleEssaiLS") or (if propose and essai then essai.echelle else nil) or 1)
	m:ScaleTo(echelle)
	for _, d in m:GetDescendants() do
		if d:IsA("PointLight") then
			d.Range *= echelle -- ScaleTo ne reduit pas les lampes
		elseif d:IsA("BasePart") then
			d.CanCollide, d.CanQuery, d.CanTouch, d.CastShadow = false, false, false, false
		end
	end
	local main = m:FindFirstChild("MainDroite", true)
	prise = CFrame.new(decalage) * MAIN * tourne
	if main and main:IsA("Attachment") then
		prise = prise * CFrame.new(-m:GetPivot():PointToObjectSpace(main.WorldPosition))
	end
	joueur:SetAttribute("SpecialeNomLS", NOMS[nom] or nom)
	m:PivotTo(workspace.CurrentCamera.CFrame * prise)
	m.Parent = workspace
	arme, code = m, nom
	effet = Branchement.prendre(m, true) -- apres ScaleTo, les lampes et Parent ; tir "avec les idees", choix de l'utilisateur
	dernier = os.clock()
	remote:FireServer("prendre", nom)
	poserMains(m, nom)
end

local function recharger()
	local reste, taille = joueur:GetAttribute("SpecialeChargeur"), joueur:GetAttribute("SpecialeTaille")
	if type(reste) == "number" and type(taille) == "number" and reste >= taille then
		return -- chargeur plein
	end
	if code and effet and not joueur:GetAttribute("SpecialeRecharge") and os.clock() - rechargeA > 0.6 then
		rechargeA = os.clock()
		effet.lacher()
		flamme = false
		effet.recharger()
		remote:FireServer("recharger", code)
	end
end

local function tirer(): boolean
	if not (code and arme and effet) or not possible() then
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
	local ignorer: { Instance } = { arme :: Instance, joueur.Character :: Instance }
	if not (r.continu and flamme) then
		effet.appuyer(Branchement.viser(ignorer, 250))
	end
	flamme = r.continu == true
	tirA = os.clock()
	local c = workspace.CurrentCamera.CFrame
	remote:FireServer("tir", code, c.Position, c.LookVector)
	return true
end

local contexte = Instance.new("InputContext")
contexte.Name = "ArmesSpeciales"
contexte.Priority = 3000
local function touche(nom: string, ...: Enum.KeyCode): InputAction
	local a = Instance.new("InputAction")
	a.Name = nom
	a.Type = Enum.InputActionType.Bool
	for _, k in { ... } do
		local b = Instance.new("InputBinding")
		b.KeyCode = k
		b.Parent = a
	end
	a.Parent = contexte
	return a
end
local sortir, suivante = touche("Sortir", Enum.KeyCode.Five), touche("Suivante", Enum.KeyCode.Six)
local tenueTouche, reculTouche = touche("TenueEssai", Enum.KeyCode.Seven), touche("ReculEssai", Enum.KeyCode.Eight)
local essaiTouche = touche("EssaiSansMort", Enum.KeyCode.Nine)
local mainsTouche = touche("MainsEssai", Enum.KeyCode.Zero)
mainsTouche.Pressed:Connect(function()
	local n = if code and MAINS[code] then #MAINS[code] else 0
	joueur:SetAttribute("MainsVarianteLS", ((joueur:GetAttribute("MainsVarianteLS") :: number) + 1) % (n + 1))
end)
for _, nom in { "MainsVarianteLS", "MainsEssaiD", "MainsEssaiG", "MainsEchelleLS", "TenueEssaiLS" } do
	joueur:GetAttributeChangedSignal(nom):Connect(function()
		if arme and code then
			prendre(rang) -- reprend l'arme : la prise peut aussi deplacer l'arme
		end
	end)
end
essaiTouche.Pressed:Connect(function()
	remote:FireServer("essai")
end)
contexte.Parent = joueur

local function libre(): boolean -- pas dans un menu ni dans le chat
	return game:GetService("UserInputService").MouseBehavior == Enum.MouseBehavior.LockCenter
end
sortir.Pressed:Connect(function()
	if code then
		ranger()
	elseif possible() and libre() then
		prendre(rang)
	end
end)
tenueTouche.Pressed:Connect(function()
	joueur:SetAttribute("TenueProposeeLS", not joueur:GetAttribute("TenueProposeeLS"))
	if code then
		prendre(rang)
	end
end)
reculTouche.Pressed:Connect(function()
	joueur:SetAttribute("ReculLS", not joueur:GetAttribute("ReculLS"))
end)
suivante.Pressed:Connect(function()
	if possible() and libre() then
		prendre(if code then rang % #liste + 1 else rang)
	end
end)
-- Clic, R, 1 et 2 sont deja pris par le jeu (ContextActionService dans Combat, qui les absorbe) : une InputAction
-- ne les recoit pas (essaye le 27/12). On les lit donc avec UserInputService, comme le jeu. 5 et 6 sont libres.
local UIS = game:GetService("UserInputService")
UIS.InputBegan:Connect(function(entree: InputObject)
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
		ranger()
	end
end)
UIS.InputChanged:Connect(function(entree: InputObject)
	if code and entree.UserInputType == Enum.UserInputType.MouseWheel and libre() then
		ranger() -- la molette change d'arme normale : on rend la main au jeu
	end
end)
UIS.InputEnded:Connect(function(entree: InputObject)
	if entree.UserInputType == Enum.UserInputType.MouseButton1 then
		tenu = false
		if effet then
			effet.lacher()
			flamme = false
		end
	end
end)

-- Marques sur les cibles (proposition) : le serveur date GelLS / VeninLS / FeuLS sur l'ennemi, on le teinte tant que ca dure.
local CS = game:GetService("CollectionService")
local TEINTES: { { any } } = {
	{ "FeuLS", Color3.fromRGB(255, 140, 40) },
	{ "VeninLS", Color3.fromRGB(110, 255, 90) },
	{ "GelLS", Color3.fromRGB(120, 220, 255) },
}
task.spawn(function()
	while true do
		task.wait(0.1)
		local maintenant = workspace:GetServerTimeNow()
		for _, modele in CS:GetTagged("MarqueSpecialeLS") do
			local couleur: Color3? = nil
			for _, t in TEINTES do
				local fin = modele:GetAttribute(t[1])
				if type(fin) == "number" and fin > maintenant then
					couleur = t[2]
					break
				end
			end
			local marque = modele:FindFirstChild("MarqueSpecialeLS") :: Highlight?
			if couleur then
				if not marque then
					local h = Instance.new("Highlight")
					h.Name = "MarqueSpecialeLS"
					h.DepthMode = Enum.HighlightDepthMode.Occluded
					h.FillTransparency = 0.55
					h.OutlineTransparency = 0.15
					h.Parent = modele
					marque = h
				end
				(marque :: Highlight).FillColor = couleur;
				(marque :: Highlight).OutlineColor = couleur
			elseif marque then
				marque:Destroy()
			end
		end
	end
end)
-- Catenaire : arcs vers les ennemis voisins touches (le serveur envoie les points).
remote.OnClientEvent:Connect(function(quoi: any, depart: any, points: any)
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

local avant, retard, pas = workspace.CurrentCamera.CFrame, Vector2.zero, 0
RunService:BindToRenderStep("ArmesSpeciales", Enum.RenderPriority.Last.Value, function(dt: number)
	texte.Text = if joueur:GetAttribute("EssaiSansMortLS") then "MODE ESSAI : sans mort  [9]" else ""
	local m = arme
	if not m or not code then
		point.Visible = false
		return
	end
	if not possible() then
		ranger()
		return
	end
	local r = Branchement.ARMES[code]
	if tenu and libre() then -- bouton tenu : l'arme retire a sa cadence (proposition)
		if not tirer() and (joueur:GetAttribute("SpecialeRecharge") or (joueur:GetAttribute("SpecialeChargeur") or 1) <= 0) then
			effet.lacher()
		flamme = false
		end
	end
	local cam = workspace.CurrentCamera
	local rx, ry = (avant:Inverse() * cam.CFrame):ToOrientation()
	avant = cam.CFrame
	retard = retard:Lerp(Vector2.new(math.clamp(rx, -0.08, 0.08), math.clamp(ry, -0.08, 0.08)), 1 - math.exp(-10 * dt))
	local racine = (joueur.Character :: Model):FindFirstChild("HumanoidRootPart") :: BasePart?
	local v = if racine then (racine.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude else 0
	pas += dt * v * 0.55
	local a = math.min(v / 16, 1) * 0.03
	local recul = CFrame.identity
	local essai = ESSAIS[code]
	if essai and joueur:GetAttribute("ReculLS") == true then
		local t = (os.clock() - tirA) / essai.recul[3]
		if t < 1 then
			local k = (1 - t) * (1 - t) -- part fort, revient doucement
			recul = CFrame.new(0, 0, essai.recul[1] * k) * CFrame.Angles(math.rad(essai.recul[2]) * k, 0, 0)
		end
	end
	local vise = UIS:IsMouseButtonPressed(Enum.UserInputType.MouseButton2) and libre() and not joueur:GetAttribute("SpecialeRecharge")
	viseK += ((if vise then 1 else 0) - viseK) * (1 - math.exp(-12 * dt))
	a *= 1 - 0.7 * viseK
	point.Visible = viseK > 0.5
	m:PivotTo(cam.CFrame * CFrame.new(VISEE * viseK) * CFrame.new(math.sin(pas) * a, -math.abs(math.cos(pas)) * a, 0) * CFrame.Angles(-retard.X, -retard.Y, 0) * recul * prise)
	if mainsModele then
		local pivot = m:GetPivot()
		for tag, p in mains do
			p.CFrame = pivot * mainsRel[tag]
		end
	end
	texte.Text = string.format("[5] ranger  [6] suivante  [7] tenue %s  [8] recul %s  [9] sans mort %s  [0] mains %s", if joueur:GetAttribute("TenueProposeeLS") then "proposee" else "ancienne", if joueur:GetAttribute("ReculLS") then "oui" else "non", if joueur:GetAttribute("EssaiSansMortLS") then "OUI" else "non", tostring(joueur:GetAttribute("MainsVarianteLS")))
end)
