--!strict
-- Reglages de lumiere de l'Azote (54C), a l'oeil face aux images validees.
local R: Tables = {
	GAINS = { Azote_Canon = 1.2, Azote_Reservoir = 1, Glace = 3, Canon = 0.45 },
	EMISSIONS = {}, TEINTES = {}, COULEURS = {}, TRANSPARENCES = {}, DEUX_FACES = {}, LUEURS = {},
}
type Lueur = { attache: string, couleur: { number }, force: number, portee: number }
type Tables = { GAINS: { [string]: number }, EMISSIONS: { [string]: { number } }, TEINTES: { [string]: { number } }, COULEURS: { [string]: { number } }, TRANSPARENCES: { [string]: number }, DEUX_FACES: { [string]: boolean }, LUEURS: { Lueur } }
-- A appliquer APRES Montage.monter : require(game.ServerStorage.Import["Reglages-<code>"]).appliquer(modele, manifeste)
-- GAINS : multiplie la force emissive de la fiche. EMISSIONS : couleur de l'emission. TEINTES : multiplie l'image de couleur.
-- COULEURS, TRANSPARENCES, DEUX_FACES : proprietes de la piece. LUEURS : lampes posees sur un point d'attache.

local M = { R = R }

local function rvb(c: { number }): Color3
	return Color3.fromRGB(c[1], c[2], c[3])
end

function M.appliquer(modele: Model, manifeste: any)
	for _, x in modele:GetDescendants() do
		if x:IsA("SurfaceAppearance") and x.Parent then
			local n = x.Parent.Name
			local p = manifeste.pieces[n]
			local e = p and manifeste.atlas[p.atlas] and manifeste.atlas[p.atlas].emission
			if e then
				x.EmissiveStrength = e.forceCompensee * (R.GAINS[n] or 1)
			end
			if R.EMISSIONS[n] then
				x.EmissiveTint = rvb(R.EMISSIONS[n])
			end
			if R.TEINTES[n] then
				x.Color = rvb(R.TEINTES[n])
			end
		elseif x:IsA("MeshPart") then
			if R.COULEURS[x.Name] then
				x.Color = rvb(R.COULEURS[x.Name])
			end
			if R.TRANSPARENCES[x.Name] then
				x.Transparency = R.TRANSPARENCES[x.Name]
			end
			if R.DEUX_FACES[x.Name] then
				x.DoubleSided = true
			end
		end
	end
	local racine = modele.PrimaryPart :: BasePart
	for _, l in R.LUEURS do
		for _, a in racine:GetChildren() do -- un Motor6D peut porter le meme nom que le point d'attache
			if a:IsA("Attachment") and a.Name == l.attache then
				local p = (a:FindFirstChild("Lueur") or Instance.new("PointLight")) :: PointLight
				p.Name = "Lueur"
				p.Color = rvb(l.couleur)
				p.Brightness = l.force
				p.Range = l.portee * racine.Size.X / 0.2
				p.Shadows = true
				p.Parent = a
			end
		end
	end
end

return M