-- Copie de elec/Fluidite.luau (gravite-feu) : differences : effets clones pour lire leur version a jour, et un cas « tir seul » sans les idees.
--!strict
-- Mesure le cout d'une arme et de ses effets. En mode edition, pendant mon tour, aucun Blender en marche. Ne lance pas d'essai : EssaiArme n'est pas touche.
--   return require(game.ServerStorage.Elec.Fluidite).passer({"52A-patin", "52C-catenaire"})
-- Les images par seconde sont plafonnees par l'ecran : regarder surtout cpu et gpu (millisecondes par image).
-- L'arme est seule, taille 1, plein cadre : plus severe qu'en jeu. Camera loin de tout le reste de la place.
local RunService = game:GetService("RunService")
local Stats = game:GetService("Stats") :: any

local P0 = Vector3.new(0, 3000, 0)
local CHAUFFE, DUREE = 1.2, 3.5

type Mesure = { nom: string, ips: number, pire1: number, cpu: number, gpu: number, script: number, dessins: number, pic: number, triangles: number, ombres: number, bandes: number }

local function mediane(l: { number }, q: number): number
	table.sort(l)
	return if #l == 0 then 0 else l[math.clamp(math.ceil(#l * q), 1, #l)]
end
local function arrondi(x: number): number
	return math.round(x * 100) / 100
end

local function mesurer(nom: string, effet: any?, tirs: (() -> ())?): Mesure
	task.wait(CHAUFFE)
	local dt: { number }, cpu: { number }, gpu: { number }, lua: { number }, des: { number }, tri: { number }, omb: { number } = {}, {}, {}, {}, {}, {}, {}
	local fin, prochain = os.clock() + DUREE, 0
	while os.clock() < fin do
		if tirs and os.clock() >= prochain then
			prochain = os.clock() + 1.1
			tirs()
		end
		if effet then -- module en manuel : son calcul est chronometre a part
			local d = RunService.PreRender:Wait()
			local t = os.clock()
			effet.effet:avancer(d)
			table.insert(lua, (os.clock() - t) * 1000)
			table.insert(dt, d)
		else
			table.insert(dt, (RunService.PreRender:Wait()))
		end
		table.insert(cpu, Stats.RenderCPUFrameTime * 1000)
		table.insert(gpu, Stats.RenderGPUFrameTime * 1000)
		table.insert(des, Stats.SceneDrawcallCount)
		table.insert(tri, Stats.SceneTriangleCount)
		table.insert(omb, Stats.ShadowsDrawcallCount)
	end
	local total = 0
	for _, d in dt do
		total += d
	end
	return {
		nom = nom,
		ips = arrondi(#dt / total),
		pire1 = arrondi(1 / mediane(dt, 0.99)), -- images par seconde des 1 % d'images les plus lentes
		cpu = arrondi(mediane(cpu, 0.5)),
		gpu = arrondi(mediane(gpu, 0.5)),
		script = arrondi(mediane(lua, 0.5)),
		dessins = mediane(des, 0.5),
		pic = mediane(des, 1), -- le plus haut, pendant un tir par exemple
		triangles = mediane(tri, 0.5),
		ombres = mediane(omb, 0.5),
		bandes = if effet then effet.effet:compter().beams else 0,
	}
end

local M = {}

function M.passer(codes: { string }): { Mesure }
	local S = game:GetService("ServerStorage") :: any
	local neuf = S.Effets:Clone() -- require garde l'ancienne version : clone lu a neuf
	neuf.Parent = script.Parent -- sans parent, il est libere en cours de route
	local B = require(neuf.Branchement) :: any
	local cam = workspace.CurrentCamera
	local avant, type0, fov0 = cam.CFrame, cam.CameraType, cam.FieldOfView
	cam.CameraType = Enum.CameraType.Scriptable
	cam.FieldOfView = 40
	cam.CFrame = CFrame.lookAt(P0 + Vector3.new(-11.5, 3.8, 7.7), P0)
	local R: { Mesure } = { mesurer("vide") }
	for _, code in codes do
		local arme = S.Armes[code]:Clone() :: Model
		arme:PivotTo(CFrame.new(P0))
		arme.Parent = workspace
		game:GetService("ContentProvider"):PreloadAsync({ arme })
		task.wait(1)
		table.insert(R, mesurer(code .. " | sans effet"))
		for _, cas in { { "repos", false, "haute" }, { "repos leger", false, "basse" }, { "tir seul", false, "haute", true }, { "idees + tir", true, "haute" } } :: { any } do
			local e = B.prendre(arme, cas[2], { manuel = true, qualite = cas[3] }, true)
			local tirs = if cas[2] or cas[4] then function()
				e.appuyer(P0 + Vector3.new(0, 0, -25), Vector3.zAxis)
			end else nil
			table.insert(R, mesurer(code .. " | " .. cas[1], e, tirs))
			e.detruire()
		end
		arme:Destroy()
	end
	neuf:Destroy()
	table.insert(R, mesurer("vide, a la fin")) -- doit retrouver la premiere ligne, sinon la mesure a derive
	cam.CameraType, cam.FieldOfView, cam.CFrame = type0, fov0, avant
	return R
end

return M
