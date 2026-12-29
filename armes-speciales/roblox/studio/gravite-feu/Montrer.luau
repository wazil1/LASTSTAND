-- Montre une arme avec ses effets en mode edition (gravite-feu). Les modules s'animent sur PreSimulation, qui ne tourne pas en edition :
-- on les avance a la main, camera deja en place pour les halos. Effets clones a neuf, car require garde l'ancienne version.
--   require(ServerStorage.GraviteFeu.Montrer).avec("58A-gyroscope-amelioree", "droite", 47.75, camera, cible, 2, true)   -- true : tire
local RunService = game:GetService("RunService")
local M = {}
function M.avec(code, cote, focale, camera, cible, duree, tirer)
	local S = game:GetService("ServerStorage")
	local arme = require(S.Import.Vitrine).montrer(code, cote, focale)
	local cam = workspace.CurrentCamera
	cam.CFrame = CFrame.lookAt(camera, cible)
	local neuf = S.Effets:Clone()
	neuf.Parent = script.Parent -- sans parent, il peut etre libere en cours de route
	local e = require(neuf.Branchement).prendre(arme, false, { manuel = true }, true)
	if tirer then
		e.appuyer(cible, Vector3.zAxis)
	end
	local fin = os.clock() + duree
	while os.clock() < fin do
		e.effet:avancer((RunService.PreRender:Wait()))
	end
	return e, arme, neuf -- detruire neuf apres e.detruire()
end
return M