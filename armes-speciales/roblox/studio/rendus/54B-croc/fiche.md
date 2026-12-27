# 54B Croc : fiche de contrôle (finie)

Montée dans `ServerStorage.Armes`, zéro écart avec le manifeste. Planche regardée : `comparaison.png`, trois vues proches de l'image validée. Vues prises avec l'effet au repos allumé (quatre lampes du module d'effets).

- Pièces : 26, dont 15 mobiles. Points d'attache : 5. Triangles : 42 432.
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

- Fluidité avec l'effet : la mesure en jeu ci-dessus est sans lui.
- Mémoire propre à l'arme : le compteur de Studio est global et ne la sépare pas.
- Téléphone, éclairage du vrai jeu, arme dans les mains d'un personnage, vrai mouvement des bielles.