# 54B Croc : fiche de contrôle (finie)

Montée dans `ServerStorage.Armes`, zéro écart avec le manifeste. Planche regardée : `comparaison.png`, trois vues proches de l'image validée. Vues prises avec l'effet au repos allumé (quatre lampes du module d'effets).

- Pièces : 26, dont 15 mobiles. Points d'attache : 5. Triangles : 42 432.
- Mémoire (plafond calculé, pas une mesure en jeu) : textures **190,2 Mo** pour 50 images distinctes (32 en 1024, 14 en 512, 4 en 256), maillages environ 2,5 Mo (44 672 sommets). Méthode et limites : `controle/rapport.md`.
- Mesure en jeu, arme seule, taille 1, plein cadre, sans effet, sur ce PC : 26 appels de dessin, 60 images par seconde (plafond de l'écran), processeur 10,0 ms contre 8,5 à vide, carte graphique 1,3 ms contre 0,9 à vide.
- Envoyé : 1 modèle et 50 images, approuvés et privés (`envoyes-54B-croc.csv`).
- Images laissées vides exprès : le métal de `glace`, `mains`, `nuage` et `vitre`, entièrement noir.
- Lumière : `froid/reglages-54B-croc.luau`, identique au module `Reglages-54B-croc`, déjà appliqué au modèle. A rappeler si l'arme est remontée. Le tambour en dépend : nuage plus fort et visible des deux faces, mains assombries. Aucune lampe dans ces réglages : le module d'effets les pose.

## Regardé de près

- Tambour : main sombre sur nuage clair, lisible à droite et à gauche. Aucune couche transparente mal triée dans les vues prises.
- Croc avant fixe, rien devant les canons. Plaque HALLES N°3 lisible de près.
- Pièces mobiles : les 15 tournent sur leur pivot sans se détacher (essai de 25 et 40 degrés).

## Corrigé depuis

- Manomètre : l'aiguille n'est plus peinte sur le cadran (nouvelles images). Vu de près, pièce `Aiguille` tournée : une seule aiguille.
- Lampe en double au centre du tambour : retirée de mes réglages. Teinte des mains gardée telle quelle, elles restent sombres et lisibles.

## Écarts restants

- Nuage moins plein et moins bleu que l'image : on voit à travers par endroits (pas de réfraction).
- En vue joueur, la main se devine à peine derrière la paroi bleue.
- Métal martelé plus clair que l'image, lames moins bleues. Teinter la pièce ternissait la corde rouge et les lames : annulé.
- Givre des canons un peu plus blanc.
- Traits du cadran crénelés de très près.

## Pas vérifié

- Fluidité avec l'effet : mesurée depuis, voir la relecture plus bas.
- Mémoire réelle en jeu : le compteur de Studio est global et ne la sépare pas.
- Téléphone, éclairage du vrai jeu, arme dans les mains d'un personnage, vrai mouvement des bielles.
## Relecture du 27/12/2026 (contrôle)

- La plaque HALLES N°3 est illisible sur la planche, vue de gauche ; elle ne se lit que de très près.
- Fluidité en jeu, arme en main (échelle 0,3), idées allumées, sur le terrain d'essai, 45 s après la prise en main, vue 1066 x 588. **Au repos : 60 images par seconde, 35 appels de dessin. Pendant 28 tirs en 12 s : 59 images par seconde, 42 appels (pic 46)**, 1 % d'images les plus lentes à 43 images par seconde. Le terrain seul prend 9 de ces appels. Carte graphique : 3,3 à 4,6 ms, sans écart net avec le terrain seul (3,8 ms).
- Ombres, comptées à part : 258 appels de plus quand l'arme est en main, 0 quand elle est retirée.
- Mémoire réelle : pas séparable. Toute la place, les 9 armes de l'Exposition comprises, est restée à 93 Mo de textures et 19 Mo de maillages, avec ou sans l'arme en main.
- L'arme a été tenue et tirée dans l'essai jouable (captures dans `rendus/en-jeu/`).
