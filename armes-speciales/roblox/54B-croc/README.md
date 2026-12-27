# Recette Roblox : 54B Croc

Découpe l'arme détaillée (`../../armes/54B-croc/`) en pièces Roblox nommées, avec leurs pivots et leurs points d'attache.

## Fichiers

| Fichier | Rôle |
|---|---|
| `recette.py` | **à ouvrir en premier** : pièces, atlas d'images, pivots, points d'attache, réglages de cuisson. Options expliquées dans `../CONVERSION.md` |
| `morceaux.txt` | liste numérotée des morceaux de l'arme détaillée (numéro de création, nom, matière, triangles, boîte) ; sert à écrire la fonction `piece(i)` de la recette |
| `camera.json` | caméra de l'image de référence, pour les comparaisons |

Les fichiers de travail (`leger.blend`, `uv/`, `textures/`, `roblox.blend`, `.glb`, `.fbx`, `empreinte.txt`) sont recréés ici par `../outils/`. Ils ne sont pas dans le dépôt. Le résultat prêt pour Roblox est dans `../import/54B-croc/`.

## Pièces (26, dont 15 mobiles ; 42432 triangles)

Positions en studs dans le repère Roblox (X droite, Y haut, bouche vers -Z), relatives au centre de l'arme.

| Pièce | Atlas | Type | Triangles | Mobile | Pivot |
|---|---|---|---|---|---|
| `Canons` | canons | texture | 2296 |  |  |
| `Tuyaux` | tuyaux | texture | 2588 |  |  |
| `Bati` | bati | texture | 2500 |  |  |
| `Volant_D` | meca | texture | 716 | oui | 0,30 ; 0,59 ; 1,47 |
| `Volant_G` | meca | texture | 716 | oui | -0,30 ; 0,59 ; 1,47 |
| `Bielle_D` | meca | texture | 164 | oui | 0,38 ; 0,67 ; 1,36 |
| `Bielle_G` | meca | texture | 164 | oui | -0,38 ; 0,67 ; 1,36 |
| `Compresseur` | meca | texture | 4392 |  |  |
| `Manometre` | tuyaux | texture | 248 |  |  |
| `Aiguille` | tuyaux | texture | 12 | oui | 0,44 ; 0,97 ; 0,73 |
| `Chien_D` | meca | texture | 84 | oui | 0,15 ; 0,94 ; 1,90 |
| `Chien_G` | meca | texture | 84 | oui | -0,15 ; 0,94 ; 1,90 |
| `Detente_D` | meca | texture | 128 | oui | 0,04 ; 0,15 ; 0,95 |
| `Detente_G` | meca | texture | 128 | oui | -0,05 ; 0,15 ; 0,81 |
| `Esse` | esse | texture | 7008 |  |  |
| `Bouche` | bouche | texture | 4796 |  |  |
| `Crosse` | crosse | texture | 4688 |  |  |
| `Poignee` | poignee | texture | 2496 |  |  |
| `Tambour` | tambour | texture | 3456 | oui | 0,00 ; -0,50 ; -0,15 |
| `Mains` | mains | texture | 3540 | oui | 0,00 ; -0,50 ; -0,15 |
| `Nuage` | nuage | alpha | 420 | oui | 0,00 ; -0,50 ; -0,15 |
| `Vitre` | vitre | alpha | 284 | oui | 0,00 ; -0,50 ; -0,15 |
| `Glacons_Tambour` | glace | alpha | 180 | oui | 0,00 ; -0,50 ; -0,15 |
| `Glacons` | glace | alpha | 1192 |  |  |
| `Froid_Canons` | froid | uni | 88 |  |  |
| `Lueur_Tambour` | lueur_tambour | uni | 64 | oui | 0,00 ; -0,50 ; -0,15 |

Types : `texture` (images), `alpha` (image avec transparence), `verre` (sans image, transparent), `uni` (sans image, couleur lumineuse).

## Points d'attache

| Nom | Position |
|---|---|
| `Bouche_Haut` | 0,00 ; 0,87 ; -2,82 |
| `Bouche_Bas` | 0,00 ; 0,44 ; -2,82 |
| `MainDroite` | 0,00 ; -0,34 ; 1,58 |
| `MainGauche` | 0,00 ; 0,01 ; -1,80 |
| `Tambour` | 0,00 ; -0,50 ; -0,15 |

## Atlas

`bati`, `bouche`, `canons`, `crosse`, `esse`, `glace`, `mains`, `meca`, `nuage`, `poignee`, `tambour`, `tuyaux`, `vitre`

Ce sont les noms à donner à `deplier.ps1 -Atlas` et à `finir.ps1 -Lots`.

Les axes et courses des pièces mobiles sont dans `../../armes/54B-croc/FINI.md`.
