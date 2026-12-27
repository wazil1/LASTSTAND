# État des armes spéciales

Relevé du 27 décembre 2026, vers 2 h. **Le travail dans Roblox Studio était en cours à cette heure** : les fiches de contrôle `roblox/studio/rendus/<code>/fiche.md` sont la source la plus fraîche pour les armes qui en ont une (liste dans `roblox/studio/README.md`). À mettre à jour à chaque changement.

Ce dépôt est une copie prise pendant le travail. La place de test de l'auteur a pu avancer depuis : en cas de doute sur l'état d'une arme dans Studio, lui demander.

## Les quatre niveaux

| Niveau | Sens |
|---|---|
| **Validé** | l'auteur du projet a vu l'image et a dit oui |
| **Vérifié dans Blender** | modèle Roblox comparé aux images validées, mais rendu dans Blender |
| **Vu dans Studio** | regardé dans Roblox Studio, face aux images validées |
| **Proposition** | idée écrite ou programmée, jamais acceptée |

## Arme par arme

| Arme | Dessin Blender | Modèle Roblox | Monté dans Studio | Aspect dans Studio | Effets de tir |
|---|---|---|---|---|---|
| 52A Patin | **Validé**, deux côtés | Vérifié dans Blender | Oui, structure sans écart | **Vu dans Studio** : trois vues proches | Proposition ; effets au repos vus en image |
| 52C Caténaire | **Validé**, deux côtés | Vérifié dans Blender | Oui, structure sans écart | **Vu dans Studio** : trois vues proches | Proposition ; effets au repos vus en image |
| 54B Croc | **Validé**, deux côtés | Vérifié dans Blender | Oui, structure sans écart | **Vu dans Studio** : trois vues proches ; aiguille du manomètre peinte en double, corrigée ensuite dans la source | Proposition, pas encore vue en image |
| 54C Azote | **Validé**, deux côtés | Vérifié dans Blender | Oui, structure sans écart | **Vu dans Studio** : très proche ; givre trop blanc en vue joueur | Proposition, pas encore vue en image |
| 55C Bonbonne | **Validé**, deux côtés | Vérifié dans Blender | Oui, structure sans écart | Pas regardé | Proposition |
| 57B Chalumeau | **Validé** | Vérifié dans Blender, vue joueur jamais comparée | Oui, structure sans écart | Pas regardé | Flamme et ouverture des volets **validées en image** ; le reste est une proposition |
| 57B Chalumeau amélioré | **Validé** | Vérifié dans Blender | Oui, structure sans écart | Pas regardé | Même flamme |
| 58A Gyroscope | **Validé**, deux côtés | Vérifié dans Blender | Oui, structure sans écart | **Vu dans Studio** : très proche, 3 petits défauts | Tir avec les sept idées **choisi par l'auteur** le 27/12/2026, d'après les notes de Studio |
| 58A Gyroscope amélioré | **Validé**, deux côtés | Vérifié dans Blender | Oui, structure sans écart | Pas regardé | Proposition |

- « Structure sans écart » : `Montage.verifier` rend une liste vide (pièces, tailles, pivots, points d'attache). Cela ne dit rien de l'aspect.
- Les comparaisons dans Blender ont été **vues** par l'auteur, pas validées une à une.
- « Vu dans Studio » veut dire regardé par l'équipe face aux images validées. L'auteur n'a pas encore validé ces vues, sauf le tir du Gyroscope.
- Défauts du Gyroscope vus dans Studio : plaques « DANGER DE MORT » pâles et compteur « 058 » peu lisible ; petit embout gris clair au lieu de presque noir sous le cadre ; lueur rouge des fils presque absente en vue joueur.
- Écarts connus de chaque modèle : `roblox/ECARTS-CONNUS.md` (relevés dans Blender) et `roblox/studio/rendus/<code>/fiche.md` (relevés dans Studio).

## Mesures faites

Sur le PC de l'auteur seulement, arme seule, dans un test en jeu de Studio. Le compteur plafonne à 60 images par seconde : la marge n'est pas connue.

| Arme | Résultat |
|---|---|
| 54B Croc | 26 appels de dessin, 60 images par seconde, sans effet |
| 54C Azote | 17 appels de dessin, 60 images par seconde, sans effet |
| 58A Gyroscope | 60 images par seconde au repos et en tir, avec les idées |

## Ce qui n'a jamais été fait

- Aucune mesure sur téléphone, ni avec plusieurs joueurs, des zombies et le terrain chargé. Aucune mesure de mémoire par arme.
- Aucune arme dans le jeu : ni prise en main avec des bras, ni munitions, ni dégâts.
- Aucune animation de pièce mobile validée, sauf l'ouverture des volets du Chalumeau. Les pivots du Croc, de l'Azote et du Gyroscope ont été essayés : rien ne se détache.
- Les effets branchés pour toutes les armes (`roblox/studio/effets/BRANCHER.md`) n'ont pas tourné en jeu, sauf ceux du Gyroscope.
- La chaîne de conversion (`roblox/outils/`) n'a pas été relancée en entier depuis une copie de ce dépôt.

## Ce qui reste à faire

1. **Finir le tour dans Studio** : regarder la Bonbonne, les deux Chalumeau et le Gyroscope amélioré face aux images validées (droite, gauche, vue joueur). En premier : la vipère de la Bonbonne en vue joueur, les courants du Gyroscope amélioré.
2. **Corriger les défauts trouvés.** Les aiguilles peintes sur les cadrans (Croc, Chalumeau, Gyroscope) ont été corrigées dans la source le 27/12/2026 et leurs images recuites : la liste est dans `roblox/REMPLACEMENTS.md`, et les images de ce dépôt sont les nouvelles. À vérifier dans la place de test : que ces nouvelles images y sont bien posées (`roblox/studio/ENVOI.md` dit ce qui a été renvoyé). Restent les trois défauts du Gyroscope.
3. **Régler les lumières** des armes restantes (`roblox/studio/README.md` dit où sont les réglages de chaque arme).
4. **Faire valider les effets** par l'auteur, arme par arme. Chaque idée s'allume par une option du module : la liste par arme est dans `roblox/studio/effets/BRANCHER.md`.
5. **Mesurer** images par seconde et mémoire, sur téléphone et dans le vrai jeu.
6. **Alléger** : presque toutes les armes dépassent les 30 000 triangles visés (Patin : 57 272). Prévoir aussi une version plus légère pour les armes des autres joueurs.
7. **Mettre les armes dans le jeu** : prise en main en première personne, tir, munitions, rechargement, dégâts, sons. Tout est détaillé dans `DANS-LE-JEU.md`. Il manque aussi un fichier modèle Roblox tout monté (`.rbxm`) par arme : les armes montées sont dans la place de test de l'auteur.
8. **Décisions en attente de l'auteur** :
   - la 8ᵉ arme (il en voulait 8, il en a choisi 7 sur 24) ;
   - Patin et Caténaire portent le même numéro (52) et le même élément, Croc et Azote aussi (54) : à différencier et renuméroter ;
   - une flamme plus bleue ou plus longue pour le Chalumeau amélioré (proposée, sans réponse) ;
   - la taille des armes en main (0,3 à l'essai).
