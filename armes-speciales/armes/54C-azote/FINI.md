# Azote (54C, givre) : arme validée

L'utilisateur a validé l'arme entière le 26 décembre 2026, puis le côté gauche complété le même jour. À lire sans modifier ce dossier. La conversion Roblox a été faite ensuite : voir `../../roblox/`.

Le côté gauche du corps était vide sur la première version. L'utilisateur a ensuite choisi de le remplir : le corps `F` porte les mêmes pièces des deux côtés. C'est la version à convertir.

## Script et vues

- Modèle : `arme.py`, fonction `harpon()`, avec `commun/` et `outils/plugins.py`. Pas de fichier `.blend`.
- Version validée, dans `CHOIX` : `tete='B'`, `reservoir='D'`, `canon='I'`, `corps='F'`, `poignees='G'`, `camo='A'`. Les autres lettres sont des essais non retenus. `corps_F` appelle `corps_E` puis copie ses pièces à gauche : garder les deux fonctions.
- Rendu, toujours par `rendre.ps1` (verrou partagé) : `& .\armes\54C-azote\rendre.ps1 -Sortie rendus\essai -Largeur 1920 -Ech 48 -Vues hero`.
- Vues : `hero` (arme entière, côté droit), `pG` (poignées), `gauche` (côté gauche) et `joueur` (de derrière, côté gauche).
- `gauche` et `joueur` retournent la scène en miroir : ne pas exporter le modèle depuis ces vues.
- Repère Blender : bouche vers +X, haut vers +Z, côté droit vers -Y. Axe du canon à z = 0,10. Longueur d'environ 7,8 unités.

## Images validées

- `rendus/v2-final3/` : version finale, `hero.png` (droite), `gauche.png` et `joueur.png`.
- `rendus/v2-propose-gauche/` : images sur lesquelles l'utilisateur a choisi le côté gauche.
- `rendus/v2-final2/pG.png` : poignées, inchangées depuis (le corps y est l'ancien).
- Les `rendus/v2-choix*/planche.png` montrent les 4 choix de chaque partie, pas l'arme finale.
- `rendus/v2-controle-gauche/` : ancien côté gauche vide, à ne pas suivre.

## Pièces qui peuvent bouger

Rien n'est animé. Les positions viennent du script ; les mouvements sont des propositions, à faire valider par l'utilisateur. Des noms Blender se répètent : repérer les pièces par nom et position. Volant, pistons, engrenage et manomètre existent des deux côtés : même x et z, y opposé. Les deux côtés doivent bouger ensemble.

| Pièce | Position (x ; y ; z) | Axe ou trajet | Mouvement proposé |
|---|---|---|---|
| Volant du compresseur et son maneton | centre (2,96 ; -0,15 ; 0,075) | rotation autour de Y | tourne au tir, puis ralentit |
| Deux pistons et bielles (`piston`, `bielle`) | partent de (2,96 ; -0,13 ± 0,03 ; 0,075) | glissent selon (±0,80 ; 0 ; 0,60) | vont et viennent avec le volant |
| Engrenage en laiton, derrière | centre (2,96 ; 0,05 ; 0,075), rayon 0,20 | rotation autour de Y | suit le volant |
| Détente (`detente`) | haut vers (3,17 ; 0 ; -0,42) | rotation autour de Y | recule au tir |
| Aiguille rouge du manomètre | pivot (3,43 ; -0,36 ; -0,13) | rotation autour de Y | baisse avec les munitions |
| Bout de corde sous la poignée avant | accroche vers (3,92 ; 0 ; -1,40) | libre | se balance |

La poignée avant est fixe. Elle penche avec le bas vers le tireur : c'est une demande de l'utilisateur, à respecter.

## Verre, glace et lumière

- **Réservoir arrière** : verre et azote liquide sous une cage, de (0,40 ; 0 ; 0,42) à x = 2,38, rayon 0,235. Le liquide (`azote liquide`) est lumineux.
- **Cœur du canon** : tube de verre sous les spires, de x = 3,75 à 5,90, rayon 0,185, avec le même liquide lumineux dedans.
- **Pointe de glace** dans la tête : de (6,40 ; 0 ; 0,10) à x = 7,82, cœur lumineux.
- **Glaçons et cristaux** : sous le canon et sous le rail. Les cristaux ont un cœur lumineux.
- **Neige** : manchons de neige en géométrie sur le canon ; ailleurs, elle est seulement dans les matières (`camo('A')`).
- Le cadran du manomètre est opaque.

## Effets de tir

Aucun effet n'est modélisé ni validé. Propositions :

- **Départ du tir** : trois petites buses en laiton au bout x = 6,80, en (y ; z) = (-0,23 ; 0,17), (0,05 ; -0,13) et (0,18 ; 0,26), direction +X.
- **Au tir** : jet d'azote blanc bleuté et éclats de glace, lueur bleu froid sur la pointe.
- **Après le tir** : vapeur froide qui coule des spires et des glaçons ; la lueur du réservoir baisse avec les munitions.

## À savoir pour la conversion


- 355 objets, avec biseaux et courbes. Nombre de triangles non mesuré.
- Les copies à gauche ont une échelle négative en Y : appliquer l'échelle et recalculer les normales. La plaque « AZOTE » et le manomètre de gauche sont tournés, pas en miroir.
- La neige et le givre dépendent de la position dans la scène et des faces tournées vers le haut : cuire les textures avec l'arme à sa place d'origine.
- Le camo est une couche posée par-dessus la matière : cuire le résultat complet, pas seulement la couleur de base.
- Textes « AZOTE » et « 54 » : à cuire dans les textures, jamais en miroir.
