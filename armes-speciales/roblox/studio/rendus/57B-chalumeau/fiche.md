# 57B Chalumeau : fiche de contrôle (finie)

Monté dans `ServerStorage.Armes`, zéro écart avec le manifeste, revérifié après les nouvelles images de cadran. Planche regardée : `comparaison.png` (sans effet). Volets fermés, flamme éteinte : `effets-*.jpg`, identiques à l'arme sans effet, comme prévu. Flamme : `flamme.jpg`.

**Deux références sur trois n'ont jamais été validées par l'utilisateur** :

- droite : image validée `oA5.png` ;
- gauche : rendu du modèle d'origine (`roblox/57B-chalumeau/rendus/originalgauche.png`) ;
- joueur : rendu que j'ai fait dans Blender pour comparer (`gravite-feu/original-joueur-57B-chalumeau.png`). Cadrage serré : on y voit l'arrière, les bouteilles et le manomètre, pas le feu.

- Pièces : 22, dont 18 mobiles. Points d'attache : 4, plus 2 à moi pour les lueurs. Triangles : 23 544.
- Mémoire (plafond calculé, pas une mesure en jeu) : textures **75,8 Mo** pour 18 images distinctes (13 en 1024, 5 en 512), maillages environ 1,2 Mo (20 420 sommets). Méthode et limites : `controle/rapport.md`.
- Envoyé : 1 modèle et 18 images, approuvés et privés (`envoyes-57B-chalumeau.csv`), plus les 4 images de remplacement du chef. Aucune image manquante.
- Lumière : `reglages-57B-chalumeau.luau`, identique au module `Reglages-57B-chalumeau`, déjà appliqué. À rappeler si l'arme est remontée.
- **Deux petites lampes orange dans le foyer** (`LueurFoyer`, `LueurFoyer2`), sans ombre, portée 1,55 et 1,45. Sans elles, le bord des ouïes et la bouche restent noirs alors que l'image les montre orange. Le module d'effets n'a de lampe que pendant la flamme, donc rien ne compte deux fois au repos. Pendant la flamme, les quatre s'ajoutent : aucun excès visible sur `flamme.jpg`.
- Caméras : `gravite-feu/cameras.luau`, focales 83,93 (droite), 77,22 (gauche), 26 (joueur).

## Métal, réglé au second tour

`SurfaceAppearance.Color` sur la coque et les volets seulement : 0,67 / 0,69 / 0,71. Point de départ : l'essai à 0,72 de studio-controle. Feu, cadrans et bouteilles non touchés.
Moyenne rouge / vert / bleu de l'arme sans le feu, de 0 à 255 (`gravite-feu/clarte.ps1`, autre méthode que celle de studio-controle : chiffres non comparables aux siens).

| Vue | Référence | Avant | Maintenant | Part brûlée : référence / avant / maintenant |
|---|---|---|---|---|
| Droite (validée) | 87/91/92 | 118/121/123 | 91/95/99 | 3 / 14 / 8 % |
| Gauche | 82/87/90 | 105/109/113 | 78/84/88 | 3 / 8 / 5 % |
| Joueur | 85/96/102 | 113/118/120 | 85/91/95 | 4 / 11 / 5 % |

## Fluidité

Mode édition, arme seule, taille 1, plein cadre, vue 810 x 550, sur ce PC, aucun Blender en marche avant ni après. Script : `gravite-feu/FluiditeNeuve.luau` (copie de `elec/Fluidite.luau`, effets lus à neuf, cas « tir seul » en plus).

| Cas | Images/s | 1 % les plus lentes | Processeur | Carte graphique | Script des effets | Appels de dessin (pic) |
|---|---|---|---|---|---|---|
| Vide | 60 | 55 | 9,2 ms | 0,95 ms | - | 2 |
| Sans effet | 60 | 55 | 9,8 ms | 1,30 ms | - | 24 |
| **Effets au repos** | **59** | **54** | **9,4 ms** | **1,30 ms** | **0 ms** | **24 (24)** |
| Repos, qualité basse | 60 | 55 | 9,4 ms | 1,30 ms | 0 ms | 24 (24) |
| **Flamme, sans les idées** | **59** | **55** | **10,2 ms** | **1,90 ms** | **0,01 ms** | **85 (85)** |
| Flamme et idées | 59 | 55 | 10,5 ms | 1,86 ms | 0,12 ms | 85 (85) |

Mesures faites avant le réglage du métal, qui ne change qu'une couleur ; pas refaites depuis.

60 images par seconde est le plafond de l'écran. La flamme multiplie les appels de dessin par 3,5 (43 bandes) : à surveiller sur téléphone ou à plusieurs.

## Regardé de près

- **Seul le feu est coloré** : coque, pontets et bouteilles gris à droite, à gauche et en vue joueur. Seul le trait de l'aiguille est rouge, comme sur l'image.
- Aiguille gauche tournée de 90 degrés : une seule visible, elle pivote au centre. Essai fait sur une copie, l'arme rangée n'a pas bougé. L'aiguille droite n'a pas été tournée.
- « 57 » lisible sur la bouteille, à l'endroit des deux côtés.

## Écarts restants

- Feu un peu plus contrasté que l'image, et ouïe arrière gauche un peu plus sombre.
- Reflets encore plus durs et plus blancs que l'image, surtout autour de la trappe.
- Gauche et joueur : l'éclairage de la vitrine n'est pas celui du rendu, donc les reflets ne tombent pas au même endroit. La forme et les détails correspondent.
- **Flamme : petites encoches sombres aux jonctions des bandes de l'hélice** (module d'effets).
- **Première flamme de la partie : plaques orange et blanches pendant quelques secondes**, le temps que les images arrivent. Les charger d'avance dans le jeu.

## Pas vérifié

- Mesure et aspect en vrai jeu : tout est fait en mode édition.
- Téléphone, plusieurs joueurs, éclairage du vrai jeu, arme dans les mains d'un personnage.
- Mémoire réelle en jeu.
- Idées du module (`tourbillon`, `ouies`, `detente`) : mesurées, pas regardées.
## Relecture du 27/12/2026 (contrôle)

- L'arme a été tenue et tirée dans l'essai jouable (captures dans `rendus/en-jeu/`) ; les mesures de fluidité restent celles du mode édition.
