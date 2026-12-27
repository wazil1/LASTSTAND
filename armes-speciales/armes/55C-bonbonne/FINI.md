# Bonbonne (55C, acide) : arme validée

L'utilisateur a validé l'arme entière le 26 décembre 2026. À lire sans modifier ce dossier. La conversion Roblox a été faite ensuite : voir `../../roblox/`.

L'arme est devenue une **sarbacane** : on souffle par l'embouchure de laiton, la fléchette sort par la gueule de la vipère. Pas de poignée, pas de détente, pas de crosse : c'est une demande de l'utilisateur.

## Script et vues

- Modèle : `arme.py` et `commun/`. Tout est généré par `p55S()`, sans fichier `.blend`. Copie figée de la version validée : `arme-v20-finale.py` (sans la vue `mesure`, ajoutée ensuite ; la forme est la même).
- Réglages retenus, écrits en dur dans `arme.py` : `ACIDE='C'`, `SERPENT='D'`, `BOUCHE='A'`, `LIAISON='C'`, `SARBA='D'`, `FLECHE='A'`, `PLACE='D'`, `FINITION='D'`. Les autres variantes et les fichiers `arme-v1` à `arme-v19` sont des essais non retenus.
- Rendu, toujours par `rendre.ps1` (verrou partagé) : `& .\armes\55C-bonbonne\rendre.ps1 -Sortie 'rendus\essai' -Largeur 1600 -Ech 24 -Vues @('joueurD','armeD','dosD','d1','d2','d3')`
- Vues : `armeD` côté droit, `dosD` côté gauche, `joueurD` vue en jeu, `d1` gueule et chargeur, `d2` canon, `d3` bouteille. Vraies caméras, aucun miroir.
- Vue `mesure` : écrit `pieces.txt` (nom, nombre, triangles et place de chaque pièce) sans image. Le message « PAS A JOUR : mesure » est normal.
- Repère Blender : bouche vers +X, haut vers +Z, côté droit vers -Y. Axe du canon : y = 0, z = 0. Longueur 6,46 unités (x de 0 à 6,46) ; z de -0,76 (gouttes) à 0,71 (tuyau).

## Images validées (`rendus/v20-finale/`)

- `planche-deux-cotes.png` et `planche-details.png` : les deux planches montrées à l'utilisateur.
- `armeD.png`, `dosD.png`, `joueurD.png`, `d1.png`, `d2.png`, `d3.png` : les mêmes vues, seules.

## Pièces qui peuvent bouger

Rien n'est animé. Les positions viennent du modèle ; les mouvements sont des **propositions**, montrées à l'utilisateur par écrit mais pas en image. Les noms Blender sont répétés (`.001`, `.002`…) : repérer les pièces par nom et position.

| Pièce | Objets | Axe ou trajet | Mouvement proposé |
|---|---|---|---|
| Chargeur, 16 fléchettes | `touffe`, `culot`, `ampoule`, `acide ampoule`, `ecrou fleche`, `embout fleche`, `aiguille`, `venin` (16 de chaque), plus `tambour`, `sangle`, `rivet sangle`, `boucle`, `cuir boucle` ; x de 4,91 à 5,51 | rotation autour de X, centre y = 0, z = 0 | un cran de 22,5° par tir |
| Une fléchette | les 8 objets de même rang | inclinée vers l'extérieur, elle ne passe pas réellement dans la gueule | disparaît du chargeur au tir ; le projectile part de la gueule |
| Anneau complet | le chargeur entier | pas de trajet prévu : le canon le traverse | remplacé au rechargement |
| Mâchoire du bas | `machoire`, `dent bas`, `gencive`, les `dent` et le `palais` du bas, les `goutte`, à x > 5,5 | rotation autour de Y, pivot (5,75 ; 0 ; 0,02) ; ouverte d'environ 40° | petit sursaut au tir, facultatif |

- `couronne`, `disque`, `cone` et `bague` sont ronds et centrés sur l'axe : ils peuvent rester fixes. Le corps du serpent, la bouteille et le tuyau sont fixes.
- **Deux vipères portent les mêmes noms** (`tete`, `machoire`, `oeil`, `palais`, `crochet`…) : celle de la bouteille est à x < 4,6, celle de la gueule à x > 5,5.

## Verre, liquide et lumière

- Verre transparent : `verre bonbonne` (bouteille, teinte verte) et les 16 `ampoule` des fléchettes.
- Liquide : `liquide bonbonne`, surface à z = 0,14, vert acide translucide. Dans Blender c'est un volume qui absorbe et émet de la lumière : à refaire autrement.
- Dans la bouteille : `serpent` et sa tête, `racine`, `radicelle`, `baie`, `bulles`, `collier de bulles`, `coeur`. La tête et les crochets regardent le joueur et doivent rester lisibles à travers le verre : demande de l'utilisateur.
- Lumineux : traits des écailles sur le `tube` (vert (0,24 ; 0,85 ; 0,03), plus forts vers l'avant), `acide ampoule`, `venin` au bout des aiguilles, palais du bas, gorge et `goutte` de la gueule, yeux.
- Une seule lampe sur l'arme : `lueur`, verte (0,30 ; 1 ; 0,06), en (6,08 ; 0 ; -0,01), dans la gueule.

## Effets de tir

Aucun effet n'est modélisé. **Propositions**, écrites à l'utilisateur sans rejet de sa part, mais jamais montrées en image :

- Départ du projectile : gueule, vers (6,2 ; 0 ; 0), direction +X.
- Tirer : le joueur souffle, une fléchette part, le chargeur tourne d'un cran.
- Toucher : la fléchette éclate et laisse une petite flaque d'acide qui ronge les zombies.
- Lumière : les écailles du canon s'allument de l'embouchure vers la gueule à chaque souffle.
- Recharger : le joueur remplace l'anneau de fléchettes ; le venin baisse un peu dans la bouteille.

L'arme se tient à deux mains sur le tube. La pose des mains n'a été ni modélisée ni montrée.

## À savoir pour la conversion


- Mesuré (`rendus/v20-finale/pieces.txt`) : 435 objets, environ 836 000 triangles. Les plus lourds : osier (`brin`, `bord tresse`, `montant`), `rivet sangle` (82 944 à eux seuls), `radicelle`, `racine`, `baie`. Rivets, narines, yeux et baies peuvent être beaucoup simplifiés.
- La gueule, le chargeur et la bouteille sont réduits par leur matrice (0,60 et 0,62) : appliquer l'échelle avant l'export.
- Rouille, laiton et osier dépendent de la position dans la scène ; les traits lumineux du canon aussi. Cuire les textures avec l'arme à sa place d'origine.
- Vedette : la gueule de vipère. Le reste doit rester plus sobre et plus petit qu'elle.
