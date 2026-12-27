-- Banc d'essai des effets, dans un test en jeu, côté client. Range à côté des modules d'effets.
--   local E = require(game.ReplicatedStorage.EssaiEffets.Essai)
--   E.preparer("58A-gyroscope", { bagues = true })   -- l'arme est celle de workspace.Vitrine
--   E.camera(Vector3.new(6, 101, -4), Vector3.new(0, 100, -2), 45)
--   E.figer(0.08)          -- refait un tir et s'arrête 0,08 s après : capture possible sans se presser
--   E.vivre()              -- laisse tourner ; E.tirs(0.4) : un tir toutes les 0,4 s
--   E.quart("Bague_1", Vector3.zAxis, 90) ; E.droit()
--   E.mesurer(3)           -- images par seconde pendant 3 s
local RunService = game:GetService("RunService")
local M = {}
local arme, effet, modules
local horloge, arret, marche = 0, nil, false
local cadence, prochain = nil, 0
local cible = nil
local vue = nil

local function emetteurs(f)
	for _, racine in { arme, workspace:FindFirstChild("Bonbonne_Effets") } do
		for _, d in racine:GetDescendants() do
			if d:IsA("ParticleEmitter") then
				f(d)
			end
		end
	end
end
local function vitesse(v)
	emetteurs(function(e)
		e.TimeScale = v
	end)
end

function M.preparer(code, options, auto)
	if effet then
		effet:detruire()
		effet = nil
	end
	modules = modules or script.Parent
	arme = workspace.Vitrine:FindFirstChild(code)
	options = options or {}
	options.manuel = not auto
	effet = require(modules[code]).creer(arme, options)
	M.effet = effet
	marche, arret, cadence = false, nil, nil
	return effet
end

function M.camera(depuis, vers, champ)
	vue = { CFrame.lookAt(depuis, vers), champ or 45 }
end
-- Les scripts du joueur reprennent la caméra : on la repose après eux, et on cache la copie tenue en main (client seulement).
RunService:BindToRenderStep("VueEssai", Enum.RenderPriority.Last.Value, function()
	local c = workspace.CurrentCamera
	if not vue or not c then
		return
	end
	c.CameraType = Enum.CameraType.Scriptable
	c.CFrame, c.FieldOfView = vue[1], vue[2]
	for _, x in c:GetChildren() do
		if x:IsA("Model") then
			x.Parent = nil
		end
	end
end)

function M.cible(p)
	cible = p
end
local function tirer()
	if cible then
		effet:tirer(cible)
	else
		effet:tirer()
	end
end

-- t depuis l'appel de tirer ; attend que ce soit figé.
function M.figer(t, garder)
	cadence = nil
	vitesse(1)
	if not garder then
		effet:arreter()
	end
	effet:repos()
	horloge, arret, marche = 0, t, true
	tirer()
	while marche do
		RunService.RenderStepped:Wait()
	end
	return horloge
end
function M.repos()
	cadence = nil
	vitesse(1)
	effet:arreter()
	effet:repos()
	arret, marche = nil, true
end
function M.vivre()
	vitesse(1)
	arret, marche = nil, true
end
function M.tirs(ecart)
	M.vivre()
	cadence, prochain = ecart, 0
end
function M.stop()
	cadence, marche = nil, false
end

RunService.PreSimulation:Connect(function(dt)
	if not marche or not effet then
		return
	end
	horloge += dt
	if cadence then
		prochain -= dt
		if prochain <= 0 then
			prochain += cadence
			tirer()
		end
	end
	effet:avancer(dt)
	if arret and horloge >= arret then
		marche = false
		vitesse(0)
	end
end)

local function liaison(nom)
	for _, j in arme:GetDescendants() do
		if j:IsA("Motor6D") and j.Part1 and j.Part1.Name == nom then
			return j
		end
	end
	return nil
end
function M.quart(nom, axe, degres)
	local j = liaison(nom)
	if not j then
		return "absente : " .. nom
	end
	j.Transform = CFrame.fromAxisAngle(axe.Unit, math.rad(degres or 90))
	return nom
end
function M.droit()
	for _, j in arme:GetDescendants() do
		if j:IsA("Motor6D") then
			j.Transform = CFrame.identity
		end
	end
end

function M.mesurer(duree)
	local n, pire, debut = 0, 0, os.clock()
	while os.clock() - debut < duree do
		local dt = RunService.RenderStepped:Wait()
		n += 1
		pire = math.max(pire, dt)
	end
	return { ips = math.round(n / (os.clock() - debut) * 10) / 10, pire_ms = math.round(pire * 10000) / 10 }
end

return M
