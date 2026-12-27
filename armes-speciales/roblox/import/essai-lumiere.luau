--!strict
-- Banc d'essai de la lumiere (emission). A coller dans la barre de commande d'une place de test VIDE. N'envoie rien : images et forme sont fabriquees en memoire.
-- Questions posees :
--   A : la lumiere est-elle bien multipliee par la couleur ? meme force partout, la couleur s'assombrit vers le bas : chaque ligne doit baisser.
--   B : la compensation marche-t-elle ? force / couleur : dans une colonne, toutes les lignes doivent avoir le meme eclat.
--   C : que devient la lumiere avec AlphaMode Transparency ? alpha 1, 0,5 et 0,1, avec Transparency 0 puis 0,02.
--   D : la teinte est-elle lue en sRVB ? la case du milieu doit ressembler a celle de droite si oui, a celle de gauche si non.
-- Lancer avec ACTION = "nettoyer" pour tout enlever et rendre l'eclairage et la camera d'avant.
local ACTION: string = "construire"

local AssetService = game:GetService("AssetService")
local Lighting = game:GetService("Lighting")
local NOM, PAS, COTE = "LS_EssaiLumiere", 2.2, 2
local FORCES = { 0, 0.25, 0.5, 1, 2, 4, 8 }
local REGLAGES = { "ClockTime", "Brightness", "Ambient", "OutdoorAmbient", "EnvironmentDiffuseScale", "EnvironmentSpecularScale", "ExposureCompensation" }
local NUIT: { [string]: any } = { ClockTime = 0, Brightness = 0, Ambient = Color3.new(), OutdoorAmbient = Color3.new(), EnvironmentDiffuseScale = 0, EnvironmentSpecularScale = 0, ExposureCompensation = 0 }

local function nettoyer()
	local vieux = workspace:FindFirstChild(NOM)
	if not vieux then
		return
	end
	for _, k in REGLAGES do
		local v = vieux:GetAttribute(k)
		if v ~= nil then
			(Lighting :: any)[k] = v
		end
	end
	local cam, avant = workspace.CurrentCamera, vieux:GetAttribute("Camera")
	if cam and typeof(avant) == "CFrame" then
		cam.CFrame = avant
	end
	vieux:Destroy()
end

nettoyer()
if ACTION == "nettoyer" then
	print("[essai-lumiere] banc enleve, eclairage rendu")
	return
end

local dossier = Instance.new("Folder")
dossier.Name = NOM
for _, k in REGLAGES do
	dossier:SetAttribute(k, (Lighting :: any)[k])
end
local camera = workspace.CurrentCamera
if camera then
	dossier:SetAttribute("Camera", camera.CFrame)
end
dossier.Parent = workspace
for k, v in NUIT do
	(Lighting :: any)[k] = v
end

local function srgb(x: number): number
	x = math.clamp(x, 0, 1)
	return if x <= 0.0031308 then 12.92 * x else 1.055 * x ^ (1 / 2.4) - 0.055
end

-- image unie, 16 x 16 ; valeurs de 0 a 1 telles qu'ecrites dans le fichier
local function image(r: number, g: number, b: number, a: number): Content
	local im = AssetService:CreateEditableImage({ Size = Vector2.new(16, 16) })
	assert(im, "memoire des images modifiables pleine")
	local octets = buffer.create(16 * 16 * 4)
	for i = 0, 255 do
		buffer.writeu8(octets, i * 4, math.round(r * 255))
		buffer.writeu8(octets, i * 4 + 1, math.round(g * 255))
		buffer.writeu8(octets, i * 4 + 2, math.round(b * 255))
		buffer.writeu8(octets, i * 4 + 3, math.round(a * 255))
	end
	im:WritePixelsBuffer(Vector2.zero, Vector2.new(16, 16), octets)
	return Content.fromObject(im)
end

local mesh = AssetService:CreateEditableMesh()
assert(mesh, "memoire des formes modifiables pleine")
do
	local h = COTE / 2
	local coins = { Vector3.new(-h, -h, 0), Vector3.new(h, -h, 0), Vector3.new(h, h, 0), Vector3.new(-h, h, 0) }
	local uv = { Vector2.new(0, 1), Vector2.new(1, 1), Vector2.new(1, 0), Vector2.new(0, 0) }
	local V, U = {}, {}
	for i, c in coins do
		V[i] = mesh:AddVertex(c)
		U[i] = mesh:AddUV(uv[i])
	end
	for _, t in { { 1, 2, 3 }, { 1, 3, 4 } } do
		local f = mesh:AddTriangle(V[t[1]], V[t[2]], V[t[3]])
		mesh:SetFaceUVs(f, { U[t[1]], U[t[2]], U[t[3]] })
	end
end
local forme = Content.fromObject(mesh)
local blanc, mat, noir = image(1, 1, 1, 1), image(1, 1, 1, 1), image(0, 0, 0, 1)

