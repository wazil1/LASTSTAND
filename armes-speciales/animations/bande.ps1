# PLANCHE : fabrique une grande image a partir de captures. Lignes = variantes, colonnes = instants du geste.
#   powershell -NoProfile -ExecutionPolicy Bypass -File bande.ps1 -Plan plan.json
# plan.json (UTF-8) :
# { "titre":"CROC : recharge", "sortie":"C:/.../planche-recharge-1.png", "largeur":460,
#   "cadre":[0.35,0.35,0.65,0.65],            <- facultatif : part de la capture gardee (x, y, largeur, hauteur de 0 a 1)
#   "colonnes":["0 s","0,4 s","0,9 s"],       <- facultatif
#   "lignes":[ {"nom":"A  Casse en deux","note":"Mon avis : la plus lisible","images":["C:/..1.jpg","C:/..2.jpg","C:/..3.jpg"]} ] }
# Pour 4 poses fixes (mains et port) : 2 lignes de 2 avec "noms":["A ...","B ..."] dans chaque ligne, a la place de colonnes.
param([Parameter(Mandatory=$true)][string]$Plan)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$p=[IO.File]::ReadAllText((Resolve-Path $Plan).Path,[Text.Encoding]::UTF8) | ConvertFrom-Json
$lw=if($p.largeur){[int]$p.largeur}else{460}
$c=if($p.cadre){$p.cadre}else{@(0,0,1,1)}
$im0=[Drawing.Image]::FromFile($p.lignes[0].images[0]); $lh=[int]($lw*($im0.Height*$c[3])/($im0.Width*$c[2])); $im0.Dispose()
$nc=($p.lignes | ForEach-Object { $_.images.Count } | Measure-Object -Maximum).Maximum
$m=14; $haut=64; $entete=34; $col=if($p.colonnes){26}else{0}
$W=[int]($m+$nc*($lw+$m)); $H=[int]($haut+$col+$p.lignes.Count*($entete+$lh+$m))
$b=New-Object Drawing.Bitmap -ArgumentList $W,$H; $g=[Drawing.Graphics]::FromImage($b)
$g.InterpolationMode='HighQualityBicubic'; $g.TextRenderingHint='AntiAliasGridFit'; $g.Clear([Drawing.Color]::FromArgb(18,20,24))
$blanc=[Drawing.Brushes]::White; $gris=New-Object Drawing.SolidBrush ([Drawing.Color]::FromArgb(170,178,190)); $or=New-Object Drawing.SolidBrush ([Drawing.Color]::FromArgb(255,196,84))
$f1=New-Object Drawing.Font 'Segoe UI Semibold',22; $f2=New-Object Drawing.Font 'Segoe UI Semibold',14; $f3=New-Object Drawing.Font 'Segoe UI',12
$g.DrawString($p.titre,$f1,$blanc,$m-4,12)
if($p.colonnes){ for($i=0;$i -lt $p.colonnes.Count;$i++){ $g.DrawString($p.colonnes[$i],$f3,$gris,$m+$i*($lw+$m),$haut) } }
$y=$haut+$col
foreach($l in $p.lignes){
  if($l.noms){ for($i=0;$i -lt $l.noms.Count;$i++){ $g.DrawString($l.noms[$i],$f2,$or,$m-3+$i*($lw+$m),$y+4) } }
  else { $g.DrawString($l.nom,$f2,$or,$m-3,$y+4); if($l.note){ $x=$g.MeasureString($l.nom,$f2).Width; $g.DrawString($l.note,$f3,$gris,$m+$x+12,$y+6) } }
  $y+=$entete; $i=0
  foreach($q in $l.images){ $im=[Drawing.Image]::FromFile($q)
    $src=New-Object Drawing.RectangleF ([single]($im.Width*$c[0])),([single]($im.Height*$c[1])),([single]($im.Width*$c[2])),([single]($im.Height*$c[3]))
    $dst=New-Object Drawing.RectangleF ([single]($m+$i*($lw+$m))),([single]$y),([single]$lw),([single]$lh)
    $g.DrawImage($im,$dst,$src,'Pixel'); $im.Dispose(); $i++ }
  $y+=$lh+$m }
$g.Dispose(); [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($p.sortie)) | Out-Null; $b.Save($p.sortie,[Drawing.Imaging.ImageFormat]::Png); $b.Dispose()
"$($p.sortie) ($W x $H)"
