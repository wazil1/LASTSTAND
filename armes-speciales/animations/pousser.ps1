# Envoie des scripts du disque vers Studio (local, rien sur Roblox). Le disque est la version de reference.
#   & .\laststand-copie\animations\pousser.ps1 -Quoi 54B-croc        (sa propre arme : le tour de Studio est obligatoire)
#   & .\laststand-copie\animations\pousser.ps1 -Quoi commun          (chef Studio seulement)
# Le script fabrique un fichier et affiche la ligne a donner a execute_luau (datamodel Edit).
param([Parameter(Mandatory=$true)][string[]]$Quoi)
$ErrorActionPreference='Stop'
$ici=$PSScriptRoot
$studio=Get-Process RobloxStudioBeta -ErrorAction SilentlyContinue | Where-Object { $_.Path } | Select-Object -First 1
$content=Join-Path (Split-Path $studio.Path) 'content\laststand-anim'
New-Item -ItemType Directory -Force $content | Out-Null
Get-ChildItem $content -Filter *.rbxmx | Where-Object { $_.LastWriteTime -lt (Get-Date).AddMinutes(-30) } | Remove-Item
$liste=@()
foreach($q in $Quoi){
  if($q -eq 'commun'){
    $liste+=,@('ModuleScript','ReplicatedStorage.AnimationsSpeciales','Gants',"$ici\commun\Gants.luau")
    $liste+=,@('ModuleScript','ReplicatedStorage.AnimationsSpeciales','Moteur',"$ici\commun\Moteur.luau")
    $liste+=,@('ModuleScript','ReplicatedStorage.AnimationsSpeciales','Banc',"$ici\commun\Banc.luau")
    $liste+=,@('LocalScript','StarterPlayer.StarterPlayerScripts','ArmesSpeciales',"$ici\commun\ArmesSpeciales.client.luau")
  } else {
    $f="$ici\$q\Animations.luau"; if(!(Test-Path $f)){ throw "Introuvable : $f" }
    $liste+=,@('ModuleScript','ReplicatedStorage.AnimationsSpeciales',$q,$f)
  }
}
$x=New-Object Text.StringBuilder
[void]$x.Append('<roblox version="4"><Item class="Folder" referent="F"><Properties><string name="Name">Lot</string></Properties>')
$n=0
foreach($e in $liste){ $n++
  $s=[IO.File]::ReadAllText($e[3]).Replace(']]>',']]]]><![CDATA[>')
  [void]$x.Append("<Item class=""Folder"" referent=""D$n""><Properties><string name=""Name"">$($e[1])</string></Properties><Item class=""$($e[0])"" referent=""S$n""><Properties><string name=""Name"">$($e[2])</string><ProtectedString name=""Source""><![CDATA[$s]]></ProtectedString></Properties></Item></Item>")
}
[void]$x.Append('</Item></roblox>')
$nom='lot-'+(Get-Date -Format 'HHmmss')+'-'+(Get-Random -Maximum 999)+'.rbxmx'
[IO.File]::WriteAllText((Join-Path $content $nom),$x.ToString(),(New-Object Text.UTF8Encoding $false))
"A executer dans Studio (execute_luau, datamodel_type Edit, fenetre LASTSTAND-copie) :"
@"
local r={} for _,d in game:GetObjects("rbxasset://laststand-anim/$nom")[1]:GetChildren() do local p=game for m in d.Name:gmatch("[^.]+") do local q=p:FindFirstChild(m) if not q then q=Instance.new("Folder") q.Name=m q.Parent=p end p=q end for _,s in d:GetChildren() do local f,e=loadstring(s.Source) local v=p:FindFirstChild(s.Name) if v then v:Destroy() end s.Parent=p table.insert(r,s.Name.." "..#s.Source..(if f then " ok" else " SYNTAXE "..tostring(e))) end end return table.concat(r,", ")
"@
