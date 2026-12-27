--!strict
-- Reglages de lumiere de 55C-bonbonne, face aux images validees. A appliquer APRES Montage.monter.
--   require(game.ServerStorage.Import["Reglages-55C-bonbonne"]).appliquer(modele, manifeste)
-- gain : par atlas, multiplie la force compensee. filtre : par atlas, SurfaceAppearance.Color (multiplie la couleur peinte).
-- Aucune lampe ici : le module d'effets pose les siennes.
local R = {
	gain = { contenu = 0.12, fond = 0.6, gueule = 0.35, machoire = 0.5, chargeur = 0.6, tube = 0.5 },
	-- Dans l'image, le venin assombrit et verdit ce qu'il y a dans le bocal. Roblox ne le fait pas : sans filtre, la petite vipere sort blanche.
	filtre = { contenu = { 0.56, 0.55, 0.47 }, fond = { 0.7, 0.67, 0.22 }, chargeur = { 0.76, 0.75, 0.77 } },
}

local M = { reglage = R }

function M.appliquer(modele: Model, manifeste: any): number
	local n = 0
	for _, x in modele:GetDescendants() do
		if x:IsA("SurfaceAppearance") and x.Parent then
			local p = manifeste.pieces[x.Parent.Name]
			local e = p and manifeste.atlas[p.atlas] and manifeste.atlas[p.atlas].emission
			if e then
				local t = e.teinteCompensee
				x.EmissiveStrength = e.forceCompensee * ((R.gain :: any)[p.atlas] or 1)
				x.EmissiveTint = Color3.new(math.min(t[1], 1), math.min(t[2], 1), math.min(t[3], 1))
				n += 1
			end
			local f = p and (R.filtre :: any)[p.atlas]
			if f then
				x.Color = Color3.new(f[1], f[2], f[3])
			end
		end
	end
	return n
end

return M
