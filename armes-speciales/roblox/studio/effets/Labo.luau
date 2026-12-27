-- Banc d'essai des 9 armes, dans un seul test en jeu, côté client. À ranger à côté des modules d'effets, avec un dossier « Armes ».
--   local L = require(game.ReplicatedStorage.EssaiEffets.Labo)
--   L.couper()                                    -- arrête EssaiArme chez ce client seulement
--   L.montrer("58A-gyroscope", "droite")          -- droite, gauche ou joueur ; L.vue(depuis, vers, champ) pour une autre
--   L.repos(idees, reglages)                      -- lueurs du repos, qui vivent
--   L.figer(t, idees, reglages)                   -- un tir neuf, arrêté t secondes après
--   L.mesurer("nom", duree, tirs, idees, reglages, ecart)
local RunService = game:GetService("RunService")
local Stats = game:GetService("Stats")
local B = require(script.Parent.Branchement)
local P0 = Vector3.new(0, 100, 0)
local LAMPES = { Cle = Vector3.new(5, 5.5, 3), Contre = Vector3.new(-4, 3.6, -1), Bas = Vector3.new(1.5, -1.5, -6), Face = Vector3.new(7, -1, 0) }
local VUES = {
	droite = { Vector3.new(13, 102, -5), Vector3.new(0, 100.3, -2.6), 42 },
	gauche = { Vector3.new(-13, 102, -5), Vector3.new(0, 100.3, -2.6), 42 },
	joueur = { Vector3.new(-3.2, 103.2, 7), Vector3.new(-2, 100.6, -20), 60 },
}
local M = { cible = P0 + Vector3.new(0, 0.3, -30), normale = Vector3.zAxis }
local arme, poignee, vue
local marche, horloge, arret = false, 0, nil

local function vitesse(v)
	for _, racine in { workspace.Vitrine, workspace:FindFirstChild("Bonbonne_Effets") } do
		for _, d in racine:GetDescendants() do
			if d:IsA("ParticleEmitter") then
				d.TimeScale = v
			end
		end
	end
	for _, x in workspace:GetChildren() do
		if x.Name == "Bille" then
			for _, d in x:GetDescendants() do
				if d:IsA("ParticleEmitter") then
					d.TimeScale = v
				end
			end
		end
	end
end

function M.couper()
	local s = game:GetService("Players").LocalPlayer.PlayerScripts:FindFirstChild("EssaiArme")
	if s then
		s.Enabled = false
	end
	pcall(function()
		RunService:UnbindFromRenderStep("EssaiArme")
	end)
	for _, x in workspace:GetChildren() do
		if x:IsA("Model") and x:FindFirstChild("Racine", true) then
			x:Destroy()
		end
	end
	local L = game:GetService("Lighting")
	L.Ambient = Color3.fromRGB(44, 50, 56) -- celles de Vitrine : EssaiArme les change
	L.OutdoorAmbient = L.Ambient
end

function M.vue(depuis, vers, champ)
	vue = { CFrame.lookAt(depuis, vers), champ or 42 }
end
RunService:BindToRenderStep("VueLabo", Enum.RenderPriority.Last.Value, function()
	local c = workspace.CurrentCamera
	if vue and c then
		c.CameraType = Enum.CameraType.Scriptable
		c.CFrame, c.FieldOfView = vue[1], vue[2]
	end
end)

local function lacherEffet()
	if poignee then
		poignee.detruire()
		poignee = nil
	end
	marche = false
end
function M.montrer(code, cote)
	lacherEffet()
	local v = workspace.Vitrine
	for _, x in v:GetChildren() do
		if x:IsA("Model") then
			x:Destroy()
		end
	end
	local s = if cote == "droite" then 1 else -1
	for nom, d in LAMPES do
		v[nom].CFrame = CFrame.lookAt(P0 + Vector3.new(d.X * s, d.Y, d.Z), P0)
	end
	v.Fond.CFrame = CFrame.new(P0 - Vector3.new(22 * s, 0, 0))
	arme = script.Parent.Armes[code]:Clone()
	arme:PivotTo(CFrame.new(P0))
	arme.Parent = v
	M.arme = arme
	M.vue(table.unpack(VUES[cote]))
end

local function prendre(idees, reglages, auto)
	lacherEffet()
	local r = table.clone(reglages or {})
	r.manuel = not auto
	poignee = B.prendre(arme, idees == true, r, true)
	M.effet = poignee.effet
	return poignee
end
function M.repos(idees, reglages)
	prendre(idees, reglages)
	horloge, arret, marche = 0, nil, true
end
local function avancerJusque(t)
	horloge, arret, marche = 0, t, true
	while marche do
		RunService.RenderStepped:Wait()
	end
end
function M.figer(t, idees, reglages)
	prendre(idees, reglages)
	avancerJusque(0.3)
	poignee.appuyer(M.cible, M.normale)
	avancerJusque(t)
	vitesse(0)
	return horloge
end
RunService.PreSimulation:Connect(function(dt)
	if marche and poignee then
		horloge += dt
		poignee.effet:avancer(dt)
		if arret and horloge >= arret then
			marche = false
		end
	end
end)

local function mediane(l, q)
	table.sort(l)
	return if #l == 0 then 0 else l[math.clamp(math.ceil(#l * q), 1, #l)]
end
-- tirs : false = repos ; ecart : secondes entre deux tirs. idees = nil : arme sans effet.
function M.mesurer(nom, duree, tirs, idees, reglages, ecart)
	lacherEffet()
	if idees ~= nil then
		prendre(idees, reglages, true)
	end
	task.wait(1)
	local dt, cpu, gpu, des = {}, {}, {}, {}
	local fin, prochain = os.clock() + duree, 0
	while os.clock() < fin do
		if tirs and os.clock() >= prochain then
			prochain = os.clock() + ecart
			poignee.appuyer(M.cible, M.normale)
		end
		table.insert(dt, (RunService.RenderStepped:Wait()))
		table.insert(cpu, Stats.RenderCPUFrameTime * 1000)
		table.insert(gpu, Stats.RenderGPUFrameTime * 1000)
		table.insert(des, Stats.SceneDrawcallCount)
	end
	local total = 0
	for _, d in dt do
		total += d
	end
	local c = if poignee then poignee.effet:compter() else {}
	local ligne = string.format(
		"%s | %s | %.1f i/s | 1%% lent %.0f | cpu %.1f | gpu %.2f | dessins %d (pic %d) | bandes %s lampes %s emetteurs %s particules %s",
		arme.Name, nom, #dt / total, 1 / mediane(dt, 0.99), mediane(cpu, 0.5), mediane(gpu, 0.5), mediane(des, 0.5), mediane(des, 1),
		tostring(c.beams), tostring(c.lumieres), tostring(c.emetteurs), tostring(c.particules)
	)
	lacherEffet()
	return ligne
end

return M
