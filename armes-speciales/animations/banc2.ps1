# BANC DANS LA 2e FENETRE STUDIO (« Test d'armes ») : pour regler et faire les planches sans attendre la fenetre du jeu.
# Lit les modules SUR LE DISQUE (commun + les 7 armes) et les pose dans ServerStorage.BANC_CLONE de la 2e fenetre.
# Rien n'est garde dans cette place : tout est marque Archivable = false. Ne JAMAIS y lancer pousser.ps1, ni Play, ni save_place.
#   powershell -NoProfile -ExecutionPolicy Bypass -File laststand-copie/animations/banc2.ps1          (a chaque changement de module)
#   powershell -NoProfile -ExecutionPolicy Bypass -File laststand-copie/animations/banc2.ps1 -Fond    (si la reponse dit MANQUE BANC_FPS : les mains du jeu)
# Le script affiche la ligne a donner a execute_luau (datamodel Edit, studio_id de la 2e fenetre).
param([switch]$Fond)
$ErrorActionPreference='Stop'
$ici=$PSScriptRoot
$studio=Get-Process RobloxStudioBeta -ErrorAction SilentlyContinue | Where-Object { $_.Path } | Select-Object -First 1
$content=Join-Path (Split-Path $studio.Path) 'content\laststand-anim'
New-Item -ItemType Directory -Force $content | Out-Null
Get-ChildItem $content -Filter *.rbxmx | Where-Object { $_.LastWriteTime -lt (Get-Date).AddMinutes(-30) } | Remove-Item
$script:n=0
function Add-Module($x,$nom,$fichier,$enfants){
  $script:n++
  $s=[IO.File]::ReadAllText($fichier).Replace(']]>',']]]]><![CDATA[>')
  [void]$x.Append("<Item class=""ModuleScript"" referent=""M$($script:n)""><Properties><string name=""Name"">$nom</string><ProtectedString name=""Source""><![CDATA[$s]]></ProtectedString></Properties>")
  foreach($e in $enfants){ Add-Module $x $e.BaseName $e.FullName @() }
  [void]$x.Append('</Item>')
}
$x=New-Object Text.StringBuilder
[void]$x.Append('<roblox version="4"><Item class="Folder" referent="F"><Properties><string name="Name">Lot</string></Properties>')
[void]$x.Append('<Item class="Folder" referent="C"><Properties><string name="Name">BANC_CLONE</string></Properties>')
foreach($m in 'Gants','Moteur','Banc'){ Add-Module $x $m "$ici\commun\$m.luau" @() }
foreach($d in Get-ChildItem $ici -Directory | Where-Object { Test-Path "$($_.FullName)\Animations.luau" }){ Add-Module $x $d.Name "$($d.FullName)\Animations.luau" @() }
[void]$x.Append('</Item>')
if($Fond){
  $fps=Join-Path $ici '..\..\..\scratch-2026-12-25-a69aff\LASTSTAND\projet\src\ReplicatedStorage\FPS'   # jeu d'origine : lecture seule
  [void]$x.Append('<Item class="Folder" referent="P"><Properties><string name="Name">BANC_FPS</string></Properties>')
  foreach($f in Get-ChildItem $fps -Filter *.luau | Where-Object { $_.BaseName -eq 'common' -or $_.BaseName -match '^ls\d\d$' }){
    Add-Module $x $f.BaseName $f.FullName @(Get-ChildItem (Join-Path $fps $f.BaseName) -Filter *.luau | Sort-Object Name)
  }
  [void]$x.Append('</Item><Item class="Folder" referent="G"><Properties><string name="Name">BANC_GUNSMITH</string></Properties>')
  foreach($m in 'Acier','Patine','Soleil'){ Add-Module $x $m (Join-Path $fps "..\Gunsmith\$m.luau") @() }
  [void]$x.Append('</Item>')
}
[void]$x.Append('</Item></roblox>')
$nom='banc2-'+(Get-Date -Format 'HHmmss')+'-'+(Get-Random -Maximum 999)+'.rbxmx'
[IO.File]::WriteAllText((Join-Path $content $nom),$x.ToString(),(New-Object Text.UTF8Encoding $false))
"A executer dans la 2e fenetre Studio (execute_luau, datamodel_type Edit, studio_id <studio_id>) :"
@"
local SS=game:GetService("ServerStorage") local r={} for _,d in game:GetObjects("rbxasset://laststand-anim/$nom")[1]:GetChildren() do local v=SS:FindFirstChild(d.Name) if v then v:Destroy() end d.Archivable=false d.Parent=SS if d.Name=="BANC_CLONE" then for _,s in d:GetChildren() do local f,e=loadstring(s.Source) if not f then table.insert(r,s.Name.." SYNTAXE "..tostring(e)) end end end end return (if #r==0 then "modules ok" else table.concat(r,", "))..(if SS:FindFirstChild("BANC_FPS") and SS:FindFirstChild("BANC_GUNSMITH") then "" else " | MANQUE BANC_FPS ou BANC_GUNSMITH : relancer banc2.ps1 avec -Fond")
"@
