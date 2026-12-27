--!strict
-- Reglages de lumiere de 57B-chalumeau-amelioree, face aux images validees. A appliquer APRES Montage.monter.
--   require(game.ServerStorage.Import["Reglages-57B-chalumeau-amelioree"]).appliquer(modele, manifeste)
-- gain : par atlas, multiplie la force compensee (defaut = 1). teinte : multiplie EmissiveTint. couleurs : pieces Neon (RVB). lueurs : lampes sur un point d'attache.
local R = {
	gain = { feu = 0.45, volets = 0.45 }, -- depart : meme gain que le Gyroscope
	teinte = {},
	couleurs = {},
	lueurs = {}, -- volets fermes : aucune lampe dans la scene d'origine
}

local M = { reglage = R }

function M.appliquer(modele: Model, manifeste: any)
	for _, x in modele:GetDescendants() do
		if x:IsA("SurfaceAppearance") and x.Parent then
			local p = manifeste.pieces[x.Parent.Name]
			local e = p and manifeste.atlas[p.atlas] and manifeste.atlas[p.atlas].emission
			if e then
				local t, k = e.teinteCompensee, (R.teinte :: any)[p.atlas] or { 1, 1, 1 }
				x.EmissiveStrength = e.forceCompensee * ((R.gain :: any)[p.atlas] or 1)
				x.EmissiveTint = Color3.new(math.min(t[1] * k[1], 1), math.min(t[2] * k[2], 1), math.min(t[3] * k[3], 1))
			end
		elseif x:IsA("MeshPart") and (R.couleurs :: any)[x.Name] then
			local c = (R.couleurs :: any)[x.Name]
			x.Color = Color3.fromRGB(c[1], c[2], c[3])
		end
	end
	local racine = modele.PrimaryPart :: BasePart
	for _, l in R.lueurs :: { any } do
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
end

return M