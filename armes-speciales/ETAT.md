# État des armes spéciales

Relevé du 28 décembre 2026, 0 h 30. Les sept modèles sont montés, réglés et contrôlés dans la place de test de l'auteur, et **ils sont à l'essai dans une copie du jeu** : on les sort, on tire, ils tuent des ennemis en mission. Ils ne sont pas dans le jeu publié ni dans le menu Équipement. À mettre à jour à chaque changement.

**29/12/2026 : le Chalumeau (57B, base et amélioré) est abandonné par l'auteur et retiré du dépôt.** Il reste six armes et sept modèles. Les phrases de cette page qui comptaient neuf modèles ont été ramenées à sept ; aucune mesure n'a été refaite.

Sources les plus fraîches : `animations/README.md` (gestes et mains), `integration/ETAT.md` (journal de l'essai dans le jeu), `roblox/studio/controle/rapport.md` (contrôle final du montage) et `roblox/studio/rendus/<code>/fiche.md` (une fiche par arme).

## Les quatre niveaux

| Niveau | Sens |
|---|---|
| **Validé** | l'auteur du projet a vu l'image et a dit oui |
| **Vérifié dans Blender** | modèle Roblox comparé aux images validées, mais rendu dans Blender |
| **Vu dans Studio** | regardé par l'équipe dans Roblox Studio, face aux images validées |
| **Proposition** | idée écrite ou programmée, jamais acceptée |

## Arme par arme

Les sept dessins Blender (six armes, deux aspects pour le Gyroscope) sont **validés** par l'auteur. Les sept modèles Roblox sont vérifiés dans Blender, montés dans Studio sans écart de structure, et **vus dans Studio** sur trois vues (droite, gauche, joueur).

| Arme | Aspect dans Studio, face aux images validées | Écart principal |
|---|---|---|
| 52A Patin | proche | ampoule moins pleine, éclairs fins |
| 52C Caténaire | proche | éclairs fins |
| 54B Croc | proche | métal clair ; main presque invisible en vue joueur ; « HALLES N°3 » peu lisible |
| 54C Azote | droite et gauche proches | vue joueur trop blanche (givre brûlé) |
| 55C Bonbonne | proche | lumière verte qui traverse le chargeur en vue joueur (lampe du module d'effets) |
| 58A Gyroscope | très proche | il manque une petite lampe rouge près du voyant |
| 58A Gyroscope amélioré | proche | même lampe absente ; tube rose vif en vue joueur |

- « Sans écart de structure » : `Montage.verifier` rend une liste vide (pièces, tailles, pivots, points d'attache), relancé sur tous les modèles après les essais en jeu. Cela ne dit rien de l'aspect.
- « Vu dans Studio » : regardé par l'équipe. L'auteur n'a pas validé ces vues une à une.
- Les comparaisons dans Blender ont été **vues** par l'auteur, pas validées une à une.
- Détail des écarts : `roblox/ECARTS-CONNUS.md` (relevés dans Blender) et les fiches de `roblox/studio/rendus/` (relevés dans Studio).

## Effets de tir

- Les effets des sept modèles tournent dans la place de test : lueurs au repos, tir, et les « idées » de chaque arme (options du tir).
- **Choix de l'auteur, le 27/12/2026 : garder le tir avec toutes les idées, sur tous les modèles.** Il a choisi sur des planches de captures (`roblox/studio/rendus/en-jeu/tirs-1.png` et `tirs-2.png`). Noté par l'équipe à la fin de `roblox/studio/PLAN.md` ; `roblox/studio/effets/Branchement.luau` porte `choisi = true` partout.
- Ce choix porte sur l'aspect. Cadences et nombres de coups sont ceux de la démonstration, pas des chiffres de jeu.
- Les six armes ont été tenues et tirées dans l'essai jouable de la place de test (`roblox/import/EssaiArme.client.luau`). Le Gyroscope amélioré n'a pas de capture en jeu.

## Dans le jeu : essai sur une copie

Tout est dans `integration/` (commencer par son `README.md`). En bref :

- Les sept modèles se sortent en mission (touche 5), se tiennent en vue du joueur à l'échelle 0,3, tirent avec leurs effets et blessent les ennemis par les mêmes chemins que les armes du jeu.
- Essayé sur une carte (Cap Azur), en solo, quelques minutes. Dégâts constatés par un outil d'essai, pas en visant à la souris.
- Deux séances d'un testeur : la Caténaire est jugée la mieux intégrée.
- **Décidé par l'auteur** : la tenue en main des Gyroscopes, de la Bonbonne et du Patin ; des mains reprises du jeu de base, posées sur les poignées des armes.
- **Propositions** : toutes les valeurs de jeu (dégâts, portée, cadence, chargeur), la visée, le recul, la façon d'obtenir une arme.
- Les mains et les gestes sont en cours : section suivante.

## Gestes et mains

Tout est dans `animations/` (commencer par son `README.md`, qui porte le tableau des choix). En bref, au 28/12/2026, 0 h 30 :

- Un moteur commun place l'arme, des gants articulés et les pièces mobiles, côté client. Les gestes sont écrits en code, un module par arme. Rien n'est publié sur Roblox.
- L'auteur choisit étape par étape sur 4 variantes, d'après des captures prises en jeu : mains et port, sortie, recharge, tir, visée, repos, inspection, chargeur vide, puis les sons.
- **Décidé par l'auteur** : mains et port des six armes ; sortie de cinq armes (pas la Bonbonne) ; recharge du Croc et de l'Azote ; tir du Croc, de l'Azote et de la Bonbonne ; trait de la fléchette de la Bonbonne.
- **Pas commencé ou pas choisi** : tout le reste, dont la visée, le repos, l'inspection et les sons de toutes les armes.
- Les durées, le recul et l'instant où l'on peut tirer sont des propositions.
- Les gestes ont été jugés sur des instants figés pris en jeu et sur des vidéos que l'équipe n'a pas pu visionner elle-même.

## Mesures faites

Sur le PC de l'auteur seulement. Le compteur plafonne à 60 images par seconde (limite de l'écran) : la marge n'est pas connue. Tout est dans `roblox/studio/controle/rapport.md`.

| Mesure | Résultat |
|---|---|
| Fluidité, arme seule, mode édition | 59 ou 60 images par seconde pour les sept modèles |
| Fluidité en jeu, arme en main, tir en continu | Croc 59, Azote 60, Patin 60. Les six autres : pas mesurées en jeu |
| Appels de dessin, arme seule | de 17 (Azote) à 212 (Caténaire) et 183 (Patin) : les éclairs coûtent cher |
| Ombres | environ 250 appels de dessin en plus par arme, sur les trois mesurées en jeu |
| Mémoire des textures, plafond calculé | jusqu'à 190,2 Mo (Croc) par arme. Le total relevé, 1 299 Mo, comptait aussi les deux Chalumeaux : pas recalculé pour sept. Surestimé |
| Mémoire réelle | toute la place de test est restée sous 110 Mo de textures. Pas séparable par arme |
| Triangles | aucun des sept modèles ne tient sous les 30 000 visés (de 34 904 pour le Gyroscope à 57 272 pour le Patin) |

## Ce qui n'a jamais été fait

- Aucune arme dans le jeu publié ni dans le menu Équipement : l'essai est une copie locale, avec des valeurs proposées.
- Aucun essai à plusieurs joueurs : les coéquipiers ne voient ni l'arme ni ses effets.
- Aucun son de tir, ni manette ni tactile.
- Aucune mesure de fluidité dans le jeu, ni sur téléphone.
- Aucune mémoire réelle arme par arme.
- Aucun essai d'accès aux fichiers Roblox avec un autre compte que celui de l'auteur (`roblox/ACCES-ROBLOX.md`).
- La chaîne de conversion (`roblox/outils/`) n'a pas été relancée en entier depuis une copie de ce dépôt.

## Ce qui reste à faire

1. **Finir l'intégration dans le jeu**, toujours sur une copie : menu Équipement (catalogue, aperçu, niveau requis), vue des coéquipiers, sons, et les points relevés par le testeur. Finir les gestes : `animations/README.md`. La liste est dans `integration/README.md`, le détail du jeu dans `DANS-LE-JEU.md`. Il manque un fichier modèle Roblox tout monté (`.rbxm`) par arme dans ce dépôt : les armes montées sont dans les places de l'auteur.
2. **Corriger les écarts relevés** : lampe rouge du voyant des Gyroscopes (essai et valeurs dans le rapport de contrôle), lumière verte de la Bonbonne (`Shadows = true` sur `Lueur_Gueule`, coût pas mesuré), vue joueur trop blanche de l'Azote.
3. **Alléger** : les sept modèles dépassent les 30 000 triangles. Prévoir une version plus légère pour les armes des autres joueurs. Si la mémoire gêne, passer des images de 1024 à 512 (nouveaux envois sur Roblox).
4. **Mesurer** sur téléphone et dans le vrai jeu, en surveillant les ombres.
5. **Faire choisir les chiffres de jeu** par l'auteur : dégâts, munitions, cadence, portée. Les valeurs proposées sont dans `integration/scripts/Speciales.luau`.
6. **Décisions en attente de l'auteur** :
   - la 8ᵉ arme (il en voulait 8, il en a choisi 7 sur 24, puis il a abandonné le Chalumeau : il en reste 6) ;
   - Patin et Caténaire portent le même numéro (52) et le même élément, Croc et Azote aussi (54) : à différencier et renuméroter ;
   - les étapes d'animation qui restent, arme par arme (tableau dans `animations/README.md`).
