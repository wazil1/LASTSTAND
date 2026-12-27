# Cuit des lots d'images, assemble, puis compare sous 3 angles. Ne prend le verrou que pour les passages sur la carte graphique.
#   finir.ps1 -Dossier roblox\54B-croc -Lots "tuyaux+glace,bati+meca" [-Vues ",gauche,joueur"] [-SansAssembler]
param([string]$Dossier,[string]$Lots='',[string]$Vues='profil,gauche,joueur',[int]$Largeur=1280,[int]$Ech=16)
$o=$PSScriptRoot; $d=(Resolve-Path $Dossier).Path; $lancer={ param($s,$a) powershell -NoProfile -ExecutionPolicy Bypass -File "$o\lancer.ps1" -Script "$o\$s" -Arguments $a -AttenteMs 3000000 | Where-Object { $_ -cmatch '^CTRL|Error|, line|code [1-9]|OCCUPE' } }
foreach($l in $Lots.Split(',')){ if($l){ & $lancer 'texturer.py' "$d,$l" } }
$b=(Get-ChildItem 'C:\Program Files\Blender Foundation' -Recurse -Depth 2 -Filter blender.exe | Select-Object -First 1).FullName; $j="$env:TEMP\ls-asm-$PID.txt"
Start-Process $b -Wait -WindowStyle Hidden -RedirectStandardOutput $j -RedirectStandardError "$j.err" -ArgumentList '-b','--factory-startup','--python-exit-code','1','--python',"`"$o\assembler.py`"",'--',"`"$d`""
Get-Content $j,"$j.err" | Where-Object { $_ -cmatch '^CTRL (TOTAL|\.)|aretes|Error|, line' }; Remove-Item $j,"$j.err" -ErrorAction SilentlyContinue
foreach($v in $Vues.Split(',')){ if($v){ & $lancer 'comparer.py' ("$d,$Largeur,$Ech"+$(if($v -ne 'profil'){",$v"})) } }
"FINI $(Split-Path $d -Leaf) $(Get-Date -Format HH:mm:ss)"