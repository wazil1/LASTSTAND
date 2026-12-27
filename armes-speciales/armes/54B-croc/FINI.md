# Croc (54B, gel) : arme validée

L'utilisateur a validé l'arme entière le 26 décembre 2026. À lire sans modifier ce dossier. La conversion Roblox a été faite ensuite : voir `../../roblox/`.

## Script et vues

- Modèle : `arme.py` (assemblage) et `commun/` (une partie par fichier). Tout est généré par `p54B()`, sans fichier `.blend`.
- Versions retenues, écrites en dur en haut de `arme.py` : `CROC='C'`, `GLACE='E'`, `BOUCHE='A'`, `CORPS='C'`, `CROSSE='C'`, `FINI='A'`. Les autres variantes des fichiers `commun/` sont des essais non retenus.
- Rendu, toujours par `rendre.ps1` (verrou partagé) : `& .\armes\54B-croc\rendre.ps1 -Sortie "rendus\essai" -Largeur 1280 -Ech 14 -Vues hero,d1,d2,d3,d4,d5`. La variable d'environnement `PARTIE` doit être vide.
- Vues : `hero` (côté droit), `d1` corps, `d2` bouche, `d3` tambour, `d4` face, `d5` crosse, `d6` canons.
- `gauche` et `joueur` : à rendre dans un dossier à part. La scène y est retournée en miroir puis l'image est retournée ; ne pas exporter le modèle depuis ces vues.
- Repère Blender : bouche vers +X, haut vers +Z, côté droit vers -Y. Longueur d'environ 7,5 unités (x de 0,1 à 7,8), hauteur de -1,9 à 0,8.

## Images validées (`rendus/p7-final/`)

- `croc-final.png` : planche montrée à l'utilisateur (droite, gauche, joueur, bouche).
- `hero.png`, `d1.png` à `d5.png`, `cote-gauche/gauche.png`, `cote-gauche/joueur.png`.
- `cote-gauche/d3.png` : tambour vu de gauche, mais en miroir (image de contrôle).

## Pièces qui peuvent bouger

Rien n'est animé. Les axes et positions viennent du modèle ; les mouvements sont des propositions, à faire valider par l'utilisateur. Les noms Blender sont répétés (`.001`, `.002`…) : repérer les pièces par nom et position.

| Pièce | Objets | Axe ou trajet | Mouvement proposé |
|---|---|---|---|
| Volant du compresseur, un par côté | `volant`, `bras`, `moyeu` et son boulon, à y = ±0,30 | rotation autour de Y, centre (2,46 ; -0,02) en x, z | tourne au tir, puis ralentit |
| Bielle, une par côté | `bielle`, boulon de manivelle en (2,57 ; 0,06), `axe` en (2,93 ; 0,02) | la manivelle suit le volant (rayon 0,14) ; l'axe glisse selon X | suit le volant |
| Deux chiens | `chien`, `strie` associées, à y = ±0,15 | rotation autour de Y, pied vers (2,03 ; 0,33) | s'arment puis tombent, un par canon |
| Deux détentes | `detente` | rotation autour de Y, haut en (2,98 ; -0,46) et (3,12 ; -0,46) | une par canon |
| Tambour de glace | `disque de glace`, `jante`, `entretoise`, `griffe`, `pointe`, `cran` et leurs boulons, `chair`, `nuage`, `felure`, `bulle` | centre (4,08 ; 0 ; -1,11), rayon 0,59 | sort vers le bas ou le côté au rechargement ; la boucle de l'esse passe dessous |
| Aiguille du manomètre, côté droit seulement | petite boîte rouge, centre (3,20 ; -0,44 ; 0,36) | rotation autour de Y | baisse avec les munitions |

Le croc avant (`esse`, `fourche`, `branche`) est fixe : une branche de chaque côté, rien devant les canons. C'est une demande de l'utilisateur, à respecter.

## Glace, verre et lumière

- Glace transparente : `disque de glace` ; glaçons `glacon` et `stalactite` sous les canons et le tambour.
- Dans le tambour : une main de zombie contre chaque vitre (`chair`, plus sa copie en miroir), un nuage blanc bleuté légèrement lumineux (`nuage`), des fêlures (`felure`), des bulles.
- Les mains doivent rester lisibles des deux côtés : c'est la pièce vedette, et le joueur voit surtout le côté gauche.
- Lumières `lueur` : une au centre du tambour, une sous le tambour, une faible au fond de chaque canon. Couleur bleu froid (0,25 ; 0,65 ; 1).
- Fond des canons : disque `froid au fond` bleu, à x = 5,75.
- Aucun verre à part le tambour ; le cadran du manomètre est opaque.
- Givre : il est dans les matières, pas dans la géométrie. Il dépend de la position X dans la scène : cuire les textures avec l'arme à sa place d'origine.

## Effets de tir

Aucun effet n'est modélisé ni validé. Propositions :

- Sorties des canons : (6,75 ; 0 ; 0,26) et (6,75 ; 0 ; -0,17), direction +X.
- Au tir : souffle de givre blanc bleuté et éclats de glace, avec un flash bleu froid plutôt qu'orange.
- Après le tir : vapeur froide qui coule de la mâchoire et des canons, lueur du tambour qui faiblit puis remonte.

## À savoir pour la conversion


- Environ 690 objets, avec biseaux, courbes, remaillages et un perçage booléen : tout appliquer avant de simplifier. Le nombre de triangles n'a pas été mesuré.
- Les copies du côté gauche ont une échelle négative en Y : appliquer l'échelle et recalculer les normales.
- Les plaques « HALLES N°3 » existent des deux côtés et se lisent dans le bon sens ; ne pas refaire un côté par simple miroir.
- Textes : polices Windows Impact et Bahnschrift, à cuire dans les textures.
