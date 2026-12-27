--!strict
-- Reglages de lumiere de 52A-patin, sur le modele de Reglages.luau (gain, couleurs Neon). A appliquer APRES Montage.monter.
--   require(game.ServerStorage.Import["Reglages-52A-patin"]).appliquer(modele, manifeste)
-- Aucune lampe ici : le module d'effets electriques pose les siennes, elles compteraient deux fois.
local R = {
	gain = 0.45, -- multiplie la force emissive de la fiche
	couleurs = {
		Vapeur = { 104, 118, 142 }, -- ampoule de mercure. Regle a l'ecran : le Neon sature, un bleu franc y sort electrique
	} :: { [string]: { number } },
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
				x.EmissiveStrength = e.forceCompensee * R.gain
				x.EmissiveTint = Color3.new(math.min(t[1], 1), math.min(t[2], 1), math.min(t[3], 1))
				n += 1
			end
		elseif x:IsA("MeshPart") and R.couleurs[x.Name] then
			local c = R.couleurs[x.Name]
			x.Color = Color3.fromRGB(c[1], c[2], c[3])
			n += 1
		end
	end
	return n
end

return M