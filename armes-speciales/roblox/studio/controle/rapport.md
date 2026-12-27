# Contrôle des armes dans Studio

Tenu par `studio-controle`. **Provisoire** au 27/12/2026 : aucune mesure de fluidité ni de mémoire faite par moi pour l'instant, elles demandent le tour.

« Structure » = `Montage.verifier` sans écart, plus noms, pivots, points d'attache, double face, pièces mobiles, collisions désactivées.

| Arme | Structure | Triangles (fiche) | Dessins / images par seconde / mémoire | Aspect | Non vérifié |
|---|---|---|---|---|---|
| 58A Gyroscope | 39 pièces, 6/6 attaches, 0 écart | 34 904 | pas encore mesuré par moi | très proche ; 3 petits défauts ci-dessous | mouvement, mesures |
| 55C Bonbonne | 28 pièces, 6/6 attaches, 0 écart | 44 266 | attend le tour | attend le tour | tout l'aspect, dont la vipère en vue joueur |
| 52C Caténaire | 36 pièces, 11/11 attaches, 0 écart | 40 622 | attend | attend sa planche | aspect, mesures |
| 54C Azote | 17 pièces, 7/7 attaches, 0 écart | 35 102 | attend | attend sa planche | aspect, mesures |
| 58A Gyroscope amélioré | 39 pièces, 6/6 attaches, 0 écart | 34 904 | attend | attend sa planche | aspect, mesures |
| 57B Chalumeau | 22 pièces, 4/4 attaches, 0 écart | 23 544 | attend | attend sa planche | aspect, mesures |
| 57B Chalumeau amélioré | 22 pièces, 4/4 attaches, 0 écart | 23 544 | attend | attend sa planche | aspect, mesures |
| 52A Patin | 17 pièces, 5/5 attaches, 0 écart | 57 272 | attend | attend sa planche | aspect, mesures |
| 54B Croc | pas encore monté au second passage | 42 432 | attend | attend | tout |

Structure relevée deux fois, pendant que les autres travaillaient encore : à relancer quand chaque arme est déclarée prête. Aucune pièce en trop, aucun script ni lien de package resté dans un modèle. Seules cartes vides : les trois métaux noirs voulus (`54B_glace_metal`, `58A_courant_metal`, `58A_disque_metal`).

## Gyroscope (58A), vu sur sa planche et en agrandi (`zoom-58A.png`)

1. Plaques « DANGER DE MORT » : à l'endroit des deux côtés, mais pâles et floues. Compteur « 058 » presque illisible. Une partie peut venir de la capture (1013 pixels de large contre 1600) : à revoir de près avec le tour.
2. Sous le cadre, à côté du compteur, un petit embout est gris clair alors qu'il est presque noir sur l'image validée. Des deux côtés.
3. Vue joueur : la lueur rouge des fils près du voyant est presque absente.

Forme, transparences, pièces et couleurs générales : conformes. Aucune pièce manquante vue.

## Envois

`audit-envois.ps1` (relançable) : 320 fichiers notés, tous dans `ENVOI.md` ou `ENVOI-55C.md`, aucun envoyé deux fois, 320 refus 403 sans compte. Les listes en comptent 323 : les 3 restants sont les métaux noirs non envoyés exprès. Il ne reste donc rien à envoyer. Limite : il contrôle ce qui est noté dans `envoyes*.csv` ; un envoi non noté ne se verrait pas.

## À savoir pour la suite

- Sous `Racine`, une liaison porte parfois le même nom qu'un point d'attache : `Visee` (Gyroscopes), `Electrode` (Caténaire), `Bouteille` (Bonbonne), `Bouche` (Chalumeaux). `Racine:FindFirstChild("Bouche")` peut donc rendre la soudure. Chercher avec `IsA("Attachment")`.
