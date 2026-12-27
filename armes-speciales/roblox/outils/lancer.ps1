# Lance un script Blender en prenant le verrou commun aux discussions : un seul Blender lourd a la fois.
#   lancer.ps1 -Script outils\essai.py -Arguments dossier,512
param([Parameter(Mandatory)][string]$Script,[string[]]$Arguments=@(),[int]$AttenteMs=480000)
$Arguments=@($Arguments | ForEach-Object { $_ -split ',' })      # -File colle les listes
$d0=Get-Date; $s=(Resolve-Path $Script).Path; $b=(Get-ChildItem 'C:\Program Files\Blender Foundation' -Recurse -Depth 2 -Filter blender.exe | Select-Object -First 1).FullName
$j=Join-Path $env:TEMP ('ls-roblox-'+$PID); $v=New-Object Threading.Mutex $false,'laststand-rendu'; $pris=$false; $code=1
try {
  try { $pris=$v.WaitOne($AttenteMs) } catch [Threading.AbandonedMutexException] { $pris=$true }
  if(-not $pris){ 'OCCUPE : une autre arme est en rendu, relancer plus tard'; exit 2 }
  $a=@('-b','--factory-startup','--python-exit-code','1','--python',"`"$s`"",'--')+($Arguments | ForEach-Object { "`"$_`"" })
  $p=Start-Process $b -PassThru -WindowStyle Hidden -RedirectStandardOutput "$j.txt" -RedirectStandardError "$j-err.txt" -ArgumentList $a
  $null=$p.Handle; $p.WaitForExit(); $code=$p.ExitCode
} finally { if($pris){ $v.ReleaseMutex() }; $v.Dispose() }
Get-Content "$j.txt","$j-err.txt" | Where-Object { $_ -cmatch '^(CTRL|INFO|ESSAI)|Error|, line|out of memory' }
Remove-Item "$j.txt","$j-err.txt" -ErrorAction SilentlyContinue
'{0:n0} s, code {1}' -f ((Get-Date)-$d0).TotalSeconds,$code; exit $code