local function texte(t: string, x: number, y: number, largeur: number)
	local p = Instance.new("Part")
	p.Name = "Texte"
	p.Anchored = true
	p.CanCollide = false
	p.Size = Vector3.new(largeur, 0.8, 0.05)
	p.Position = Vector3.new(x, y, 500)
	p.Color = Color3.new()
	local s = Instance.new("SurfaceGui")
	s.Face = Enum.NormalId.Back
	s.LightInfluence = 0
	s.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	s.PixelsPerStud = 50
	s.Parent = p
	local l = Instance.new("TextLabel")
	l.Size = UDim2.fromScale(1, 1)
	l.BackgroundTransparency = 1
	l.TextColor3 = Color3.new(0.6, 0.6, 0.6)
	l.TextScaled = true
	l.Text = t
	l.Parent = s
	p.Parent = dossier
end

type Case = { couleur: { number }, alpha: number?, force: number, teinte: Color3?, transparence: number?, fondu: boolean? }
local function case(nom: string, x: number, y: number, c: Case)
	local p = AssetService:CreateMeshPartAsync(forme, { CollisionFidelity = Enum.CollisionFidelity.Box })
	p.Name = nom
	p.Anchored = true
	p.CanCollide = false
	p.CastShadow = false
	p.DoubleSided = true
	p.Position = Vector3.new(x, y, 500)
	p.Transparency = c.transparence or 0
	local k = c.couleur
	local sa = AssetService:CreateSurfaceAppearanceAsync({
		ColorMap = image(srgb(k[1]), srgb(k[2]), srgb(k[3]), c.alpha or 1),
		RoughnessMap = mat,
		MetalnessMap = noir,
		EmissiveMask = blanc,
	})
	sa.AlphaMode = if c.fondu then Enum.AlphaMode.Transparency else Enum.AlphaMode.Overlay
	sa.EmissiveStrength = c.force
	sa.EmissiveTint = c.teinte or Color3.new(1, 1, 1)
	sa.Parent = p
	p.Parent = dossier
end

local COULEURS = { 1, 0.5, 0.2, 0.05, 0.01 } -- en lineaire ; les fissures du Gyroscope sont vers 0,05
local y = 0
texte("A : meme force", -PAS * 3, y + PAS, 6)
for i, f in FORCES do
	texte(tostring(f), (i - 1) * PAS, y + PAS * 0.75, 1.8)
end
for _, k in COULEURS do
	texte("couleur " .. k, -PAS * 1.6, y, 3.6)
	for i, f in FORCES do
		case(`A_couleur{k}_force{f}`, (i - 1) * PAS, y, { couleur = { k, k, k }, force = f })
	end
	y -= PAS
end

-- B : a droite de A, force divisee par la couleur
local dx, yb = (#FORCES + 3) * PAS, 0
texte("B : force / couleur", dx - PAS * 2.4, yb + PAS, 6)
for i, f in FORCES do
	texte(tostring(f), dx + (i - 1) * PAS, yb + PAS * 0.75, 1.8)
end
for _, k in COULEURS do
	for i, f in FORCES do
		case(`B_couleur{k}_eclat{f}`, dx + (i - 1) * PAS, yb, { couleur = { k, k, k }, force = f / k })
	end
	yb -= PAS
end

-- C : transparence
y -= PAS
texte("C : Transparency 0 a gauche, 0,02 a droite", PAS * 2.5, y + PAS * 0.8, 14)
for _, a in { 1, 0.5, 0.1 } do
	texte("alpha " .. a, -PAS * 1.6, y, 3.6)
	for i, f in { 0, 1, 4 } do
		case(`C_alpha{a}_force{f}_net`, (i - 1) * PAS, y, { couleur = { 0.26, 0.08, 1 }, alpha = a, force = f, fondu = true, transparence = 0 })
		case(`C_alpha{a}_force{f}_doux`, (i + 3) * PAS, y, { couleur = { 0.26, 0.08, 1 }, alpha = a, force = f, fondu = true, transparence = 0.02 })
	end
	y -= PAS
end

-- D : teinte 50 % entre force 0,5 et force 0,214 ; puis Neon et Neon noir comme reperes
texte("D : force 0,5 | teinte 128 | force 0,214 | Neon blanc | Neon noir", dx + PAS * 2.5, yb - PAS * 0.2, 16)
yb -= PAS
case("D_force0.5", dx, yb, { couleur = { 1, 1, 1 }, force = 0.5 })
case("D_teinte128", dx + PAS, yb, { couleur = { 1, 1, 1 }, force = 1, teinte = Color3.fromRGB(128, 128, 128) })
case("D_force0.214", dx + PAS * 2, yb, { couleur = { 1, 1, 1 }, force = 0.214 })
for i, c in { Color3.new(1, 1, 1), Color3.new() } do
	local n = Instance.new("Part")
	n.Name = if i == 1 then "D_NeonBlanc" else "D_NeonNoir"
	n.Anchored = true
	n.CanCollide = false
	n.Material = Enum.Material.Neon
	n.Color = c
	n.Size = Vector3.new(COTE, COTE, 0.05)
	n.Position = Vector3.new(dx + PAS * (2 + i), yb, 500)
	n.Parent = dossier
end

if camera then
	local milieu = Vector3.new(PAS * 6, -PAS * 3.6, 500)
	camera.CFrame = CFrame.lookAt(milieu + Vector3.new(0, 0, 38), milieu)
end
print("[essai-lumiere] banc pose dans workspace." .. NOM .. ". Prendre une capture, puis relancer avec ACTION = \"nettoyer\".")
