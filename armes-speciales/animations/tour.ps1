# TOUR DE STUDIO : une seule discussion a la fois touche a la fenetre LASTSTAND-copie.
#   -Etat                          qui a le tour, qui attend
#   -Attendre -Nom anim-croc       prend un ticket et rend la main quand c'est votre tour (a lancer en arriere-plan)
#   -Rendre   -Nom anim-croc       rend le tour (Studio en mode Edit, banc enleve, partie arretee)
# Un ticket = un fichier dans tour\ ; le plus ancien a le tour. TOUR.md est refait a chaque appel.
param([switch]$Etat,[switch]$Attendre,[switch]$Rendre,[string]$Nom,[string]$Pour='',[int]$Fenetre=1)
$ErrorActionPreference='Stop'
$suf=if($Fenetre -eq 2){'2'}else{''}   # -Fenetre 2 : la file de la 2e fenetre Studio (banc seulement)
$d=Join-Path $PSScriptRoot "tour$suf"; New-Item -ItemType Directory -Force $d | Out-Null
$enc=New-Object Text.UTF8Encoding $false
function Read-Tickets { @(Get-ChildItem $d -Filter *.ticket | Sort-Object Name) }
function Get-NomTicket($f){ ($f.BaseName -split '_',2)[1] }
function Write-Tour {
  $t=Read-Tickets
  $l=@("# Tour de Studio, fenetre $Fenetre (fichier fabrique par tour.ps1, ne pas modifier a la main)",'')
  if($t.Count -eq 0){ $l+='**Studio est libre.**' } else {
    $i=0; foreach($f in $t){ $txt=[IO.File]::ReadAllText($f.FullName)
      $l+=('- '+$(if($i -eq 0){'**A LE TOUR** : '}else{"attend ($i) : "})+(Get-NomTicket $f)+' ; '+$txt+' ; ticket pris a '+$f.CreationTime.ToString('HH:mm')); $i++ } }
  $l+=''; $l+='## Derniers passages'
  $j=Join-Path $d 'journal.txt'; if(Test-Path $j){ $l+=(Get-Content $j -Tail 15 -Encoding UTF8 | ForEach-Object { "- $_" }) }
  try { [IO.File]::WriteAllLines((Join-Path $PSScriptRoot "TOUR$suf.md"),$l,$enc) } catch {}
  $l
}
function Add-Journal($s){ for($k=0;$k -lt 5;$k++){ try { [IO.File]::AppendAllText((Join-Path $d 'journal.txt'),(Get-Date -Format 'dd/MM HH:mm')+' '+$s+"`r`n",$enc); return } catch { Start-Sleep -Milliseconds 200 } } }
if($Nom -match '[^a-z0-9-]'){ throw 'Nom : lettres minuscules, chiffres et tirets seulement' }
if($Attendre){
  if(!$Nom){ throw 'Donner -Nom' }
  $m=Read-Tickets | Where-Object { (Get-NomTicket $_) -eq $Nom } | Select-Object -First 1
  if(!$m){ $f=Join-Path $d ((Get-Date -Format 'yyyyMMddHHmmssfff')+"_$Nom.ticket"); [IO.File]::WriteAllText($f,$Pour,$enc); Start-Sleep -Seconds 1 }
  $debut=Get-Date
  while($true){
    $t=Read-Tickets
    if($t.Count -gt 0 -and (Get-NomTicket $t[0]) -eq $Nom){ break }
    if(!($t | Where-Object { (Get-NomTicket $_) -eq $Nom })){ "Ticket retire par le chef Studio : ne touchez pas a Studio."; exit 2 }
    Start-Sleep -Seconds 5
  }
  Add-Journal "$Nom prend le tour ($Pour)"
  Write-Tour | Out-Null
  "C'est votre tour, $Nom (attente $([int]((Get-Date)-$debut).TotalMinutes) min). Verifiez d'abord get_studio_state : Edit."
} elseif($Rendre){
  if(!$Nom){ throw 'Donner -Nom' }
  Read-Tickets | Where-Object { (Get-NomTicket $_) -eq $Nom } | Remove-Item
  Add-Journal "$Nom rend le tour"
  Write-Tour
} else { Write-Tour }
