# Recette Roblox : 55C Bonbonne

Découpe l'arme détaillée (`../../armes/55C-bonbonne/`) en pièces Roblox nommées, avec leurs pivots et leurs points d'attache.

## Fichiers

| Fichier | Rôle |
|---|---|
| `recette.py` | **à ouvrir en premier** : pièces, atlas d'images, pivots, points d'attache, réglages de cuisson. Options expliquées dans `../CONVERSION.md` |
| `morceaux.txt` | liste numérotée des morceaux de l'arme détaillée (numéro de création, nom, matière, triangles, boîte) ; sert à écrire la fonction `piece(i)` de la recette |
| `camera.json` | caméra de l'image de référence, pour les comparaisons |

Les fichiers de travail (`leger.blend`, `uv/`, `textures/`, `roblox.blend`, `.glb`, `.fbx`, `empreinte.txt`) sont recréés ici par `../outils/`. Ils ne sont pas dans le dépôt. Le résultat prêt pour Roblox est dans `../import/55C-bonbonne/`.

## Pièces (28, dont 18 mobiles ; 44266 triangles)

Positions en studs dans le repère Roblox (X droite, Y haut, bouche vers -Z), relatives au centre de l'arme.

| Pièce | Atlas | Type | Triangles | Mobile | Pivot |
|---|---|---|---|---|---|
| `Tube` | tube | texture | 356 |  |  |
| `Vipere` | vipere | texture | 4676 |  |  |
| `Embouchure` | metal | texture | 528 |  |  |
| `Bouteille` | metal | texture | 4792 |  |  |
| `Osier` | osier | texture | 8408 |  |  |
| `Vitre` | vitre | alpha | 1364 |  |  |
| `Fond` | fond | texture | 1110 |  |  |
| `Contenu` | contenu | texture | 5340 |  |  |
| `Barillet` | chargeur | texture | 328 |  |  |
| `Chargeur` | chargeur | texture | 908 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_01` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_02` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_03` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_04` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_05` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_06` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_07` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_08` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_09` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_10` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_11` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_12` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_13` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_14` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_15` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Fleche_16` | chargeur | texture | 486 | oui | -0,32 ; 0,02 ; -1,97 |
| `Gueule` | gueule | texture | 6788 |  |  |
| `Machoire` | machoire | texture | 1892 | oui | -0,32 ; 0,04 ; -2,52 |

Types : `texture` (images), `alpha` (image avec transparence), `verre` (sans image, transparent), `uni` (sans image, couleur lumineuse).

## Points d'attache

| Nom | Position |
|---|---|
| `Bouche` | -0,32 ; 0,02 ; -2,97 |
| `Lueur` | -0,32 ; 0,01 ; -2,85 |
| `Souffle` | -0,32 ; 0,02 ; 3,23 |
| `MainDroite` | -0,32 ; -0,12 ; 1,68 |
| `MainGauche` | -0,32 ; -0,12 ; 0,13 |
| `Bouteille` | 0,36 ; 0,02 ; -0,99 |

## Atlas

`chargeur`, `contenu`, `fond`, `gueule`, `machoire`, `metal`, `osier`, `tube`, `vipere`, `vitre`

Ce sont les noms à donner à `deplier.ps1 -Atlas` et à `finir.ps1 -Lots`.

Les axes et courses des pièces mobiles sont dans `../../armes/55C-bonbonne/FINI.md`.
