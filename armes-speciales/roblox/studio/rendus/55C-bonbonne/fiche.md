# 55C Bonbonne : fiche de contrôle (finie)

Montée dans `ServerStorage.Armes`, zéro écart avec le manifeste, revérifié après les réglages. Planche regardée : `comparaison.png` (sans effet), trois vues proches des images validées. Effets au repos, idées éteintes : `effets-droite.jpg`, `effets-gauche.jpg`, `effets-joueur.jpg`.

- Pièces : 28, dont 18 mobiles. Points d'attache : 6. **Triangles : 44 266, au-dessus du budget de 30 000.** Rien n'est simplifié.
- Mémoire (plafond calculé, pas une mesure en jeu) : textures **159,6 Mo** pour 42 images distinctes (26 en 1024, 16 en 512), maillages environ 2,5 Mo (43 613 sommets). Méthode et limites : `controle/rapport.md`.
- Envoyé : 1 modèle (<numero>), 42 images et `venin_goutte.png`, une seule fois, approuvés et protégés (`envoyes-55C-bonbonne.csv`).
- Laissées vides exprès : `58A_disque_metal` et `58A_courant_metal`, le métal noir de `fond`, `contenu`, `vitre` et `osier`.
- `Fond` : `DoubleSided` désactivé. Ni poignée, ni détente, ni crosse.
- Lumière : `reglages-55C-bonbonne.luau`, identique au module `Reglages-55C-bonbonne`, déjà appliqué. À rappeler si l'arme est remontée. **Aucune lampe** : le module d'effets pose la sienne.
- Ces réglages assombrissent aussi trois matières (contenu, fond et chargeur) avec `SurfaceAppearance.Color`. Sans cela, la petite vipère du bocal sort presque blanche : le venin n'absorbe pas la lumière dans Roblox.
- Caméras : `controle/cameras-55C.md`, focales 85,98 (droite), 86,50 (gauche), 24 (joueur). En vue joueur, le panneau de fond de la vitrine a été mis derrière l'arme.

## Fluidité

Mode édition, arme seule, taille 1, plein cadre, vue 810 x 550, sur ce PC, aucun Blender en marche. Même méthode que `elec/Fluidite.luau`.

| Cas | Images/s | 1 % les plus lentes | Processeur | Carte graphique | Script des effets | Appels de dessin (pic) |
|---|---|---|---|---|---|---|
| Vide | 59 | 31 | 9,0 ms | 0,89 ms | - | 2 |
| Sans effet | 60 | 54 | 9,5 ms | 1,38 ms | - | 30 |
| **Effets au repos** | **60** | **55** | **9,6 ms** | **1,44 ms** | **0 ms** | **30 (30)** |
| Tir sans les idées | 60 | 56 | 9,6 ms | 1,44 ms | 0,01 ms | 30 (30) |
| Idées et tirs | 60 | 55 | 10,3 ms | 1,73 ms | 0,04 ms | 32 (35) |
| Vide, à la fin | 60 | 56 | 8,9 ms | 0,94 ms | - | 2 |

60 images par seconde est le plafond de l'écran. Le 31 de la première ligne est un accroc au départ : la dernière ligne, vide aussi, donne 56. L'arme ajoute 28 appels de dessin, autant que de pièces.

## Regardé de près

- **Petite vipère du bocal lisible en vue joueur** : tête, crochets, gueule ouverte, anneaux.
- Pièces mobiles : les 18 tournées de 25 degrés. Le chargeur et les fléchettes tournent autour du tube, la mâchoire s'ouvre et se ferme sur son articulation, rien ne se détache.

## Écarts restants

- **Vue joueur, effets allumés : le bout de tube derrière le chargeur devient vert vif.** La lampe `Lueur_Gueule` du module d'effets traverse le chargeur, car ses ombres sont éteintes. Avec `Shadows = true`, le défaut disparaît (`effets-joueur-ombre.jpg`, essai sur une copie). À corriger dans le module par `studio-effets` ; le coût de cette ombre n'a pas été mesuré.
- Petite tache vert pâle au bas du bocal, à droite et sous l'osier, au lieu d'un vert foncé.
- Tête et crochets de la petite vipère plus jaunes que l'image, où ils sont blancs ; reflets et bulles du verre absents.
- Boules rouges des fléchettes un peu plus roses. Dos de la vipère un peu plus clair, taches moins contrastées.
- Gouttes de venin d'un vert uni, sans la transparence de l'image.

## Pas vérifié

- Mesure et aspect en vrai jeu : tout est fait en mode édition.
- Aspect du tir et des dix idées : mesurés, pas regardés.
- Mémoire réelle en jeu, téléphone, plusieurs joueurs, éclairage du vrai jeu, arme dans les mains d'un personnage.

## Relecture du 27/12/2026 (contrôle)

- L'arme a été tenue et tirée dans l'essai jouable (captures dans `rendus/en-jeu/`) ; les mesures de fluidité restent celles du mode édition.
