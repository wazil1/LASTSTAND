# Recette Roblox : 52C Caténaire

Découpe l'arme détaillée (`../../armes/52C-catenaire/`) en pièces Roblox nommées, avec leurs pivots et leurs points d'attache.

## Fichiers

| Fichier | Rôle |
|---|---|
| `recette.py` | **à ouvrir en premier** : pièces, atlas d'images, pivots, points d'attache, réglages de cuisson. Options expliquées dans `../CONVERSION.md` |
| `morceaux.txt` | liste numérotée des morceaux de l'arme détaillée (numéro de création, nom, matière, triangles, boîte) ; sert à écrire la fonction `piece(i)` de la recette |
| `camera.json` | caméra de l'image de référence, pour les comparaisons |

Les fichiers de travail (`leger.blend`, `uv/`, `textures/`, `roblox.blend`, `.glb`, `.fbx`, `empreinte.txt`) sont recréés ici par `../outils/`. Ils ne sont pas dans le dépôt. Le résultat prêt pour Roblox est dans `../import/52C-catenaire/`.

## Pièces (36, dont 21 mobiles ; 40622 triangles)

Positions en studs dans le repère Roblox (X droite, Y haut, bouche vers -Z), relatives au centre de l'arme.

| Pièce | Atlas | Type | Triangles | Mobile | Pivot |
|---|---|---|---|---|---|
| `Corps` | corps | texture | 888 |  |  |
| `Tole_D` | tole | texture | 1994 |  |  |
| `Tole_G` | tole | texture | 1994 |  |  |
| `Cabine` | tole | texture | 1984 |  |  |
| `Crosse` | crosse | texture | 4162 |  |  |
| `Avant` | avant | texture | 2800 |  |  |
| `Canon` | canon | texture | 3532 |  |  |
| `Detente` | corps | texture | 172 | oui | 0,00 ; -0,38 ; 0,65 |
| `Electrode` | bouche | texture | 384 |  |  |
| `Bras_Haut` | bouche | texture | 3264 | oui | 0,00 ; 0,74 ; -1,66 |
| `Bras_Bas` | bouche | texture | 3264 | oui | 0,00 ; -0,22 ; -1,66 |
| `Vitres` | vitre | uni | 24 |  |  |
| `Voyants` | rouge | uni | 128 |  |  |
| `Fonds` | fond | uni | 416 |  |  |
| `Couronnes_D` | dynamo | texture | 1360 |  |  |
| `Dynamo_Grande_D` | dynamo | texture | 2228 | oui | 0,30 ; 0,46 ; 0,23 |
| `Dynamo_Petite_D` | dynamo | texture | 1308 | oui | 0,35 ; -0,03 ; -0,37 |
| `Interrupteur_D` | fusible | texture | 156 | oui | 0,38 ; -0,02 ; 1,68 |
| `Brides_D` | fusible | texture | 632 |  |  |
| `Fusible_D1` | fusible | texture | 672 | oui | 0,23 ; 0,25 ; 1,18 |
| `Verre_D1` | brule | uni | 36 | oui | 0,23 ; 0,25 ; 1,18 |
| `Fusible_D2` | fusible | texture | 672 | oui | 0,23 ; 0,25 ; 0,97 |
| `Verre_D2` | verre | verre | 36 | oui | 0,23 ; 0,25 ; 0,97 |
| `Fusible_D3` | fusible | texture | 672 | oui | 0,23 ; 0,25 ; 0,77 |
| `Verre_D3` | verre | verre | 36 | oui | 0,23 ; 0,25 ; 0,77 |
| `Couronnes_G` | dynamo | texture | 1360 |  |  |
| `Dynamo_Grande_G` | dynamo | texture | 2228 | oui | -0,30 ; 0,46 ; 0,23 |
| `Dynamo_Petite_G` | dynamo | texture | 1308 | oui | -0,35 ; -0,03 ; -0,37 |
| `Interrupteur_G` | fusible | texture | 156 | oui | -0,38 ; -0,02 ; 1,68 |
| `Brides_G` | fusible | texture | 632 |  |  |
| `Fusible_G1` | fusible | texture | 672 | oui | -0,23 ; 0,25 ; 1,18 |
| `Verre_G1` | brule | uni | 36 | oui | -0,23 ; 0,25 ; 1,18 |
| `Fusible_G2` | fusible | texture | 672 | oui | -0,23 ; 0,25 ; 0,97 |
| `Verre_G2` | verre | verre | 36 | oui | -0,23 ; 0,25 ; 0,97 |
| `Fusible_G3` | fusible | texture | 672 | oui | -0,23 ; 0,25 ; 0,77 |
| `Verre_G3` | verre | verre | 36 | oui | -0,23 ; 0,25 ; 0,77 |

Types : `texture` (images), `alpha` (image avec transparence), `verre` (sans image, transparent), `uni` (sans image, couleur lumineuse).

## Points d'attache

| Nom | Position |
|---|---|
| `Electrode` | 0,00 ; 0,26 ; -2,26 |
| `Griffe_1` | 0,17 ; 0,56 ; -3,22 |
| `Griffe_2` | -0,17 ; 0,56 ; -3,22 |
| `Griffe_3` | 0,17 ; -0,04 ; -3,22 |
| `Griffe_4` | -0,17 ; -0,04 ; -3,22 |
| `Bouche` | 0,00 ; 0,26 ; -3,20 |
| `MainDroite` | 0,00 ; -0,79 ; 1,40 |
| `MainGauche` | 0,00 ; -0,84 ; -1,10 |
| `Visee` | 0,00 ; 1,04 ; -0,42 |
| `Arc_Dynamo_G` | -0,44 ; 0,19 ; -0,11 |
| `Arc_Dynamo_D` | 0,44 ; 0,19 ; -0,11 |

## Atlas

`avant`, `bouche`, `canon`, `corps`, `crosse`, `dynamo`, `fusible`, `tole`

Ce sont les noms à donner à `deplier.ps1 -Atlas` et à `finir.ps1 -Lots`.

Les axes et courses des pièces mobiles sont dans `../../armes/52C-catenaire/FINI.md`.
