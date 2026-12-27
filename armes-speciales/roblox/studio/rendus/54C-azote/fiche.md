# 54C Azote : fiche de contrôle (finie)

Montée dans `ServerStorage.Armes`, zéro écart avec le manifeste. Planche regardée : `comparaison.png`, trois vues très proches de l'image validée. Vues prises avec l'effet au repos allumé (trois lampes du module d'effets).

- Pièces : 17, dont 6 mobiles. Points d'attache : 7. Triangles : 35 102.
- Mémoire (plafond calculé, pas une mesure en jeu) : textures **164,9 Mo** pour 37 images distinctes (29 en 1024, 8 en 512), maillages environ 2,2 Mo (38 545 sommets). Méthode et limites : `controle/rapport.md`.
- Mesure en jeu, arme seule, taille 1, plein cadre, sans effet, sur ce PC : 17 appels de dessin, 60 images par seconde (plafond de l'écran), processeur 9,0 ms contre 8,5 à vide, carte graphique 1,0 ms contre 0,9 à vide.
- Envoyé : 1 modèle et 37 images, approuvés et privés (`envoyes-54C-azote.csv`).
- Images laissées vides exprès : le métal de `glace` et de `lueur`, entièrement noir.
- Lumière : `froid/reglages-54C-azote.luau`, identique au module `Reglages-54C-azote`, déjà appliqué au modèle. A rappeler si l'arme est remontée.

## Regardé de près

- Réservoir : liquide bleu, cage et sangles nets des deux côtés. Plaque AZOTE lisible des deux côtés.
- Poignée avant penchée, bout de corde en place.
- Pièces mobiles : les 6 tournent sur leur pivot sans se détacher (essai de 25 degrés). Une seule aiguille par cadran.

## Écarts restants

- Givre et neige plus blancs que l'image sous la lumière de la vitrine, surtout en vue joueur : le détail s'y perd. Lumière commune à toutes les armes, non modifiée.
- Disques blancs du canon un peu plus bleus que l'image, sous les lampes du module d'effets.
- Pointe de glace plus transparente et plus sombre : pas de réfraction dans Roblox.
- Gravure de la lame du bas presque effacée par la lumière à gauche. Celle du haut est lisible.
- « 54 » sur la crosse peu lisible de loin.

## Pas vérifié

- Fluidité avec l'effet : mesurée depuis, voir la relecture plus bas.
- Mémoire réelle en jeu : le compteur de Studio est global et ne la sépare pas.
- Téléphone, éclairage du vrai jeu, arme dans les mains d'un personnage, vrai mouvement des pistons.
## Relecture du 27/12/2026 (contrôle)

- « Trois vues très proches » était trop flatteur : en vue joueur, 29 % de la partie claire de l'arme est brûlée (blanc pur), contre 1 % sur l'image validée.
- Fluidité en jeu, arme en main (échelle 0,3), idées allumées, sur le terrain d'essai, 45 s après la prise en main, vue 1066 x 588. **Au repos : 60 images par seconde, 26 appels de dessin. Pendant le tir (36 appuis en 12 s, rechargements compris) : 60 images par seconde, 37 appels (pic 38)**, 1 % d'images les plus lentes à 55 images par seconde. Le terrain seul prend 9 de ces appels. Carte graphique : 3,5 à 4,6 ms, sans écart net avec le terrain seul (3,8 ms).
- Ombres, comptées à part : environ 240 appels de plus quand l'arme est en main, 0 quand elle est retirée.
- Mémoire réelle : pas séparable. Toute la place, les 9 armes de l'Exposition comprises, est montée à 105 Mo de textures au plus, puis redescendue à 87 Mo ; 20 Mo de maillages.
- L'arme a été tenue et tirée dans l'essai jouable (captures dans `rendus/en-jeu/`).
