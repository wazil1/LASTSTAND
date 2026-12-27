# Deplie plusieurs atlas en parallele, 4 a la fois, sans carte graphique.   deplier.ps1 -Dossier roblox\54C-azote -Atlas crosse,canon
param([string]$Dossier,[string[]]$Atlas,[int]$Max=4)
$b=(Get-ChildItem 'C:\Program Files\Blender Foundation' -Recurse -Depth 2 -Filter blender.exe | Select-Object -First 1).FullName; $liste=@()
foreach($a in $Atlas){
  while(@($liste | Where-Object { -not $_.p.HasExited }).Count -ge $Max){ Start-Sleep -Milliseconds 300 }
  $s="$env:TEMP\ls-uv-$a.txt"; $p=Start-Process $b -PassThru -WindowStyle Hidden -RedirectStandardOutput $s -RedirectStandardError "$s.err" -ArgumentList '-b','--factory-startup','--python-exit-code','1','--python',"`"$PSScriptRoot\deplier.py`"",'--',"`"$Dossier`"",$a; $null=$p.Handle; $liste+=@{p=$p;s=$s;a=$a}
}
foreach($x in $liste){ if(-not $x.p.WaitForExit(150000)){ $x.p.Kill(); "TROP LONG : $($x.a)" }; Get-Content $x.s,"$($x.s).err" | Where-Object { $_ -match '^CTRL|Error|, line' }; Remove-Item $x.s,"$($x.s).err" -ErrorAction SilentlyContinue }
