# Recette Roblox : 54C Azote

Découpe l'arme détaillée (`../../armes/54C-azote/`) en pièces Roblox nommées, avec leurs pivots et leurs points d'attache.

## Fichiers

| Fichier | Rôle |
|---|---|
| `recette.py` | **à ouvrir en premier** : pièces, atlas d'images, pivots, points d'attache, réglages de cuisson. Options expliquées dans `../CONVERSION.md` |
| `morceaux.txt` | liste numérotée des morceaux de l'arme détaillée (numéro de création, nom, matière, triangles, boîte) ; sert à écrire la fonction `piece(i)` de la recette |
| `camera.json` | caméra de l'image de référence, pour les comparaisons |

Les fichiers de travail (`leger.blend`, `uv/`, `textures/`, `roblox.blend`, `.glb`, `.fbx`, `empreinte.txt`) sont recréés ici par `../outils/`. Ils ne sont pas dans le dépôt. Le résultat prêt pour Roblox est dans `../import/54C-azote/`.

## Pièces (17, dont 6 mobiles ; 35102 triangles)

Positions en studs dans le repère Roblox (X droite, Y haut, bouche vers -Z), relatives au centre de l'arme.

| Pièce | Atlas | Type | Triangles | Mobile | Pivot |
|---|---|---|---|---|---|
| `Crosse` | crosse | texture | 2156 |  |  |
| `Bouteilles` | bouteilles | texture | 2396 |  |  |
| `Carter` | carter | texture | 7952 |  |  |
| `Vilebrequin` | meca | texture | 1208 | oui | -0,01 ; 0,54 ; 1,21 |
| `Piston_Arriere` | meca | texture | 128 | oui | -0,01 ; 0,54 ; 1,21 |
| `Piston_Avant` | meca | texture | 128 | oui | -0,01 ; 0,54 ; 1,21 |
| `Aiguille` | meca | texture | 12 | oui | 0,35 ; 0,33 ; 0,74 |
| `Aiguille_Gauche` | meca | texture | 12 | oui | -0,38 ; 0,33 ; 0,74 |
| `Poignees` | poignees | texture | 5008 |  |  |
| `Detente` | poignees | texture | 172 | oui | -0,01 ; 0,04 ; 1,00 |
| `Canon` | canon | texture | 8316 |  |  |
| `Tete` | tete | texture | 2240 |  |  |
| `Glace` | glace | alpha | 3818 |  |  |
| `Azote_Reservoir` | lueur | texture | 500 |  |  |
| `Azote_Canon` | lueur | texture | 488 |  |  |
| `Verre_Reservoir` | verre | verre | 500 |  |  |
| `Verre_Canon` | verre | verre | 68 |  |  |

Types : `texture` (images), `alpha` (image avec transparence), `verre` (sans image, transparent), `uni` (sans image, couleur lumineuse).

## Points d'attache

| Nom | Position |
|---|---|
| `Bouche` | -0,01 ; 0,56 ; -2,63 |
| `Buse_1` | 0,22 ; 0,63 ; -2,63 |
| `Buse_2` | -0,06 ; 0,33 ; -2,63 |
| `Buse_3` | -0,19 ; 0,72 ; -2,63 |
| `Pointe` | -0,01 ; 0,56 ; -3,65 |
| `MainDroite` | -0,01 ; -0,44 ; 1,72 |
| `MainGauche` | -0,01 ; -0,46 ; -0,01 |

## Atlas

`bouteilles`, `canon`, `carter`, `crosse`, `glace`, `lueur`, `meca`, `poignees`, `tete`

Ce sont les noms à donner à `deplier.ps1 -Atlas` et à `finir.ps1 -Lots`.

Les axes et courses des pièces mobiles sont dans `../../armes/54C-azote/FINI.md`.
