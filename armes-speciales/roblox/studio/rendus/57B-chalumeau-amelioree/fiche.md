# 57B Chalumeau amélioré : fiche de contrôle (finie)

Monté dans `ServerStorage.Armes`, zéro écart avec le manifeste, revérifié après les nouvelles images de cadran. Planche regardée : `comparaison.png` (sans effet), très proche des images validées. Volets fermés, flamme éteinte : `effets-*.jpg`, identiques à l'arme sans effet, comme prévu. Flamme : `flamme.jpg`, regardée.

- Références : droite `qB5.png` et gauche `qB4.png`, validées. **Joueur : rendu que j'ai fait dans Blender pour comparer (`gravite-feu/original-joueur-57B-chalumeau-amelioree.png`), jamais validé par l'utilisateur.**
- Pièces : 22, dont 18 mobiles. Points d'attache : 4, plus 2 à moi pour les lueurs. Triangles : 23 544.
- Mémoire (plafond calculé, pas une mesure en jeu) : textures **75,8 Mo** pour 18 images distinctes (13 en 1024, 5 en 512), maillages environ 1,2 Mo (20 516 sommets). Méthode et limites : `controle/rapport.md`.
- Envoyé : 1 modèle et 8 images, approuvés et privés (`envoyes-57B-chalumeau-amelioree.csv`). Le reste est partagé avec la base, images de remplacement comprises. Aucune image manquante.
- Lumière : `reglages-57B-chalumeau-amelioree.luau`, identique au module `Reglages-57B-chalumeau-amelioree`, déjà appliqué. À rappeler si l'arme est remontée. Mêmes deux petites lampes de foyer que la base (voir sa fiche), et intérieur des volets renforcé.
- Caméras : les mêmes que la base.

## Métal, réglé au second tour

`SurfaceAppearance.Color` sur la coque et les volets seulement : 0,64 / 0,67 / 0,68. Point de départ : l'essai à 0,72 de studio-controle. Feu, cadrans et bouteilles non touchés.
Moyenne rouge / vert / bleu de l'arme sans le feu, de 0 à 255 (`gravite-feu/clarte.ps1`, autre méthode que celle de studio-controle : chiffres non comparables aux siens).

| Vue | Référence | Avant | Maintenant | Part brûlée : référence / avant / maintenant |
|---|---|---|---|---|
| Droite (validée) | 71/66/81 | 100/90/111 | 74/66/84 | 1 / 6 / 3 % |
| Gauche (validée) | 73/69/76 | 99/92/100 | 73/71/76 | 3 / 8 / 5 % |
| Joueur | 81/87/92 | 115/114/112 | 84/86/86 | 5 / 11 / 6 % |

## Fluidité

Mode édition, arme seule, taille 1, plein cadre, vue 810 x 550, sur ce PC, aucun Blender en marche avant ni après. Script : `gravite-feu/FluiditeNeuve.luau` (copie de `elec/Fluidite.luau`, effets lus à neuf, cas « tir seul » en plus).

| Cas | Images/s | 1 % les plus lentes | Processeur | Carte graphique | Script des effets | Appels de dessin (pic) |
|---|---|---|---|---|---|---|
| Vide | 60 | 55 | 8,9 ms | 0,95 ms | - | 2 |
| Sans effet | 59 | 54 | 9,4 ms | 1,30 ms | - | 24 |
| **Effets au repos** | **60** | **56** | **9,4 ms** | **1,30 ms** | **0 ms** | **24 (24)** |
| Repos, qualité basse | 60 | 55 | 9,3 ms | 1,30 ms | 0 ms | 24 (24) |
| **Flamme, sans les idées** | **59** | **55** | **10,2 ms** | **1,93 ms** | **0,01 ms** | **85 (85)** |
| Flamme et idées | 60 | 56 | 10,4 ms | 1,86 ms | 0,12 ms | 85 (85) |

Mesures faites avant le réglage du métal, qui ne change qu'une couleur ; pas refaites depuis.

60 images par seconde est le plafond de l'écran. La flamme multiplie les appels de dessin par 3,5 (43 bandes) : à surveiller sur téléphone ou à plusieurs.

## Regardé

- Dégradé de chauffe (paille, violet, bleu) au bon endroit à droite, à gauche et en vue joueur.
- « 57 » lisible des deux côtés, manomètres en place.

## Écarts restants

- Reflets encore presque blancs au-dessus de la trappe, là où l'image reste violette.
- Couleurs un peu plus sombres à gauche, à cause de l'éclairage de la vitrine.
- Feu un peu plus contrasté que l'image.
- Flamme : mêmes petites encoches sombres que la base, aux jonctions de l'hélice (module d'effets).

## Pas vérifié

- Mesure et aspect en vrai jeu : tout est fait en mode édition.
- Téléphone, plusieurs joueurs, éclairage du vrai jeu, arme dans les mains d'un personnage.
- Mémoire réelle en jeu.
- Idées du module sur cette version : mesurées, pas regardées.
- Aiguille tournée : essayée sur la base seulement, qui partage la même image de cadran.
## Relecture du 27/12/2026 (contrôle)

- L'arme a été tenue et tirée dans l'essai jouable, sans capture gardée ; les mesures restent celles du mode édition.
