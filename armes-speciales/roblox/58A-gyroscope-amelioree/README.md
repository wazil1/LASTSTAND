# Recette Roblox : 58A Gyroscope amélioré

Découpe l'arme détaillée (`../../armes/58A-gyroscope/`) en pièces Roblox nommées, avec leurs pivots et leurs points d'attache.

Cette recette reprend celle de `../58A-gyroscope/recette.py` et ne change que les matières.

## Fichiers

| Fichier | Rôle |
|---|---|
| `recette.py` | **à ouvrir en premier** : pièces, atlas d'images, pivots, points d'attache, réglages de cuisson. Options expliquées dans `../CONVERSION.md` |
| `morceaux.txt` | liste numérotée des morceaux de l'arme détaillée (numéro de création, nom, matière, triangles, boîte) ; sert à écrire la fonction `piece(i)` de la recette |
| `camera.json` | caméra de l'image de référence, pour les comparaisons |

Les fichiers de travail (`leger.blend`, `uv/`, `textures/`, `roblox.blend`, `.glb`, `.fbx`, `empreinte.txt`) sont recréés ici par `../outils/`. Ils ne sont pas dans le dépôt. Le résultat prêt pour Roblox est dans `../import/58A-gyroscope-amelioree/`.

## Pièces (39, dont 25 mobiles ; 34904 triangles)

Positions en studs dans le repère Roblox (X droite, Y haut, bouche vers -Z), relatives au centre de l'arme.

| Pièce | Atlas | Type | Triangles | Mobile | Pivot |
|---|---|---|---|---|---|
| `Jante` | jante | texture | 4112 |  |  |
| `Berceau` | bas | texture | 2372 |  |  |
| `Recul` | bas | texture | 856 |  |  |
| `Ressort` | bas | texture | 1542 | oui | -0,00 ; -0,18 ; 0,12 |
| `Compteurs` | bas | texture | 736 |  |  |
| `Cadrans` | bas | texture | 464 |  |  |
| `Aiguille_D` | bas | texture | 12 | oui | 0,33 ; -0,03 ; 2,80 |
| `Aiguille_G` | bas | texture | 12 | oui | -0,33 ; -0,03 ; 2,80 |
| `Anneau_Ext` | gyro | texture | 952 | oui | -0,00 ; 1,05 ; 1,47 |
| `Anneau_Int` | gyro | texture | 432 | oui | -0,00 ; 1,05 ; 1,47 |
| `Debris` | gyro | texture | 168 | oui | -0,00 ; 1,05 ; 1,47 |
| `Trou_Noir` | noir | uni | 324 | oui | -0,00 ; 1,05 ; 1,47 |
| `Halo` | halo | uni | 480 | oui | -0,00 ; 1,05 ; 1,47 |
| `Braises` | braise | uni | 256 | oui | -0,00 ; 1,05 ; 1,47 |
| `Disque` | disque | alpha | 192 | oui | -0,00 ; 1,05 ; 1,47 |
| `Tube` | tube | texture | 5980 |  |  |
| `Debris_Tube` | tube | texture | 312 | oui | -0,00 ; 1,00 ; -0,73 |
| `Verre` | verre | verre | 428 |  |  |
| `Lueur_Tube` | flux | uni | 44 |  |  |
| `Courant_Entree` | courant | alpha | 308 | oui | -0,00 ; 1,05 ; 0,91 |
| `Courant_1` | courant | alpha | 308 | oui | -0,00 ; 1,00 ; -0,74 |
| `Courant_2` | courant | alpha | 308 | oui | -0,00 ; 1,00 ; -0,74 |
| `Courant_3` | courant | alpha | 308 | oui | -0,00 ; 1,00 ; -0,74 |
| `Courant_4` | courant | alpha | 308 | oui | -0,00 ; 1,00 ; -2,46 |
| `Courant_5` | courant | alpha | 308 | oui | -0,00 ; 1,00 ; -2,46 |
| `Griffes` | griffes | texture | 3244 |  |  |
| `Bague_1` | tube | texture | 576 | oui | -0,00 ; 1,00 ; -2,33 |
| `Bague_2` | tube | texture | 576 | oui | -0,00 ; 1,00 ; -2,70 |
| `Bouche_Noire` | noir | uni | 324 | oui | -0,00 ; 1,00 ; -3,18 |
| `Bouche_Halo` | halo | uni | 100 | oui | -0,00 ; 1,00 ; -3,18 |
| `Bouche_Disque` | disque | alpha | 84 | oui | -0,00 ; 1,00 ; -3,18 |
| `Miettes` | tube | texture | 144 | oui | -0,00 ; 1,00 ; -3,18 |
| `Visee` | tube | texture | 236 |  |  |
| `Poignee` | poignee | texture | 744 |  |  |
| `Garde` | poignee | texture | 3480 |  |  |
| `Detente` | poignee | texture | 252 | oui | -0,00 ; -0,39 ; 1,20 |
| `Chainette` | poignee | texture | 1506 | oui | 0,06 ; -1,83 ; 3,02 |
| `Voyants` | alerte | uni | 288 |  |  |
| `Griffes_Bas` | griffes_bas | texture | 1828 |  |  |

Types : `texture` (images), `alpha` (image avec transparence), `verre` (sans image, transparent), `uni` (sans image, couleur lumineuse).

## Points d'attache

| Nom | Position |
|---|---|
| `Bouche` | -0,00 ; 1,00 ; -3,18 |
| `MainDroite` | -0,00 ; -1,05 ; 2,22 |
| `Visee` | -0,00 ; 1,87 ; -0,23 |
| `TrouNoir` | -0,00 ; 1,05 ; 1,47 |
| `Compteur_G` | -0,38 ; -0,07 ; 0,06 |
| `Compteur_D` | 0,37 ; -0,07 ; 0,06 |

## Atlas

`bas`, `courant`, `disque`, `griffes`, `griffes_bas`, `gyro`, `jante`, `poignee`, `tube`

Ce sont les noms à donner à `deplier.ps1 -Atlas` et à `finir.ps1 -Lots`.

Les axes et courses des pièces mobiles sont dans `../../armes/58A-gyroscope/FINI.md`.
