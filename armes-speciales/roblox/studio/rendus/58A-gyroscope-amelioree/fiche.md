# 58A Gyroscope amélioré : fiche de contrôle (finie)

Monté dans `ServerStorage.Armes`, zéro écart avec le manifeste, revérifié après les nouvelles images de cadran. Planche regardée : `comparaison.png` (sans effet), trois vues proches des images validées. Effets au repos : `effets-droite.jpg`, `effets-gauche.jpg`, `effets-joueur.jpg`.

- Pièces : 39, dont 25 mobiles. Points d'attache : 6. **Triangles : 34 904, au-dessus du budget de 30 000.** Rien n'est simplifié.
- Mémoire (plafond calculé, pas une mesure en jeu) : textures **186,2 Mo** pour 41 images distinctes (33 en 1024, 8 en 512), maillages environ 2,2 Mo (39 710 sommets). Méthode et limites : `controle/rapport.md`.
- Envoyé : 1 modèle et 33 images, approuvés et privés (`envoyes-58A-gyroscope-amelioree.csv`), plus les 4 images de remplacement du chef. Le reste vient du Gyroscope normal.
- Images manquantes voulues : `58A_courant_metal` et `58A_disque_metal`, entièrement noires.
- Lumière : `reglages-58A-gyroscope-amelioree.luau`, identique au module `Reglages-58A-gyroscope-amelioree`, déjà appliqué. À rappeler si l'arme est remontée. **Aucune lampe** : le module d'effets pose les siennes.
- Caméras : `gravite-feu/cameras.luau`, focales 47,75 (droite), 48,34 (gauche), 47,32 (joueur).

## Fluidité

Mode édition, arme seule, taille 1, plein cadre, vue 810 x 550, sur ce PC, aucun Blender en marche avant ni après. Script : `gravite-feu/FluiditeNeuve.luau` (copie de `elec/Fluidite.luau`, effets lus à neuf, cas « tir seul » en plus).

| Cas | Images/s | 1 % les plus lentes | Processeur | Carte graphique | Script des effets | Appels de dessin (pic) |
|---|---|---|---|---|---|---|
| Vide | 60 | 56 | 8,9 ms | 0,91 ms | - | 2 |
| Sans effet | 60 | 56 | 9,7 ms | 1,53 ms | - | 41 |
| **Effets au repos** | **60** | **56** | **9,8 ms** | **1,66 ms** | **0,03 ms** | **41 (41)** |
| Repos, qualité basse | 59 | 56 | 9,8 ms | 1,67 ms | 0,03 ms | 41 (41) |
| Tir sans les idées | 60 | 56 | 9,9 ms | 1,77 ms | 0,03 ms | 41 (46) |
| Idées et tirs | 60 | 55 | 10,2 ms | 2,02 ms | 0,10 ms | 43 (47) |

60 images par seconde est le plafond de l'écran. Cette arme n'utilise aucune bande lumineuse. La qualité basse n'allège rien ici.

## Regardé de près

- « DANGER DE MORT », « 058 » et le jeton « 58 » nets, à l'endroit, à droite ; « DANGER DE MORT » et « 058 » aussi à gauche.
- Cadrans : une seule aiguille, y compris tournée de 25 degrés à gauche. Le quart de tour n'a été fait que sur le Gyroscope normal, par le chef.
- Les 25 pièces mobiles tournées de 25 degrés d'un coup : celles qu'on voit de gauche restent sur leur pivot.
- Matière du tube et disque visibles des deux côtés.
- Une seule poignée, griffes fixes (dans le modèle comme dans le module d'effets).

## Écarts restants

- Lueurs un peu plus violettes et moins lavande que l'image, filaments un peu plus unis. Déjà corrigé en partie par les réglages.
- Fissures un peu plus larges et plus douces que l'image.
- Sans effet, les anneaux n'ont pas leurs reflets roses : ils viennent des lampes du module et reviennent avec lui.
- **Vue joueur avec effets : l'intérieur du tube devient rose vif**, plus que sur l'image. C'est la lampe `Lueur_Tube` du module d'effets (force 1,2), pas les réglages.
- Bras légèrement anguleux, métal un peu plus clair que l'image.
- Fissures de droite répétées à gauche (écart connu de `LIVRAISON.md`).

## Pas vérifié

- Mesure et aspect en vrai jeu : tout est fait en mode édition.
- Téléphone, plusieurs joueurs, éclairage du vrai jeu, arme dans les mains d'un personnage.
- Mémoire réelle en jeu.
- Aspect du tir et des idées sur cette version : mesurés, pas regardés.
## Relecture du 27/12/2026 (contrôle)

- La petite lueur rouge du voyant manque sur le modèle au repos, comme sur le Gyroscope normal (elle n'apparaît qu'avec l'effet de tir).
- L'arme a été tenue et tirée dans l'essai jouable, sans capture gardée ; les mesures restent celles du mode édition.
