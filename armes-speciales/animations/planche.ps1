# PLANCHE DEPUIS LE DEPOT : refait une planche a partir d'un plan dont les chemins sont relatifs au dossier du plan.
# (Ajoute pour le depot GitHub. bande.ps1, lui, veut des chemins complets : ce script les calcule et l'appelle.)
#   powershell -NoProfile -ExecutionPolicy Bypass -File planche.ps1 -Plan 54B-croc/planches/tir/plan.json
param([Parameter(Mandatory=$true)][string]$Plan)
$ErrorActionPreference='Stop'
$f=(Resolve-Path $Plan).Path; $d=Split-Path $f
$p=[IO.File]::ReadAllText($f,[Text.Encoding]::UTF8) | ConvertFrom-Json
function Get-Complet([string]$x){ if([IO.Path]::IsPathRooted($x)){ $x } else { [IO.Path]::GetFullPath((Join-Path $d $x)) } }
$p.sortie=Get-Complet $p.sortie
foreach($l in $p.lignes){ $l.images=@($l.images | ForEach-Object { Get-Complet $_ }) }
$t=[IO.Path]::GetTempFileName()
[IO.File]::WriteAllText($t,($p | ConvertTo-Json -Depth 6),(New-Object Text.UTF8Encoding $false))
try { & (Join-Path $PSScriptRoot 'bande.ps1') -Plan $t } finally { Remove-Item $t -Confirm:$false }
