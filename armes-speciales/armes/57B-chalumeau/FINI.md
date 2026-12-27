# Chalumeau (57B, feu) : arme validée

L'utilisateur a validé l'arme entière le 26 décembre 2026. À lire sans modifier ce dossier. La conversion Roblox a été faite ensuite : voir `../../roblox/`.

## Script et vues

- Modèle : `monobloc.py` (`arme.py` ne fait que choisir la vue). Tout est généré par le script, sans fichier `.blend`.
- Quatre versions à retenir ; toutes les autres sont des essais non retenus :

| Nom | Contenu |
|---|---|
| `oA` | version de base, gris lisse, volets fermés |
| `qB` | version améliorée, « la trempe », volets fermés |
| `pE` | version de base qui tire, volets ouverts, flamme |
| `pF` | version améliorée qui tire, même flamme |

- Suffixes de vue : `2` trois quarts avant, `3` trois quarts arrière, `4` côté gauche (+Y, celui du joueur), `5` côté droit. Attention : `oA` sans suffixe est un gros plan de la bouche.
- Rendu, toujours par `rendre.ps1` (verrou partagé) : `& .\armes\57B-chalumeau\rendre.ps1 -Sortie rendus\essai -Largeur 1280 -Ech 18 -Vues oA2,qB2`.
- Repère Blender : bouche vers +X, haut vers +Z, côté droit vers -Y. L'axe de la coque et de la bouche est à y = 0, z = 0,27. Coque et bouche de x = 0,3 à 6,66 environ, demi-largeur maximale 0,93, bas des poignées vers z = -1,2.

## Images validées (`rendus/v14-finale/`)

- `planche.png` : les quatre versions, montrée à l'utilisateur.
- `oA5.png`, `qB5.png` : côté droit, base et améliorée. `qB4.png` : côté gauche.
- `oA2.png`, `qB2.png`, `pE2.png`, `pF2.png` : trois quarts avant.
- Tir vu d'autres angles, avant l'ajout de la trappe : `rendus/v9-tir/`.

## Pièces qui peuvent bouger

Rien n'est animé. Seule l'ouverture des volets au tir a été montrée et validée ; les autres mouvements sont des propositions à faire valider par l'utilisateur. Les noms Blender se répètent (`.001`, `.002`…).

| Pièce | Objets | Axe | Mouvement |
|---|---|---|---|
| 15 volets extérieurs, plus 15 joints et 15 volets intérieurs | `volet`, `joint`, `volet interieur` | charnière vers x = 5,86, tangente au cercle ; volet extérieur k à l'angle k × 24° (0° en haut, puis vers +Y), joints et volets intérieurs décalés de 12° | **validé** : s'ouvrent au tir, bord écarté de 0,105, soit environ 8° |
| Détente | `detente` | rotation autour de Y, haut vers (2,23 ; 0 ; -0,33) | proposé : recule au tir |
| Aiguille du manomètre, une par côté | petite pièce rouge du cadran, vers x = 1,04, z = 0,34 | perpendiculaire au cadran, qui suit la courbe de la coque | proposé : baisse avec les munitions |

- Dans le script, les volets ne tournent pas : `oA(1)` reconstruit la bouche ouverte, `oA(0)` la bouche fermée. L'axe ci-dessus est l'équivalent pour une animation.
- La trappe du flanc est fixe : son contour est dessiné dans la matière. Seules ses 6 vis, sa poignée et le creux de la poignée existent en forme.

## Parties qui brillent

| Partie | Objets | Couleur |
|---|---|---|
| Quatre ouïes de chaque côté | `foyer`, un cône intérieur vu par les fentes | feu, du jaune orangé au rouge sombre |
| Fond de la bouche | `fond`, plus deux anneaux fins | feu orange |
| Intérieur des volets | `volet interieur` | rougeoie au fond, plus sombre vers le bord |

Proposé, pas validé : les ouïes brillent plus fort pendant le tir.

## Matières

- **Base** : métal gris satiné presque uni. Bouteilles gris moyen, petites pièces gris foncé. Seul le feu est coloré : c'est une demande de l'utilisateur.
- **Améliorée** : la coque et les volets extérieurs passent, de l'arrière vers la bouche, du gris au paille, pourpre, bleu puis bleu clair, avec une tache pourpre et bleue autour de la trappe. Bouteilles et petites pièces ne changent pas.
- Le « 57 » est gravé en clair sur la bouteille du haut, de chaque côté, et se lit à l'endroit.

## Flamme choisie (`pE`)

Un mélange de deux essais, la lance et la tornade :

- **Au centre** : un dard blanc bleuté, long d'environ 3,9 unités, avec un halo bleu.
- **Autour** : trois langues de feu qui s'enroulent, environ 1,3 tour sur 4,9 unités ; bleues à la sortie, puis orange et jaunes. L'enroulement s'élargit vers le bout.
- **Étincelles** : une gerbe au bout du dard (120), quelques-unes près de la bouche (25).
- Départ dans la bouche à (6,02 ; 0 ; 0,27), direction +X. Bord des volets à x = 6,66.
- Lumières : une bleue près de la bouche, une orange plus loin.
- La flamme est la même sur les deux versions. Une flamme plus bleue ou plus longue pour l'arme améliorée a été proposée ; l'utilisateur n'a pas répondu à ce point.

## À savoir pour la conversion


- Coque très lourde : 1,1 million de points pour elle seule avant l'ajout de la trappe. Partir d'une version légère et cuire le relief.
- Trempe, joints de tôle, contour de la trappe et lueur des volets dépendent de la position dans la scène : cuire avant de déplacer ou recentrer l'arme.
- Joints de tôle et contour de la trappe n'existent que dans la matière : ils disparaissent si on exporte la forme seule.
- Le flanc gauche (bouteilles, manomètre, vis, poignée de trappe) est une copie avec une échelle négative en Y : appliquer l'échelle et recalculer les normales. Ne pas refaire le « 57 » par miroir.
- La flamme est faite de volumes Blender : à refaire avec les effets de Roblox, d'après les images.
