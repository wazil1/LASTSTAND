# Retouches faites dans les scripts du jeu

Les deux fichiers de ce dossier (`ArmesSpeciales.client.luau`, `Speciales.luau`) sont nouveaux. En plus, trois scripts **du jeu** ont reçu quelques lignes, dans la copie d'essai seulement. Ces scripts ne sont pas publiés ici en entier : ils font partie du jeu de base. Voici les passages touchés, avec deux lignes autour pour les retrouver.

Les numéros de ligne sont ceux de la copie d'essai du 27/12/2026 (partie de `LAST-STAND-corrige.rbxl` du 26/12/2026). Dans la version publiée « Clics V1 » du 25/12, ils sont décalés : chercher le texte, pas le numéro.

## `StarterPlayer/StarterPlayerScripts/Combat` (1576 lignes)

Quatre retouches, toutes marquées `ARMES SPECIALES` : tant que le joueur porte l'attribut `ArmeSpecialeLS`, le clic ne tire plus l'arme normale, R ne la recharge plus, sa lunette ne s'affiche plus et sa vue est cachée.

Lignes 703 à 707 :

```lua
			end
			if id=="LSFire" then
				if player:GetAttribute("ArmeSpecialeLS") then return Enum.ContextActionResult.Sink end -- ARMES SPECIALES : le tir passe par StarterPlayerScripts.ArmesSpeciales
				if fire05.begin(device,event,os.clock()) then shot() end
				return Enum.ContextActionResult.Sink
```

Lignes 722 à 726 :

```lua
				aiming,aimDevice=true,device
			elseif clip.id ~= "reload" and clip.id ~= "fire" then
				if id == "LSReload" and ammo.loaded < ammo.size and ammo.reserve > 0 and not player:GetAttribute("ArmeSpecialeLS") then -- ARMES SPECIALES : R recharge l'arme tenue seulement
					fire05.clear()
					fire05.requesting=os.clock()+.4
```

Lignes 896 à 900 :

```lua
		Rue.step(scene,camera.CFrame.Position,dt,reduced,phone)
		local animated,pitch,yaw = Impulse.compose(obj,pose,recoil,now,reduced)
		local scope = obj.meta.scoped and zoom > .84 and not player:GetAttribute("ArmeSpecialeLS") -- ARMES SPECIALES : pas de lunette de l'arme normale
		local shake=if aiming and not moving and lsRest>now then .48 else .75
    Impulse.camera(camera,pitch*shake+feedback.pitch(scope,reduced)*.75,yaw*shake)
```

Lignes 909 à 913 :

```lua
		camera.FieldOfView = if scope then 23 else (if optic then 64 else ui.cam.FieldOfView)+(if reduced then 0 else motion.fov*(1-zoom))
		if mark then mark.update(camera,ui.cam,kitArt.sockets.AimPoint.WorldPosition,zoom,spec.zoom,dt) end
		ui.scope.Visible, ui.view.Visible = scope,not scope and not player:GetAttribute("ArmeSpecialeLS") -- ARMES SPECIALES : arme normale cachee
		-- Le boîtier du Javelin passe devant l’œil pendant la montée de la lunette.
		local visible=if heldId==48 then math.clamp(1-zoom/.84,0,1) else 1
```

## `StarterPlayer/StarterPlayerScripts/Combat/Hud` (1036 lignes)

La fonction `ammo` du compteur est remplacée par celle-ci : quand une arme spéciale est tenue, le compteur montre son nom, son chargeur et « / ∞ ».

Lignes 846 à 857 :

```lua
	end
	-- ARMES SPECIALES : tant qu'une arme speciale est tenue (attribut ArmeSpecialeLS), le compteur montre son nom et ses munitions.
	local normal19={"",0,0,0,nil} -- derniers chiffres de l'arme normale, pour les remettre ensuite
	local speciales19={}
	local function ammo(name: string, size: number, count: number, stock: number, slot: number?)
		normal19[1],normal19[2],normal19[3],normal19[4],normal19[5]=name,size,count,stock,slot
		local spe=player:GetAttribute("ArmeSpecialeLS")
		local recharge=player:GetAttribute("Recharge")
		if spe then
			name,size,count,stock,slot=player:GetAttribute("SpecialeNomLS") or spe,player:GetAttribute("SpecialeTaille") or 1,player:GetAttribute("SpecialeChargeur") or 0,1,5
			recharge=player:GetAttribute("SpecialeRecharge")
		end
```

Lignes 864 à 870 :

```lua
		loaded.Text = if size == 0 then "" else "<b>"..count.."</b>"
		reserve.Text = if size == 0 then "" elseif spe then "/ ∞" else "/ "..stock
	end
	for _,attribut in {"ArmeSpecialeLS","SpecialeChargeur","SpecialeRecharge","SpecialeTaille"} do
		table.insert(speciales19,player:GetAttributeChangedSignal(attribut):Connect(function()
			ammo(normal19[1],normal19[2],normal19[3],normal19[4],normal19[5])
		end))
```

Lignes 1027 à 1029 :

```lua
	end
	return {touch=touchPads,barrier=touchPads.setBarrier,combo=combo,receipt=function(total) soldeAttendu=total credits.Text=tostring(total).." CR" end,access=lsAccess,fired=function() lsFired=true end,steps=lsSteps,air=lsAir,safe=safe,track=track,gain=gain,dialogue=dialogue,message=message,show=show, hide=hide, ammo=ammo, cross=cross, minimap=minimap, destroy=function() for _,lien in speciales19 do lien:Disconnect() end
		hide()
```

## `ServerScriptService/Survie` (1157 lignes)

Deux lignes ajoutées juste avant `local function live(m)` : l'appel du module `Speciales`, à ranger comme enfant du script `Survie`.

Lignes 749 à 755 :

```lua
end)

-- ARMES SPECIALES (copie) : module Survie.Speciales, valeurs proposees
require(script.Speciales)({current=function() return current end,creditKill=creditKill,alive=alive,combat=combat})
local function live(m)
	m.secours.tick()
	local targets=m.liveTargets
```
