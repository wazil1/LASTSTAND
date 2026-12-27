-- ARMES SPECIALES (copie de travail, 27/12/2026). Module serveur appele par Survie.
-- Le client envoie : ArmeSpeciale:FireServer("prendre"|"ranger"|"tir"|"recharger", code, origine, direction).
-- Le serveur verifie (mission, joueur debout, arme en main, cadence, munitions, origine pres de la tete)
-- puis blesse les ennemis par les memes chemins que le jeu : Balistique.cast + ai.hit, ou f.hp comme les grenades.
-- TOUTES LES VALEURS DE REGLAGES SONT DES PROPOSITIONS : degats, portee, chargeur et recharge sont des choix de jeu
-- a valider par l'utilisateur. La reserve est illimitee pour l'essai. Tout joueur en mission peut prendre une arme.
local RS = game:GetService("ReplicatedStorage")
local CS = game:GetService("CollectionService")
local Players = game:GetService("Players")
local V = Vector3.new

-- MODE D'ESSAI (copie de travail seulement) : touche 9 = le joueur ne meurt plus, pour essayer les armes sans tomber
-- a la vague 1. A mettre a false avant toute version jouable.
local MODE_ESSAI = true

local REGLAGES = {
	-- genre "rayon" : un tir droit. zone = degats autour du point touche. sauts = ennemis voisins touches ensuite.
	["52A-patin"] = { genre = "rayon", degats = 120, portee = 220, cadence = 1, chargeur = 5, recharge = 2.4, zone = 8, partZone = 0.5 },
	["52C-catenaire"] = { genre = "rayon", degats = 80, portee = 200, cadence = 0.5, chargeur = 6, recharge = 2.2, sauts = 3, rayonSaut = 14, partSaut = 0.6 },
	["54B-croc"] = { genre = "rayon", degats = 160, portee = 120, cadence = 0.4, chargeur = 8, recharge = 2.6 },
	["54C-azote"] = { genre = "rayon", degats = 70, portee = 200, cadence = 0.3, chargeur = 12, recharge = 2, gel = 4 },
	["55C-bonbonne"] = { genre = "rayon", degats = 45, portee = 180, cadence = 0.5, chargeur = 16, recharge = 2.4, venin = 12, dureeVenin = 5 },
	["57B-chalumeau"] = { genre = "cone", degats = 14, portee = 30, angle = 18, cadence = 0.1, chargeur = 200, recharge = 3 },
	["57B-chalumeau-amelioree"] = { genre = "cone", degats = 22, portee = 38, angle = 20, cadence = 0.1, chargeur = 300, recharge = 3 },
	["58A-gyroscope"] = { genre = "rayon", degats = 90, portee = 250, cadence = 0.4, chargeur = 8, recharge = 2, zone = 10, partZone = 0.6 },
	["58A-gyroscope-amelioree"] = { genre = "rayon", degats = 140, portee = 250, cadence = 0.4, chargeur = 12, recharge = 2, zone = 16, partZone = 0.6 },
}

