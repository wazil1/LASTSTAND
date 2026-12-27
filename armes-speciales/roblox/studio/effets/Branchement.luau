--!strict
-- Place de test : relie chaque arme à son module d'effets. À ranger dans le même dossier que les modules.
--   local B = require(EFFETS.Branchement)
--   local effet = B.prendre(arme, idees)        -- après ScaleTo, la réduction des lampes et Parent ; nil : arme pas prête
--   effet.appuyer(point, normale)  effet.lacher()  effet.recharger()  effet.detruire()
-- Repos : lueurs de l'arme. Tir et idées : PROPOSITIONS, pas validées par l'utilisateur.

type Reglage = {
	prete: boolean, -- true quand l'arme a passé son tour dans Studio
	choisi: boolean?, -- true : l'utilisateur a choisi le tir avec toutes les idées, allumé d'office
	module: string?, -- sans valeur : le nom de l'arme
	reglages: { [string]: any }?, -- réglages propres à l'arme, avec ou sans idées
	idees: { [string]: boolean }, -- toutes les idées, allumées ensemble (touche G)
	cadence: number, -- secondes entre deux tirs, choisies pour la démonstration
	continu: boolean?, -- la flamme dure tant que le bouton est tenu
	vise: boolean?, -- tirer() reçoit le point touché
	coups: number?, -- chargeur de démonstration, pour les idées liées aux munitions
}
local GYROSCOPE = { anneaux = true, disque = true, courant = true, bagues = true, detente = true, charge = true, bille = true }
local CHALUMEAU = { tourbillon = true, ouies = true, detente = true }

local ARMES: { [string]: Reglage } = {
	["52A-patin"] = {
		prete = true, choisi = true, cadence = 1, vise = true,
		idees = { bobinesEnChaine = true, hublotsEteints = true, pompe = true, rechargement = true },
	},
	["52C-catenaire"] = {
		prete = true, choisi = true, cadence = 0.5, vise = true, coups = 6,
		idees = { dynamosEmballees = true, sauts = true, fusiblesEteints = true, rechargement = true },
	},
	["54B-croc"] = {
		prete = true, choisi = true, cadence = 0.4,
		idees = { vapeur = true, tambour = true, volants = true, chiens = true, detentes = true },
	},
	["54C-azote"] = {
		prete = true, choisi = true, cadence = 0.3, coups = 12,
		idees = { vapeur = true, munitions = true, mecanique = true, detente = true },
	},
	["55C-bonbonne"] = {
		prete = true, choisi = true, cadence = 0.5, vise = true, coups = 16,
		idees = {
			pulsation = true, gouttes = true, souffle = true, fleches = true, chargeur = true,
			brume = true, vol = true, eclats = true, flaque = true, machoire = true,
		},
	},
	["57B-chalumeau"] = { prete = true, choisi = true, cadence = 0, continu = true, idees = CHALUMEAU },
	["57B-chalumeau-amelioree"] = { prete = true, choisi = true, cadence = 0, continu = true, module = "57B-chalumeau", idees = CHALUMEAU },
	["58A-gyroscope"] = { prete = true, choisi = true, cadence = 0.4, idees = GYROSCOPE },
	["58A-gyroscope-amelioree"] = { prete = true, choisi = true, cadence = 0.4, module = "58A-gyroscope", reglages = { forceTube = 0.4, forceLampesTrou = 0.6 }, idees = GYROSCOPE },
}

local M = { ARMES = ARMES }

-- Ce que l'arme fait en plus autour de tirer() : gestes et munitions que le vrai jeu donnera plus tard.
local function apresTir(code: string, e: any, reste: number, coups: number, vivant: () -> boolean): ()
	if code == "52A-patin" then
		task.delay(0.45, function() -- coup de pompe : étincelles, les hublots se rallument
			if vivant() then
				e:pomper()
			end
		end)
	elseif code == "52C-catenaire" or code == "54C-azote" then
		e:munitions(reste / coups)
	end
end
local function recharger(code: string, e: any): ()
	if code == "52A-patin" or code == "52C-catenaire" or code == "55C-bonbonne" then
		e:recharger()
	elseif code == "54C-azote" then
		e:munitions(1)
	end
end

-- Faux ennemis derrière le point touché, pour montrer l'éclair qui saute (Caténaire).
local function suivants(point: Vector3): { Vector3 }
	local r: { Vector3 } = {}
	for i = 1, 4 do
		r[i] = point + Vector3.new(if i % 2 == 1 then 2.5 else -2.5, 0.6, 0) * i * 0.7
	end
	return r
end

-- `reglages` : options du module en plus (densite, qualite, manuel). `force` : prend aussi une arme pas prête.
function M.prendre(arme: Model, idees: boolean, reglages: { [string]: any }?, force: boolean?)
	local r = ARMES[arme.Name]
	if r == nil or not (r.prete or force) then
		return nil
	end
	local code = r.module or arme.Name
	local options: { [string]: any } = table.clone(r.reglages or {})
	for nom, valeur in reglages or {} do
		options[nom] = valeur
	end
	if idees then
		for nom, oui in r.idees do
			options[nom] = oui
		end
	end
	local e = (require :: any)(script.Parent:FindFirstChild(code)).creer(arme, options)
	e:repos()

	local vivant = true
	local coups = r.coups or 0
	local reste = coups
	local dernier = -math.huge
	local poignee = { effet = e }

	function poignee.recharger(): ()
		if vivant then
			reste = coups
			recharger(code, e)
		end
	end
	-- point, normale : ce que vise le joueur ; nil dans le vide.
	function poignee.appuyer(point: Vector3?, normale: Vector3?): ()
		if not vivant or os.clock() - dernier < r.cadence then
			return
		end
		dernier = os.clock()
		if coups > 0 and reste <= 0 then
			poignee.recharger() -- vide : ce clic recharge
			return
		end
		reste -= 1
		if code == "52C-catenaire" then
			e:tirer(point, if idees and point then suivants(point) else nil)
		elseif r.vise then
			e:tirer(point, normale)
		else
			e:tirer()
		end
		apresTir(code, e, reste, coups, function()
			return vivant
		end)
	end
	function poignee.lacher(): ()
		if vivant and r.continu then
			e:arreter()
		end
	end
	function poignee.detruire(): ()
		if vivant then
			vivant = false
			e:detruire()
		end
	end
	return poignee
end

-- Point visé au centre de l'écran : (point, normale), ou rien si le regard ne touche rien.
function M.viser(ignorer: { Instance }, portee: number?): (Vector3?, Vector3?)
	local c = workspace.CurrentCamera.CFrame
	local p = RaycastParams.new()
	p.FilterType = Enum.RaycastFilterType.Exclude
	p.FilterDescendantsInstances = ignorer
	local t = workspace:Raycast(c.Position, c.LookVector * (portee or 200), p)
	if t then
		return t.Position, t.Normal
	end
	return nil, nil
end

return M
