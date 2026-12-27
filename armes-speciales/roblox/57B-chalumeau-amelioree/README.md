# Recette Roblox : 57B Chalumeau amélioré

Découpe l'arme détaillée (`../../armes/57B-chalumeau/`) en pièces Roblox nommées, avec leurs pivots et leurs points d'attache.

Cette recette reprend celle de `../57B-chalumeau/recette.py` et ne change que les matières.

## Fichiers

| Fichier | Rôle |
|---|---|
| `recette.py` | **à ouvrir en premier** : pièces, atlas d'images, pivots, points d'attache, réglages de cuisson. Options expliquées dans `../CONVERSION.md` |
| `morceaux.txt` | liste numérotée des morceaux de l'arme détaillée (numéro de création, nom, matière, triangles, boîte) ; sert à écrire la fonction `piece(i)` de la recette |
| `camera.json` | caméra de l'image de référence, pour les comparaisons |

Les fichiers de travail (`leger.blend`, `uv/`, `textures/`, `roblox.blend`, `.glb`, `.fbx`, `empreinte.txt`) sont recréés ici par `../outils/`. Ils ne sont pas dans le dépôt. Le résultat prêt pour Roblox est dans `../import/57B-chalumeau-amelioree/`.

## Pièces (22, dont 18 mobiles ; 23544 triangles)

Positions en studs dans le repère Roblox (X droite, Y haut, bouche vers -Z), relatives au centre de l'arme.

| Pièce | Atlas | Type | Triangles | Mobile | Pivot |
|---|---|---|---|---|---|
| `Coque` | coque | texture | 13988 |  |  |
| `Details` | details | texture | 3352 |  |  |
| `Detente` | details | texture | 252 | oui | 0,00 ; -0,32 ; 1,25 |
| `Aiguille_Droite` | details | texture | 12 | oui | 0,65 ; 0,35 ; 2,46 |
| `Aiguille_Gauche` | details | texture | 12 | oui | -0,65 ; 0,35 ; 2,46 |
| `Foyer` | feu | texture | 356 |  |  |
| `Bouche` | feu | texture | 1672 |  |  |
| `Volet_01` | volets | texture | 260 | oui | 0,00 ; 0,91 ; -2,38 |
| `Volet_02` | volets | texture | 260 | oui | -0,26 ; 0,86 ; -2,38 |
| `Volet_03` | volets | texture | 260 | oui | -0,47 ; 0,70 ; -2,38 |
| `Volet_04` | volets | texture | 260 | oui | -0,60 ; 0,47 ; -2,38 |
| `Volet_05` | volets | texture | 260 | oui | -0,63 ; 0,21 ; -2,38 |
| `Volet_06` | volets | texture | 260 | oui | -0,55 ; -0,04 ; -2,38 |
| `Volet_07` | volets | texture | 260 | oui | -0,37 ; -0,24 ; -2,38 |
| `Volet_08` | volets | texture | 260 | oui | -0,13 ; -0,35 ; -2,38 |
| `Volet_09` | volets | texture | 260 | oui | 0,13 ; -0,35 ; -2,38 |
| `Volet_10` | volets | texture | 260 | oui | 0,37 ; -0,24 ; -2,38 |
| `Volet_11` | volets | texture | 260 | oui | 0,55 ; -0,04 ; -2,38 |
| `Volet_12` | volets | texture | 260 | oui | 0,63 ; 0,21 ; -2,38 |
| `Volet_13` | volets | texture | 260 | oui | 0,60 ; 0,47 ; -2,38 |
| `Volet_14` | volets | texture | 260 | oui | 0,47 ; 0,70 ; -2,38 |
| `Volet_15` | volets | texture | 260 | oui | 0,26 ; 0,86 ; -2,38 |

Types : `texture` (images), `alpha` (image avec transparence), `verre` (sans image, transparent), `uni` (sans image, couleur lumineuse).

## Points d'attache

| Nom | Position |
|---|---|
| `Bouche` | 0,00 ; 0,28 ; -2,54 |
| `Bord` | 0,00 ; 0,28 ; -3,18 |
| `MainDroite` | 0,00 ; -0,54 ; 1,73 |
| `MainGauche` | 0,00 ; -0,74 ; -0,17 |

## Atlas

`coque`, `details`, `feu`, `volets`

Ce sont les noms à donner à `deplier.ps1 -Atlas` et à `finir.ps1 -Lots`.

Les axes et courses des pièces mobiles sont dans `../../armes/57B-chalumeau/FINI.md`.
