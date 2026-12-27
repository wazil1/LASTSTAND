# 52A Patin : fiche de contrôle (finie)

Montée dans `ServerStorage.Armes`, zéro écart avec le manifeste. Planche regardée : `comparaison.png` (sans effet), trois vues proches de l'image validée. Effets au repos allumés : `effets-droite.jpg`, `effets-gauche.jpg`.

- Pièces : 17, dont 5 mobiles. Points d'attache : 5.
- **Triangles : 57 272, au-dessus du budget de 30 000.** Rien n'est simplifié.
- Mémoire (plafond calculé, pas une mesure en jeu) : textures **176,9 Mo** pour 40 images distinctes (32 en 1024, 4 en 512, 4 en 256), maillages environ 3,5 Mo (61 298 sommets). Méthode et limites : `controle/rapport.md`.
- Envoyé : 1 modèle et 40 images, approuvés et privés (`envoyes-52A-patin.csv`).
- Lumière : `reglages-52A-patin.luau`, identique au module `Reglages-52A-patin`, déjà appliqué au modèle. À rappeler si l'arme est remontée. Pas de lampe : le module d'effets pose les siennes.
- Caméras de la planche : droite et gauche, focale 60,01 ; joueur, focale 59,4, calée à l'œil sur l'image.

## Fluidité

Mode édition, arme seule, taille 1, plein cadre, vue 810 x 550, sur ce PC, aucun Blender en marche. Script : `elec/Fluidite.luau`.

| Cas | Images/s | 1 % les plus lentes | Processeur | Carte graphique | Script des effets | Appels de dessin (pic) |
|---|---|---|---|---|---|---|
| Vide | 59 | 54 | 9,6 ms | 0,95 ms | - | 2 |
| Sans effet | 60 | 56 | 10,5 ms | 1,64 ms | - | 19 |
| **Effets au repos, 238 bandes** | **60** | **55** | **10,7 ms** | **1,91 ms** | **0,17 ms** | **183 (201)** |
| Repos, qualité basse, 96 bandes | 59 | 55 | 10,4 ms | 1,69 ms | 0,03 ms | 78 (84) |
| Idées et tirs | 59 | 55 | 10,3 ms | 1,87 ms | 0,18 ms | 183 (210) |

- 60 images par seconde est le plafond de l'écran.
- Les 57 272 triangles coûtent environ 0,7 ms de carte graphique ici.
- Les bandes ne coûtent presque rien en temps, mais elles multiplient les appels de dessin par 10. C'est le chiffre à surveiller sur téléphone ou avec plusieurs joueurs.

## Image 54B (Croc) citée par le Patin : normal

- `54B_glace_metal_e3213f8bde6c.png` sert de métal à l'atlas `lueur` du Patin (pièces `Mercure` et `Plasma`).
- L'image de métal du Patin est entièrement noire (256 x 256, métal 0), exactement comme celle de la glace du Croc. `manifeste.py` range une seule fois les images identiques, sous le nom de la première rencontrée. Ce n'est pas une matière partagée par choix, ni une erreur.
- Non envoyée exprès, laissée vide : c'est la seule image manquante. Aucun défaut visible à l'écran sur ces deux pièces.

## Regardé de près

- Aucun éclair sur le rail, à droite, à gauche et en vue joueur, effets au repos. Les éclairs restent dans les trois hublots, l'ampoule et la couronne.
- Pièces mobiles : les 5 tournées de 25 degrés d'un coup, elles restent sur leur pivot. La pompe et son ressort sont faits pour coulisser : ce mouvement-là n'a pas été essayé.

## Écarts restants

- Ampoule moins pleine et plus transparente que l'image : Roblox ne fait pas la réfraction du verre.
- Éclairs plus fins et moins lumineux que l'image, surtout dans les hublots (réglage du module d'effets).
- L'image validée montre aussi de petites étincelles sous le canon, au-dessus de la pompe, et sur les balais du moteur. Le module d'effets les prévoit (groupes `gArchet` et `gBalais`), mais on ne les distingue pas sur les captures au repos.
- Métal du rail un peu plus clair que l'image, arêtes du haut crénelées de loin.

## Pas vérifié

- Tableau de fluidité ci-dessus : fait en mode édition. Mesure en jeu faite depuis, voir la relecture plus bas.
- Téléphone, plusieurs joueurs, éclairage du vrai jeu, arme dans les mains d'un personnage.
- Mémoire réelle en jeu.
- Aspect du tir et des idées : mesurés, pas regardés.

## Relecture du 27/12/2026 (contrôle)

- La vue joueur avec effets a été regardée mais aucune capture n'a été gardée.
- Fluidité en jeu, arme en main (échelle 0,3), idées allumées, sur le terrain d'essai, 45 s après la prise en main, vue 1066 x 588. **Au repos : 60 images par seconde, 220 appels de dessin (pic 236). Pendant 12 tirs en 12 s : 60 images par seconde, 217 appels (pic 237)**, 1 % d'images les plus lentes à 55 images par seconde. Le terrain seul prend 9 de ces appels. Carte graphique : 3,8 à 4,7 ms, contre 3,8 ms pour le terrain seul.
- Ombres, comptées à part : 260 appels de plus quand l'arme est en main, 0 quand elle est retirée.
- Mémoire réelle : pas séparable. Toute la place, les 9 armes de l'Exposition comprises, est montée à 108 Mo de textures au plus, puis redescendue à 88 Mo ; 20 Mo de maillages.
- L'arme a été tenue et tirée dans l'essai jouable (captures dans `rendus/en-jeu/`).
