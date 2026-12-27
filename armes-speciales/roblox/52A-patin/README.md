# Recette Roblox : 52A Patin

Découpe l'arme détaillée (`../../armes/52A-patin/`) en pièces Roblox nommées, avec leurs pivots et leurs points d'attache.

## Fichiers

| Fichier | Rôle |
|---|---|
| `recette.py` | **à ouvrir en premier** : pièces, atlas d'images, pivots, points d'attache, réglages de cuisson. Options expliquées dans `../CONVERSION.md` |
| `morceaux.txt` | liste numérotée des morceaux de l'arme détaillée (numéro de création, nom, matière, triangles, boîte) ; sert à écrire la fonction `piece(i)` de la recette |
| `camera.json` | caméra de l'image de référence, pour les comparaisons |

Les fichiers de travail (`leger.blend`, `uv/`, `textures/`, `roblox.blend`, `.glb`, `.fbx`, `empreinte.txt`) sont recréés ici par `../outils/`. Ils ne sont pas dans le dépôt. Le résultat prêt pour Roblox est dans `../import/52A-patin/`.

## Pièces (17, dont 5 mobiles ; 57272 triangles)

Positions en studs dans le repère Roblox (X droite, Y haut, bouche vers -Z), relatives au centre de l'arme.

| Pièce | Atlas | Type | Triangles | Mobile | Pivot |
|---|---|---|---|---|---|
| `Rail` | rail | texture | 340 |  |  |
| `Dessus` | dessus | texture | 6040 |  |  |
| `Couteau` | dessus | texture | 256 | oui | 0,00 ; 0,99 ; 2,13 |
| `Crosse` | crosse | texture | 3172 |  |  |
| `Poignee` | poignee | texture | 4992 |  |  |
| `Detente` | poignee | texture | 172 | oui | 0,00 ; -0,25 ; 2,00 |
| `Moteur` | moteur | texture | 9884 |  |  |
| `Induit` | induit | texture | 2648 | oui | 0,00 ; -0,70 ; 1,15 |
| `Longeron` | patin | texture | 1568 |  |  |
| `Pompe` | patin | texture | 5200 | oui | 0,00 ; -1,02 ; -1,27 |
| `Ressort_Pompe` | patin | texture | 584 | oui | 0,00 ; -1,02 ; -2,18 |
| `Bobines` | bobines | texture | 11076 |  |  |
| `Couronne` | couronne | texture | 8028 |  |  |
| `Mercure` | lueur | texture | 764 |  |  |
| `Plasma` | lueur | texture | 36 |  |  |
| `Vapeur` | vapeur | uni | 716 |  |  |
| `Verre` | verre | verre | 1796 |  |  |

Types : `texture` (images), `alpha` (image avec transparence), `verre` (sans image, transparent), `uni` (sans image, couleur lumineuse).

## Points d'attache

| Nom | Position |
|---|---|
| `Bouche` | 0,00 ; 0,39 ; -4,35 |
| `MainDroite` | 0,00 ; -0,80 ; 2,65 |
| `MainGauche` | 0,00 ; -1,02 ; -1,25 |
| `Hausse` | 0,00 ; 0,95 ; 1,15 |
| `Guidon` | 0,00 ; 0,95 ; -0,85 |

## Atlas

`bobines`, `couronne`, `crosse`, `dessus`, `induit`, `lueur`, `moteur`, `patin`, `poignee`, `rail`

Ce sont les noms à donner à `deplier.ps1 -Atlas` et à `finir.ps1 -Lots`.

Les axes et courses des pièces mobiles sont dans `../../armes/52A-patin/FINI.md`.
