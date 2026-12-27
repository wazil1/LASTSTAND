--!strict
-- Place de test seulement : tient une arme en vue premiere personne. E : arme suivante. F : l'inspecter.
-- Copie dans la place : StarterPlayer.StarterPlayerScripts.EssaiArme. Armes lues dans ReplicatedStorage.ArmesEssai.
local RunService = game:GetService("RunService")
local joueur = game:GetService("Players").LocalPlayer
local dossier = game:GetService("ReplicatedStorage"):WaitForChild("ArmesEssai")
local cam = workspace.CurrentCamera

local ECHELLE = 0.3 -- les armes font 6 a 9 studs : taille en main a valider par l'utilisateur
local PRISE = CFrame.new(0.78, -0.66, -2.05) * CFrame.Angles(math.rad(3), math.rad(5), 0)
local INSPECTER = CFrame.new(0.15, -0.1, -2.6) * CFrame.Angles(math.rad(6), math.rad(75), math.rad(-4))

joueur.CameraMode = Enum.CameraMode.LockFirstPerson
-- Lumiere du terrain, chez le joueur seulement : ne change pas la vitrine
local L = game:GetService("Lighting")
L.Ambient = Color3.fromRGB(50, 54, 60)
L.OutdoorAmbient = L.Ambient

local liste = dossier:GetChildren()
table.sort(liste, function(a, b)
	return a.Name < b.Name
end)
local rang, arme = 1, nil :: Model?

-- Effets : repos valide ; tir et idees = PROPOSITIONS, visibles dans la place de test seulement
local EFFETS = game:GetService("ReplicatedStorage"):WaitForChild("Effets")
local AVEC_EFFETS: { [string]: any } = { -- arme prete -> toutes ses idees allumees (touche G)
	["58A-gyroscope"] = { anneaux = true, disque = true, courant = true, bagues = true, detente = true, charge = true, bille = true },
}
local effet, idees = nil :: any, true -- 58A : tir avec toutes les idees choisi par l'utilisateur le 27/12/2026

local function prendre(n: number)
	if effet then
		effet:detruire() -- avant l'arme
		effet = nil
	end
	if arme then
		arme:Destroy()
	end
	local m = liste[n]:Clone() :: Model
	m:ScaleTo(ECHELLE)
	for _, d in m:GetDescendants() do
		if d:IsA("PointLight") then
			d.Range *= ECHELLE -- ScaleTo ne reduit pas les lampes
		end
	end
	m.Parent = workspace
	arme = m
	if AVEC_EFFETS[m.Name] then -- apres ScaleTo : le module mesure l'echelle a la creation
		effet = (require :: any)(EFFETS:FindFirstChild(m.Name)).creer(m, if idees then AVEC_EFFETS[m.Name] else nil)
		effet:repos()
	end
end

local contexte = Instance.new("InputContext")
contexte.Name = "EssaiArme"
local function touche(nom: string, code: Enum.KeyCode): InputAction
	local a = Instance.new("InputAction")
	a.Name = nom
	a.Type = Enum.InputActionType.Bool
	local b = Instance.new("InputBinding")
	b.KeyCode = code
	b.Parent = a
	a.Parent = contexte
	return a
end
local suivante, inspecter = touche("ArmeSuivante", Enum.KeyCode.E), touche("Inspecter", Enum.KeyCode.F)
local tirer, bascule = touche("Tirer", Enum.KeyCode.MouseLeftButton), touche("Idees", Enum.KeyCode.G)
contexte.Parent = joueur

local examen = false
suivante.Pressed:Connect(function()
	rang = rang % #liste + 1
	prendre(rang)
end)
bascule.Pressed:Connect(function()
	idees = not idees
	prendre(rang)
end)
local dernier = 0
tirer.Pressed:Connect(function()
	if effet and os.clock() - dernier > 0.4 then
		dernier = os.clock()
		effet:tirer()
	end
end)
inspecter.Pressed:Connect(function()
	examen = not examen
end)

prendre(1)

local pose, avant, retard, pas = PRISE, cam.CFrame, Vector2.zero, 0
RunService:BindToRenderStep("EssaiArme", Enum.RenderPriority.Camera.Value + 1, function(dt: number)
	if not arme then
		return
	end
	-- l'arme traine un peu derriere le regard et balance pendant la marche
	local rx, ry = (avant:Inverse() * cam.CFrame):ToOrientation()
	avant = cam.CFrame
	local k = 1 - math.exp(-10 * dt)
	retard = retard:Lerp(Vector2.new(math.clamp(rx, -0.08, 0.08), math.clamp(ry, -0.08, 0.08)), k)
	local perso = joueur.Character
	local racine = perso and perso:FindFirstChild("HumanoidRootPart") :: BasePart?
	local v = if racine then (racine.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude else 0
	pas += dt * v * 0.55
	local a = math.min(v / 16, 1) * 0.03
	pose = pose:Lerp(if examen then INSPECTER else PRISE, 1 - math.exp(-9 * dt))
	arme:PivotTo(cam.CFrame * CFrame.new(math.sin(pas) * a, -math.abs(math.cos(pas)) * a, 0) * CFrame.Angles(-retard.X, -retard.Y, 0) * pose)
end)
