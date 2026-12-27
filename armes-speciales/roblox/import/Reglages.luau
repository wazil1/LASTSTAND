--!strict
-- Reglages de lumiere trouves a l'oeil dans Studio, face aux images validees. A appliquer APRES Montage.monter.
--   require(game.ServerStorage.Import.Reglages).appliquer(modele, manifeste)
-- gain : multiplie la force emissive compensee. teinte : multiplie la teinte. couleurs : pieces Neon (RVB). lueurs : lampes posees sur un point d'attache.
type Lueur = { attache: string, couleur: { number }, force: number, portee: number, ombres: boolean }
type Reglage = { gain: number, teinte: { number }, couleurs: { [string]: { number } }, lueurs: { Lueur } }

local R: { [string]: Reglage } = {
	["58A-gyroscope"] = {
		gain = 0.45, -- a 1, le disque et les courants saturent en blanc
		teinte = { 0.7, 1, 1 }, -- sinon le violet tire vers le rose
		couleurs = { Halo = { 154, 120, 214 }, Voyants = { 230, 66, 46 } }, -- le Neon change les couleurs : celles d'origine sortent blanche et rouge pur
		lueurs = { { attache = "TrouNoir", couleur = { 161, 97, 255 }, force = 2.6, portee = 3, ombres = true } }, -- lampe de gyro.py
	},
}

local M = { liste = R }

function M.appliquer(modele: Model, manifeste: any): boolean
	local r = R[manifeste.arme]
	if not r then
		return false
	end
	for _, x in modele:GetDescendants() do
		if x:IsA("SurfaceAppearance") and x.Parent then
			local p = manifeste.pieces[x.Parent.Name]
			local e = p and manifeste.atlas[p.atlas] and manifeste.atlas[p.atlas].emission
			if e then
				local t = e.teinteCompensee
				x.EmissiveStrength = e.forceCompensee * r.gain
				x.EmissiveTint = Color3.new(math.min(t[1] * r.teinte[1], 1), math.min(t[2] * r.teinte[2], 1), math.min(t[3] * r.teinte[3], 1))
			end
		elseif x:IsA("MeshPart") and r.couleurs[x.Name] then
			local c = r.couleurs[x.Name]
			x.Color = Color3.fromRGB(c[1], c[2], c[3])
		end
	end
	local racine = modele.PrimaryPart :: BasePart
	for _, l in r.lueurs do
		local a = racine:FindFirstChild(l.attache)
		if a and a:IsA("Attachment") then
			local p = (a:FindFirstChild("Lueur") or Instance.new("PointLight")) :: PointLight
			p.Name = "Lueur"
			p.Color = Color3.fromRGB(l.couleur[1], l.couleur[2], l.couleur[3])
			p.Brightness = l.force
			p.Range = l.portee * racine.Size.X / 0.2
			p.Shadows = l.ombres
			p.Parent = a
		end
	end
	return true
end

return M
