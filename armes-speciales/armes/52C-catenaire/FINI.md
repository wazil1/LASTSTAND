# 52C La Caténaire (électricité) : arme validée

L'utilisateur a validé l'arme entière le 26 décembre 2026. À lire sans modifier ce dossier. La conversion Roblox a été faite ensuite : voir `../../roblox/`. Si l'arme change, cette fiche sera mise à jour.

## Script et vues

- Modèle : `arme.py` (copie figée identique : `arme-v2-finale.py`) et `commun/`. Tout est généré par le script, sans fichier `.blend`.
- Construction : `vide()` puis `arme()`, avec `random.seed(52*10+ord('C'))` juste avant pour retrouver les mêmes éclairs.
- Versions retenues, déjà réglées dans `CHOIX` : bouche A, cœur E, crosse B, chargeur D, habillage F, canon D. Les autres fonctions (`bouche_B`, `coeur_C`, etc.) sont des variantes refusées.
- Rendu, toujours par `rendre.ps1` (verrou partagé) : `& .\armes\52C-catenaire\rendre.ps1 -Sortie rendus\essai -Largeur 1280 -Ech 14 -Vues hero,d1,d2,d3,gauche,joueur`.
- Vues : `hero` (côté droit), `d1` corps, `d2` bouche, `d3` canon. `gauche` et `joueur` : la scène est retournée en miroir, puis l'image est retournée ; ne pas exporter le modèle depuis ces vues.
- Vue `releve` : pas d'image, elle écrit la liste de toutes les pièces avec leurs limites x, y, z. Déjà faite : `rendus/releve/releve.txt`.
- Repère Blender : bouche vers **+X**, haut **+Z**, côté droit vers **-Y**, côté gauche (le plus vu en jeu) vers **+Y**. L'arme va d'environ x = 0,17 à 6,66 et z = -1,52 à 1,02.

## Images validées (`rendus/final-complet/`)

- `hero.png`, `joueur.png` et `planche-finale.png` : montrées à l'utilisateur pour la validation.
- `gauche.png`, `d1.png`, `d2.png`, `d3.png` : les mêmes vues que dans la planche, en grand.

## Pièces qui peuvent bouger

Rien n'est animé. Les axes viennent du modèle ; les mouvements sont des propositions, **pas encore validées** par l'utilisateur. Les noms Blender se répètent (`.001`, `.002`…) : repérer les pièces par nom et position.

| Pièce | Objets | Axe | Mouvement proposé |
|---|---|---|---|
| Grande dynamo, une par côté | 7 `bras`, leurs bobines `ondule`, `collecteur` et ses crans, `moyeu` | rotation autour de **Y**, centre (3,165 ; ±0,30 ; 0,20), rayon 0,37 | tourne au tir, puis ralentit |
| Petite dynamo, une par côté | 5 `bras` et les mêmes pièces | rotation autour de **Y**, centre (3,765 ; ±0,35 ; -0,285), rayon 0,19 | tourne plus vite que la grande, dans l'autre sens |
| Bras du pantographe, haut et bas | 2 `tige`, 4 `griffe` au total, `isolateur` et `barrette` de la bouche, axe du genou, 2 `ressort` par bras | rotation autour de **Y**, pivots (5,06 ; 0 ; ±0,48). Genoux en (5,50 ; 0 ; ±0,80) | les griffes s'écartent au tir, les ressorts les ramènent |
| Fusibles, 3 par côté | `culot`, `cartouche`, `tete`, `poignee`, 2 `anneau` | glissent sur l'axe incliné (-0,46 ; 0 ; 0,888). Bases en x = 2,215 / 2,423 / 2,631, y = ±0,235, z = -0,01 | on les tire par l'anneau au rechargement |
| Interrupteur, un par côté | `cable`, vers (1,73 ; ±0,38 ; -0,25) | rotation autour de **Y** | bascule au rechargement |
| Détente | `detente` | rotation autour de **Y**, haut vers (2,75 ; 0 ; -0,64) | |

Les couronnes des dynamos (`couronne`, `ecrou`, `fond lumineux`) restent fixes, comme les brides des fusibles.

Prises de main : droite dans la poignée de la crosse évidée, vers (2,0 ; 0 ; -1,05) ; gauche sous le transformateur (`cuve`), vers (4,5 ; 0 ; -1,1).
Visée : hausse sur le bloc avant, x = 3,6 à 4,05, z = 0,67 à 0,8. Il n'y a pas de guidon : la ligne de visée passe dans l'ouverture entre les griffes.

## Verre et lumière

- **Verre** : `cartouche` (6). Le premier fusible de chaque côté, celui de l'arrière, est grillé : verre noir, sans éclair. C'est voulu.
- **Vitre claire** de la cabine : boîte bleutée peu lumineuse derrière 4 barreaux, vers (1,59 ; ±0,36 ; 0,24).
- **Voyant rouge** : vers (3,90 ; ±0,36 ; 0,13).
- **Fond bleu nuit** des dynamos : `fond lumineux`, lueur très faible.
- **Éclairs** (`foudre`, `gaine`) et lampes `lueur` : servent au rendu, à refaire en effets Roblox. Il y en a à trois endroits seulement : dans les fusibles, entre les deux dynamos de chaque côté, dans la bouche.
- Bleu des éclairs : cœur presque blanc, gaine en RVB linéaire proche de (0,05 ; 0,25 ; 1).
- **Pas d'éclairs ni de fissures lumineuses sur les tôles** : demande de l'utilisateur. Les tôles sont noires, avec les tiges de laiton en relief (`coup de fouet`).

## Tir

- Départ de l'éclair : pointe de l'électrode, (5,66 ; 0 ; 0). Il rejoint les 4 pointes de griffes vers (6,62 ; ±0,17 ; ±0,30), puis part vers +X depuis (6,6 ; 0 ; 0).

Idées, pas encore validées par l'utilisateur :

1. Les dynamos s'emballent, l'arc entre elles s'épaissit, puis l'éclair part de la bouche et saute d'un ennemi à l'autre.
2. Les fusibles s'éteignent un à un avec les munitions.
3. Rechargement : on arrache les fusibles grillés par leur anneau, on en remet des neufs, on bascule l'interrupteur et les dynamos repartent.

## À savoir pour la conversion

- 694 objets et environ 420 000 triangles : à simplifier fortement. Il y a des courbes (`griffe`, `coup de fouet`, `ressort`, `poignee`, `crosse evidee`) et des textes à convertir en maillage, et des biseaux à appliquer.
- `deux_cotes()` copie à gauche tout ce qui n'existe qu'à droite. 285 objets ont donc une échelle négative en Y : appliquer l'échelle et recalculer les normales.
- Les textes (« M 4 », « 72 V », « DIR. PORTE EST », « 750 V », « I/O ») se lisent dans le bon sens des deux côtés : ne pas refaire un côté par simple miroir. Polices Windows Impact et Bahnschrift, à cuire dans les textures.
- Les matières dépendent de la position dans la scène : cuire les textures avec l'arme à sa place d'origine.
