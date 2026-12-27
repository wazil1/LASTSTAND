--!strict
-- Reglages de lumiere de 52C-catenaire, sur le modele de Reglages.luau (gain, couleurs Neon). A appliquer APRES Montage.monter.
--   require(game.ServerStorage.Import["Reglages-52C-catenaire"]).appliquer(modele, manifeste)
-- Aucune lampe ici : le module d'effets electriques pose les siennes, elles compteraient deux fois.
local R = {
	gain = 0.45, -- multiplie la force emissive de la fiche
	couleurs = {
		Fonds = { 51, 60, 85 }, -- bleu nuit. Regle a l'ecran : le Neon creuse les sombres et sature, 60 sort vers 40, 85 vers 100
		Voyants = { 128, 68, 64 }, -- temoin rouge
		Vitres = { 110, 117, 120 }, -- vitre claire de la cabine
		Verre_D1 = { 56, 53, 50 }, -- fusible grille, brun fume
		Verre_G1 = { 56, 53, 50 },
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