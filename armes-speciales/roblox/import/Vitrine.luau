--!strict
-- Meme studio photo pour toutes les armes (regle sur le Gyroscope, face aux images validees).
--   local cam = require(Import.Vitrine).montrer("58A-gyroscope", "droite", 47.75)   -- cote : droite, gauche ou joueur ; focale Blender
-- Puis screen_capture. Attendre 1 a 2 s apres un changement de cote : les ombres se mettent a jour en retard.
-- Camera Blender vers Roblox (c = centre de l'arme) : X = -(y - cy), Y = z - cz + 100, Z = -(x - cx).
local P0 = Vector3.new(0, 100, 0)
local LAMPES = {
	Cle = { Vector3.new(5, 5.5, 3), 4, Color3.new(1, 0.93, 0.85), 70 },
	Contre = { Vector3.new(-4, 3.6, -1), 4, Color3.new(0.7, 0.88, 1), 110 },
	Bas = { Vector3.new(1.5, -1.5, -6), 1.4, Color3.new(0.7, 0.88, 1), 70 },
	Face = { Vector3.new(7, -1, 0), 0.9, Color3.new(0.9, 0.95, 1), 90 },
}

local M = {}

local function piece(parent: Instance, nom: string, cf: CFrame, taille: Vector3): Part
	local p = Instance.new("Part")
	p.Name = nom
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CastShadow = false
	p.Size = taille
	p.CFrame = cf
	p.Parent = parent
	return p
end

function M.ranger()
	local v = workspace:FindFirstChild("Vitrine")
	if v then
		v:Destroy()
	end
end

function M.montrer(code: string, cote: string, focale: number?): Model
	local L = game:GetService("Lighting")
	L.LightingStyle = Enum.LightingStyle.Realistic
	L.ClockTime = 0
	L.Brightness = 0
	L.Ambient = Color3.fromRGB(44, 50, 56)
	L.OutdoorAmbient = L.Ambient
	L.EnvironmentDiffuseScale = 0.3
	L.EnvironmentSpecularScale = 1
	if not L:FindFirstChild("CielStudio") then
		local ciel = Instance.new("Sky")
		ciel.Name = "CielStudio"
		ciel.CelestialBodiesShown = false
		ciel.StarCount = 0
		ciel.Parent = L
	end
	M.ranger()
	local s = if cote == "droite" then 1 else -1
	local v = Instance.new("Folder")
	v.Name = "Vitrine"
	local arme = (game:GetService("ServerStorage") :: any).Armes[code]:Clone() :: Model
	arme:PivotTo(CFrame.new(P0))
	arme.Parent = v
	local fond = piece(v, "Fond", CFrame.new(P0 - Vector3.new(22 * s, 0, 0)), Vector3.new(0.2, 300, 500))
	fond.Material = Enum.Material.Neon
	fond.Color = Color3.fromRGB(40, 50, 56)
	for nom, l in LAMPES do
		local d = l[1] :: Vector3
		local p = piece(v, nom, CFrame.lookAt(P0 + Vector3.new(d.X * s, d.Y, d.Z), P0), Vector3.one * 0.2)
		p.Transparency = 1
		local e = Instance.new("SpotLight")
		e.Face = Enum.NormalId.Front
		e.Range = 40
		e.Shadows = true
		e.Brightness = l[2] :: number
		e.Color = l[3] :: Color3
		e.Angle = l[4] :: number
		e.Parent = p
	end
	v.Parent = workspace
	local cam = workspace.CurrentCamera
	if focale then
		cam.FieldOfView = math.deg(2 * math.atan(18 / focale * cam.ViewportSize.Y / cam.ViewportSize.X))
	end
	return arme
end

return M