return function(ctx)
	local Balistique = require(script.Parent.Balistique)
	local remote = Instance.new("RemoteEvent")
	remote.Name = "ArmeSpeciale"
	remote.Parent = RS
	local etats = setmetatable({}, { __mode = "k" }) -- par joueur et par vie : arme en main, munitions, dernier tir

	local function etat(st)
		local e = etats[st]
		if not e then
			e = { reste = {}, dernier = 0, due = 0 }
			etats[st] = e
		end
		return e
	end
	local function publier(p, e)
		p:SetAttribute("ArmeSpecialeLS", e.code)
		p:SetAttribute("SpecialeTaille", if e.code then REGLAGES[e.code].chargeur else nil)
		p:SetAttribute("SpecialeChargeur", if e.code then e.reste[e.code] else nil)
		p:SetAttribute("SpecialeRecharge", if e.due > 0 then e.due else nil)
	end
	local enMain = {} -- [joueur] = etat de l'arme tenue
	local suivis = {}
	-- Range l'arme cote serveur. Marche aussi quand le joueur est mort ou que la mission est finie :
	-- sinon ArmeSpecialeLS restait pose et l'arme normale ne tirait plus apres la reapparition.
	local function lacher(p)
		local e = enMain[p]
		if e then
			e.code, e.due = nil, 0
		end
		enMain[p] = nil
		for _, nom in { "ArmeSpecialeLS", "SpecialeTaille", "SpecialeChargeur", "SpecialeRecharge" } do
			p:SetAttribute(nom, nil)
		end
	end
	local function suivre(p)
		if suivis[p] then
			return
		end
		suivis[p] = true
		p:GetAttributeChangedSignal("EtatVie"):Connect(function()
			if p:GetAttribute("EtatVie") ~= "Debout" then
				lacher(p)
			end
		end)
		p:GetAttributeChangedSignal("EnMission"):Connect(function()
			lacher(p)
		end)
	end

	-- Mode d'essai : vie tenue tres haute tant que l'interrupteur est allume.
	local sansMort, vieAvant = {}, setmetatable({}, { __mode = "k" })
	local function basculer(p)
		sansMort[p] = not sansMort[p] or nil
		p:SetAttribute("EssaiSansMortLS", sansMort[p])
		if not sansMort[p] then
			local h = p.Character and p.Character:FindFirstChildOfClass("Humanoid")
			if h and vieAvant[h] and h.Health > 0 then
				h.MaxHealth = vieAvant[h]
				h.Health = vieAvant[h]
				vieAvant[h] = nil
			end
		end
	end
	Players.PlayerRemoving:Connect(function(p)
		sansMort[p], enMain[p], suivis[p] = nil, nil, nil
	end)
	if MODE_ESSAI then
		task.spawn(function()
			while true do
				task.wait(0.2)
				for p in sansMort do
					local h = p.Character and p.Character:FindFirstChildOfClass("Humanoid")
					if h and h.Health > 0 then
						if not vieAvant[h] then
							vieAvant[h] = h.MaxHealth
							h.MaxHealth = 1e6
						end
						h.Health = 1e6
					end
				end
			end
		end)
	end

	local function ennemi(m, part)
		local modele = part
		while modele and not m.ai.foes[modele] do
			modele = modele.Parent
		end
		return modele and m.ai.foes[modele], modele
	end
	-- Marque visible sur la cible (gel, venin, feu) : attribut date + etiquette, dessine par le client ArmesSpeciales.
	local function marquer(modele, nom, duree)
		if modele and modele.Parent then
			modele:SetAttribute(nom, workspace:GetServerTimeNow() + duree)
			CS:AddTag(modele, "MarqueSpecialeLS")
		end
	end
	-- Degats directs, comme les grenades du jeu. Rend true si l'ennemi meurt.
	local function blesser(m, st, p, f, degats, dir)
		if f.dead or f.hp <= 0 then
			return nil
		end
		f.damageBy = f.damageBy or {}
		f.damageBy[p] = (f.damageBy[p] or 0) + math.min(degats, f.hp)
		f.hp -= degats
		f.threat, f.alert = p, workspace:GetServerTimeNow() + 3.5
		if f.hp <= 0 and m.ai.kill(f, dir) then
			ctx.creditKill(m, st, p, f, { life = st.life })
			return true
		end
		return false
	end
	local function touche(m, st, p, tue, tete)
		ctx.combat:FireClient(p, "hit", tue, workspace:GetServerTimeNow(), false, m.id, st.life, tete == true)
	end
	local function autour(m, st, p, point, rayon, degats, sauf, limite)
		local n = 0
		local points = {}
		for _, f in m.ai.foes do
			if f == sauf or f.air or f.dead or f.hp <= 0 then
				continue
			end
			local centre = f.at + V(0, 2, 0)
			local ecart = centre - point
			if ecart.Magnitude >= rayon or not m.clear(point, centre) then
				continue
			end
			local tue = blesser(m, st, p, f, math.ceil(degats * (1 - 0.5 * ecart.Magnitude / rayon)), if ecart.Magnitude > 0.01 then ecart.Unit else V(0, 1, 0))
			if tue ~= nil then
				touche(m, st, p, tue, false)
				n += 1
				table.insert(points, centre)
				if limite and n >= limite then
					break
				end
			end
		end
		if limite and #points > 0 then -- Catenaire : le client dessine les arcs vers les ennemis voisins
			remote:FireClient(p, "arcs", point, points)
		end
	end

	local function tirer(m, st, p, e, r, origine, dir)
		if r.genre == "cone" then
			local pente = math.tan(math.rad(r.angle)) -- de tres pres, on garde 2,5 studs de large
			local marque = false
			for modele, f in m.ai.foes do
				if f.air or f.dead or f.hp <= 0 then
					continue
				end
				local centre = f.at + V(0, 2, 0)
				local ecart = centre - origine
				local long = ecart:Dot(dir)
				if long > 0 and long < r.portee and (ecart - dir * long).Magnitude <= math.max(2.5, long * pente) and m.clear(origine, centre) then
					local tue = blesser(m, st, p, f, r.degats, dir)
					if tue == false then
						marquer(modele, "FeuLS", 0.6)
					end
					if tue ~= nil and (tue or not marque) then
						touche(m, st, p, tue, false)
						marque = true
					end
				end
			end
			return
		end
		local hit, part = Balistique.cast(m.map, m.enemies, origine, dir * r.portee, r.degats, ctx.combat)
		local point = if hit then hit.Position else origine + dir * r.portee
		m.ai.pressure(origine, point)
		local cible, modeleCible = nil, nil
		if hit then
			cible, modeleCible = ennemi(m, hit.Instance)
		end
		if hit then
			local tue, foe, _, tete = m.ai.hit(hit.Instance, p, dir, { damage = r.degats, armor = r.degats, range = r.portee }, (point - origine).Magnitude, nil, part)
			if tue ~= nil then
				touche(m, st, p, tue, tete)
				if tue then
					ctx.creditKill(m, st, p, foe, { life = st.life, head = tete })
				end
			end
		end
		if cible and cible.hp > 0 then
			if r.gel then -- Azote : l'ennemi touche ralentit (meme champ que le jeu, vitesse x 0,42)
				cible.ravUntil = math.max(cible.ravUntil or 0, workspace:GetServerTimeNow() + r.gel)
				marquer(modeleCible, "GelLS", r.gel)
			end
			if r.venin then -- Bonbonne : le venin continue de blesser
				local vie = st.life
				marquer(modeleCible, "VeninLS", r.dureeVenin)
				task.spawn(function()
					for _ = 1, r.dureeVenin do
						task.wait(1)
						if ctx.current() ~= m or m.closed or m.stats[p] ~= st or st.life ~= vie or cible.hp <= 0 or cible.dead then
							return
						end
						local tue = blesser(m, st, p, cible, r.venin, V(0, -1, 0))
						if tue ~= nil then
							touche(m, st, p, tue, false)
						end
					end
				end)
			end
		end
		if r.zone and hit then
			autour(m, st, p, point, r.zone, r.degats * r.partZone, cible)
		end
		if r.sauts and cible then
			autour(m, st, p, point, r.rayonSaut, r.degats * r.partSaut, cible, r.sauts)
		end
	end

	remote.OnServerEvent:Connect(function(p, action, code, origine, dir)
		if action == "ranger" then
			lacher(p)
			return
		end
		if action == "essai" then
			if MODE_ESSAI then
				basculer(p)
			end
			return
		end
		local m = ctx.current()
		if not m or not m.start or m.closed then
			return
		end
		local st = m.stats[p]
		if not st or not st.ready then
			return
		end
		local c, h = ctx.alive(p, st)
		if not c or p:GetAttribute("EtatVie") ~= "Debout" then
			return
		end
		local e = etat(st)
		local maintenant = os.clock()
		local r = type(code) == "string" and REGLAGES[code]
		if not r then
			return
		end
		if action == "prendre" then
			e.code, e.due = code, 0
			e.reste[code] = e.reste[code] or r.chargeur
			e.dernier = maintenant -- delai de sortie
			enMain[p] = e
			suivre(p)
			publier(p, e)
			return
		end
		if e.code ~= code then
			return
		end
		if action == "recharger" then
			if e.due == 0 and e.reste[code] < r.chargeur then
				local fin = workspace:GetServerTimeNow() + r.recharge
				e.due = fin
				publier(p, e)
				task.delay(r.recharge, function()
					if etats[st] == e and e.code == code and e.due == fin then
						e.reste[code], e.due = r.chargeur, 0
						if p.Parent then
							publier(p, e)
						end
					end
				end)
			end
			return
		end
		if action ~= "tir" or e.due ~= 0 or e.reste[code] < 1 or maintenant - e.dernier < r.cadence * 0.85 then
			return
		end
		if typeof(origine) ~= "Vector3" or typeof(dir) ~= "Vector3" or math.abs(dir.Magnitude - 1) > 0.001 then
			return
		end
		local tete = c:FindFirstChild("Head")
		if not tete or (tete.Position - origine).Magnitude > 5 then
			return
		end
		e.dernier = maintenant
		e.reste[code] -= 1
		publier(p, e)
		m.ai.noise(tete.Position, 100)
		tirer(m, st, p, e, r, origine, dir)
	end)
end
