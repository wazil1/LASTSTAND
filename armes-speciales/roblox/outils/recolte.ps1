# Quelles armes sont finies ? Lecture seule : une arme est finie quand son dossier contient FINI.md.
$r=Split-Path (Split-Path $PSScriptRoot)
Get-ChildItem (Join-Path $r 'armes') -Directory | ForEach-Object {
  $f=Join-Path $_.FullName 'FINI.md'; $a=Join-Path $_.FullName 'arme.py'
  [pscustomobject]@{ Arme=$_.Name; Finie=(Test-Path $f); FiniLe=$(if(Test-Path $f){(Get-Item $f).LastWriteTime}); ScriptModifie=$(if(Test-Path $a){(Get-Item $a).LastWriteTime}); VersionLegere=(Test-Path (Join-Path $r ('roblox\'+$_.Name+'\'+$_.Name+'.glb'))) }
} | Format-Table -AutoSize
