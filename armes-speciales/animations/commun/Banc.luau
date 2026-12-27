--!nonstrict
-- BANC D'ESSAI (code commun) : pose une arme animee devant la camera en mode EDITION, sans lancer la partie. Pour les planches.
--   local B = require(clone de AnimationsSpeciales).Banc   -- voir CONSIGNES.md, section « Faire une planche »
--   B.montrer("54B-croc", "mains", "A")                     -- arme et mains au repos
--   B.montrer("54B-croc", "recharge", "B", "recharger", 0.8) -- fige le geste a 0,8 s
--   B.ranger()                                              -- TOUJOURS a la fin : enleve tout et remet la camera
local Moteur = require(script.Parent:WaitForChild("Moteur"))
local Gants = require(script.Parent:WaitForChild("Gants"))
local B = {}
local LIEU = CFrame.new(0, 60, 0)
local NOM = "BANC_ANIMATIONS"

local function decor()
	local f = workspace:FindFirstChild(NOM)
	if f then
		return f
	end
	f = Instance.new("Folder")
	f.Name = NOM
	f.Archivable = false -- jamais sauve dans la place
	local function bloc(taille, cf, couleur, matiere)
		local p = Instance.new("Part")
		p.Anchored, p.CanCollide, p.CanQuery = true, false, false
		p.Size, p.CFrame, p.Color, p.Material = taille, LIEU * cf, couleur, matiere
		p.Parent = f
	end
	bloc(Vector3.new(80, 1, 80), CFrame.new(0, -5, -20), Color3.fromRGB(62, 68, 72), Enum.Material.Asphalt)
	bloc(Vector3.new(80, 14, 1), CFrame.new(0, 1, -34), Color3.fromRGB(128, 120, 104), Enum.Material.Concrete)
	bloc(Vector3.new(10, 5, 4), CFrame.new(-9, -2, -26), Color3.fromRGB(92, 98, 96), Enum.Material.Concrete)
	-- Place sombre (la fenetre « Test d'armes » est de nuit) : le banc apporte sa lumiere, enlevee par B.ranger().
	local ciel = game:GetService("Lighting")
	if ciel.Brightness < 1 or ciel.ClockTime < 6.5 or ciel.ClockTime > 17.5 then
		local function lampe(position, force, portee)
			local p = Instance.new("Part")
			p.Name = "Lampe"
			p.Anchored, p.CanCollide, p.CanQuery, p.Transparency = true, false, false, 1
			p.Size, p.CFrame = Vector3.new(0.2, 0.2, 0.2), LIEU * CFrame.new(position)
			local l = Instance.new("PointLight")
			l.Brightness, l.Range, l.Color, l.Shadows = force, portee, Color3.fromRGB(255, 244, 230), false
			l.Parent = p
			p.Parent = f
		end
		lampe(Vector3.new(4, 5, 3), 3, 40) -- principale, en haut a droite derriere l'oeil
		lampe(Vector3.new(-6, 1, 2), 1.4, 36) -- debouchage a gauche
		lampe(Vector3.new(0, 8, -22), 4, 60) -- decor du fond
	end
	f.Parent = workspace
	return f
end
function B.montrer(code, etape, variante, clip, t, etat)
	local f = decor()
	for _, x in f:GetChildren() do
		if x:IsA("Model") then
			x:Destroy()
		end
	end
	local cam = workspace.CurrentCamera
	if not f:GetAttribute("Champ") then
		f:SetAttribute("Champ", cam.FieldOfView)
		f:SetAttribute("Vue", cam.CFrame)
	end
	cam.CameraType = Enum.CameraType.Scriptable
	cam.FieldOfView = if etat and etat.vise == 1 then 51 else 64
	cam.CFrame = LIEU
	local g = Gants.creer(59)
	local m, erreur = Moteur.creer(code, { essai = { etape = etape, variante = variante }, gants = g })
	assert(m, erreur)
	for nom, v in etat or {} do
		m.etat[nom] = v
	end
	m.montrer(f)
	if clip then
		m.figer(clip, t or 0)
	end
	for _ = 1, if etat then 60 else 1 do -- les poses de course ou de visee arrivent en douceur
		m.maj(if etat then 1 / 60 else 0, LIEU)
	end
	B.mot = m
	return m
end
function B.aller(clip, t) -- meme arme, autre instant
	B.mot.figer(clip, t)
	B.mot.maj(0, LIEU)
end
-- Regarder l'arme d'ailleurs (controle des doigts) : position et cible par rapport a l'oeil du joueur.
function B.tourner(position, cible, champ)
	local cam = workspace.CurrentCamera
	cam.FieldOfView = champ or 40
	cam.CFrame = CFrame.lookAt((LIEU * CFrame.new(position)).Position, (LIEU * CFrame.new(cible)).Position)
end
function B.ranger()
	local f = workspace:FindFirstChild(NOM)
	if f then
		local cam = workspace.CurrentCamera
		cam.FieldOfView = f:GetAttribute("Champ") or 70
		cam.CFrame = f:GetAttribute("Vue") or cam.CFrame
		cam.CameraType = Enum.CameraType.Fixed
		f:Destroy()
	end
end
return B
