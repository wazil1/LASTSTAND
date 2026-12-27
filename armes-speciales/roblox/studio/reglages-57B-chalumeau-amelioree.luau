--!strict
-- Reglages de lumiere de 57B-chalumeau-amelioree, face aux images validees. A appliquer APRES Montage.monter.
--   require(game.ServerStorage.Import["Reglages-57B-chalumeau-amelioree"]).appliquer(modele, manifeste)
-- gain : par atlas, multiplie la force compensee (defaut = 1). teinte : multiplie EmissiveTint. couleurs : pieces Neon (RVB). lueurs : lampes sur un point d'attache.
local R = {
	gain = { feu = 0.38, volets = 2 }, -- regle a l'ecran
	teinte = { feu = { 1, 0.62, 1 }, volets = { 1, 0.45, 0.25 } }, -- feu moins jaune, interieur des volets moins rose
	couleurs = {},
	filtre = { coque = { 0.64, 0.67, 0.68 }, volets = { 0.64, 0.67, 0.68 } }, -- SurfaceAppearance.Color : metal moins clair, mesure face aux images
	-- lueur du foyer a l'interieur : la coque lui tourne le dos, portee courte pour ne pas colorer le pontet. Le module d'effets n'a de lampe que pendant la flamme.
	lueurs = {
		{ attache = "LueurFoyer", position = { 0, 0.2755, -1.9 }, couleur = { 255, 110, 40 }, force = 7, portee = 1.55, ombres = false }, -- bouche, bords vus de l'avant
		{ attache = "LueurFoyer2", position = { 0, 0.42, -1.1 }, couleur = { 255, 110, 40 }, force = 7, portee = 1.45, ombres = false }, -- bords vus de l'arriere
	},
}

local M = { reglage = R }

function M.appliquer(modele: Model, manifeste: any)
	for _, x in modele:GetDescendants() do
		if x:IsA("SurfaceAppearance") and x.Parent then
			local p = manifeste.pieces[x.Parent.Name]
			local q = p and (R.filtre :: any)[p.atlas]
			if q then
				x.Color = Color3.new(q[1], q[2], q[3])
			end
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
		if not a and l.position then -- point a nous, absent du manifeste
			local s = racine.Size.X / 0.2
			local n = Instance.new("Attachment")
			n.Name = l.attache
			n.Position = Vector3.new(l.position[1], l.position[2], l.position[3]) * s
			n.Parent = racine
			a = n
		end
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