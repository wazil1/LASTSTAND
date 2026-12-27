-- Cameras Roblox des trois armes (arme au centre 0,100,0), recalculees par cameras.py depuis les cameras Blender. Reference = image de gauche de la planche.
-- cote : pour Vitrine.montrer. La vue joueur du Chalumeau n'a pas d'image validee : original-joueur-*.png, rendu par studio-gravite-feu.
local chalumeau = {
	droite = { cam = Vector3.new(14.924, 102.4576, -5.2222), vise = Vector3.new(-0.0713, 100.0584, -0.1838), focale = 83.93 },
	gauche = { cam = Vector3.new(-10.0285, 105.6593, 11.0181), vise = Vector3.new(-0.0713, 100.0584, -0.1838), focale = 77.22 },
	joueur = { cam = Vector3.new(-1.35, 101.7555, 4.98), vise = Vector3.new(-0.1, 99.9055, -2.52), focale = 26 },
}
return {
	["58A-gyroscope-amelioree"] = {
		droite = { cam = Vector3.new(14.5307, 102.9302, -6.0277), vise = Vector3.new(-0.1127, 100.2358, -0.1703), focale = 47.75 },
		gauche = { cam = Vector3.new(-14.5293, 102.9578, -6.0217), vise = Vector3.new(0.1142, 100.2634, -0.1643), focale = 48.34 },
		joueur = { cam = Vector3.new(-7.7778, 105.1984, 12.9998), vise = Vector3.new(0.0745, 99.3725, 0.3348), focale = 47.32 },
	},
	["57B-chalumeau"] = chalumeau,
	["57B-chalumeau-amelioree"] = chalumeau,
}
