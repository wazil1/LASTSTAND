# Rend cette arme : rendre.ps1 -Sortie rendus\essai -Largeur 960 -Ech 12 -Vues hero,d1
# Un verrou partage entre les discussions : un seul Blender a la fois sur la carte graphique.
param([string]$Sortie='rendus\essai',[int]$Largeur=960,[int]$Ech=12,[string[]]$Vues=@('hero'))
$d0=Get-Date; $s=Join-Path $PSScriptRoot $Sortie; New-Item -ItemType Directory -Force $s | Out-Null
$b=(Get-ChildItem 'C:\Program Files\Blender Foundation' -Recurse -Depth 2 -Filter blender.exe | Select-Object -First 1).FullName
$tag=Split-Path $PSScriptRoot -Leaf; $v=New-Object Threading.Mutex $false,'laststand-rendu'; $pris=$false
try {
  try { $pris=$v.WaitOne(480000) } catch [Threading.AbandonedMutexException] { $pris=$true }
  if(-not $pris){ 'OCCUPE : une autre arme est en rendu, relancer plus tard'; exit 2 }
  $p=Start-Process $b -PassThru -WindowStyle Hidden -RedirectStandardOutput "$env:TEMP\ls-$tag.txt" -RedirectStandardError "$env:TEMP\ls-$tag-err.txt" -ArgumentList '-b','--factory-startup','--python',"`"$PSScriptRoot\arme.py`"",'--',"`"$s`"",$Largeur,$Ech,($Vues -join ',')
  $p | Wait-Process
} finally { if($pris){ $v.ReleaseMutex() } }
Get-Content "$env:TEMP\ls-$tag.txt","$env:TEMP\ls-$tag-err.txt" | Where-Object { $_ -match '^ARME|ECHEC|Error|, line|out of memory' }
$ds=if($env:PARTIE){$env:VARIANTES -split ',' | %{ "$s\$_" }}else{,$s}
foreach($s in $ds){ foreach($n in $Vues){ $f=Get-Item "$s\$n.png" -ErrorAction SilentlyContinue; if(-not $f -or $f.LastWriteTime -lt $d0){ "PAS A JOUR : $s $n" } } }
'{0:n0} s' -f ((Get-Date)-$d0).TotalSeconds