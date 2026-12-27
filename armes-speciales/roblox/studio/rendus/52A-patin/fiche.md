# 52A Patin : fiche de contrôle (finie)

Montée dans `ServerStorage.Armes`, zéro écart avec le manifeste. Planche regardée : `comparaison.png` (sans effet), trois vues proches de l'image validée. Effets au repos allumés : `effets-droite.jpg`, `effets-gauche.jpg`.

- Pièces : 17, dont 5 mobiles. Points d'attache : 5.
- **Triangles : 57 272, au-dessus du budget de 30 000.** Rien n'est simplifié.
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

- Mesure en vrai jeu : faite en mode édition, pour ne pas toucher à `EssaiArme`.
- Téléphone, plusieurs joueurs, éclairage du vrai jeu, arme dans les mains d'un personnage.
- Mémoire propre à l'arme.
- Aspect du tir et des idées : mesurés, pas regardés.
