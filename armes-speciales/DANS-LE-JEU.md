# Mettre les armes spéciales dans le jeu

But : que les sept armes soient jouables dans LAST STAND. **Un premier essai est fait, dans une copie du jeu** (27/12/2026) : les neuf modèles se sortent, tirent et tuent en mission, sans passer par le menu Équipement. Le journal, les scripts et les retours du testeur sont dans [integration/](integration/README.md). Cette page dit ce qui est prêt, comment le jeu gère ses armes, et ce qu'il reste à construire.

Cette page a été écrite avant l'essai, à partir des sources de la version publiée (`src/` dans le ZIP des [versions publiées](https://github.com/wazil1/LASTSTAND/releases)). Quand elle et `integration/ETAT.md` se contredisent, c'est le journal de l'essai qui fait foi : il décrit ce qui a vraiment tourné. Les sections « Ce qui ne colle pas tout seul » et « Ordre conseillé » sont en partie dépassées : l'essai tient l'arme dans le monde devant la caméra, à côté de `Rig.luau`, sans lui donner de numéro LS.

## Ce qui est prêt pour chaque arme

| Besoin | Où | État |
|---|---|---|
| Le modèle 3D | `roblox/import/<code>/<code>.fbx` | prêt |
| Ses images | `roblox/import/images/`, nommées par `roblox/import/<code>/manifeste.json` | prêtes |
| Le montage (matières, verre, articulations) | `roblox/import/Montage.luau` | fonctionne dans Studio pour les 9 modèles |
| Où poser les mains et d'où part le tir | points d'attache sous la pièce `Racine` (tableau plus bas) | placés, jamais essayés avec des bras |
| Les pièces qui bougent | liaisons Motor6D créées par le montage ; axes et courses dans `armes/<code>/FINI.md` | prêtes, animations non validées |
| Les effets de tir | `roblox/effets/<code>.luau`, branchés par `roblox/studio/effets/Branchement.luau` | tournent dans la place de test ; l'auteur a gardé le tir avec toutes les idées sur les neuf modèles |
| Tenir une arme et tirer, dans une place de test | `roblox/import/EssaiArme.client.luau` | sept armes tenues et tirées ; taille en main 0,3 choisie sur le Gyroscope, à revoir pour les autres |

Il n'y a pas encore de fichier modèle Roblox tout monté (`.rbxm`) dans ce dépôt : les armes montées sont dans la place de test de l'auteur. Pour les obtenir ailleurs, suivre `roblox/import/README.md`.

### Points d'attache

| Arme | Points |
|---|---|
| 52A Patin | `Bouche`, `MainDroite`, `MainGauche`, `Hausse`, `Guidon` |
| 52C Caténaire | `Bouche`, `MainDroite`, `MainGauche`, `Visee`, `Electrode`, `Griffe_1` à `Griffe_4`, `Arc_Dynamo_G`, `Arc_Dynamo_D` |
| 54B Croc | `Bouche_Haut`, `Bouche_Bas`, `MainDroite`, `MainGauche`, `Tambour` |
| 54C Azote | `Bouche`, `Pointe`, `Buse_1` à `Buse_3`, `MainDroite`, `MainGauche` |
| 55C Bonbonne | `Bouche`, `Souffle`, `Lueur`, `Bouteille`, `MainDroite`, `MainGauche` |
| 57B Chalumeau | `Bouche`, `Bord`, `MainDroite`, `MainGauche` |
| 58A Gyroscope | `Bouche`, `MainDroite`, `Visee`, `TrouNoir`, `Compteur_G`, `Compteur_D` |

La Bonbonne est une sarbacane : `MainDroite` et `MainGauche` tiennent le tube, la bouche du joueur est à l'arrière. Le Gyroscope se tient à une main.

## Comment le jeu gère ses 50 armes

Chaque arme du jeu a un numéro, de LS 01 à LS 50. Ce numéro sert d'indice dans plusieurs tableaux.

| Fichier du jeu | Ce qu'il contient |
|---|---|
| `ServerScriptService/Catalogue.luau` | la liste des armes (nom, modèle « LS 03 », catégorie, rang demandé) et les emplacements de l'arsenal. Fichier généré à partir des fiches LS 01 à LS 50 |
| `ReplicatedStorage/FPS/lsNN` | la forme de l'arme et de ses pièces, en données compressées |
| `ReplicatedStorage/FPS/Rig.luau` | fabrique l'arme et les bras à partir de ces données (`Rig.load`), les anime (`Rig.sample`, `Rig.draw`) |
| `ReplicatedStorage/Poses/` | les poses des animations |
| `ReplicatedStorage/Mesures.luau` | cadence, rafale, temps de rechargement, par numéro |
| `ReplicatedStorage/Chargeur.luau` | taille du chargeur, par numéro |
| `ReplicatedStorage/Gunsmith.luau` | famille de l'arme, dégâts et portée (LS 01 à 48), accessoires |
| `StarterPlayer/StarterPlayerScripts/Combat.luau` | côté joueur : prendre l'arme (`equip`), tirer, recharger, changer d'arme ; parle au serveur par l'événement `Combat` |
| `ServerScriptService/Survie.server.luau` et `Survie/` | côté serveur : `Balistique.luau` (tirs), `Armurerie.luau` (armes possédées selon le rang), `Transactions.luau` (munitions) |

## Ce qui ne colle pas tout seul

1. **La forme des armes.** Les 50 armes du jeu sont fabriquées pendant la partie à partir de données (`AssetService:CreateEditableMesh`) et colorées par des teintes, sans image. Les armes spéciales sont des pièces avec images, envoyées sur Roblox. `Rig.luau` ne sait pas les charger : il faut un second chemin pour elles.
2. **Les numéros.** Le jeu attend un nombre de 1 à 50 partout (`Mesures`, `Chargeur`, `Gunsmith.family`, et `Armurerie.luau` lit les deux premiers chiffres de l'identifiant). Les armes spéciales s'appellent 52A, 52C, 54B, 54C, 55C, 57B, 58A. Il faut leur donner des numéros à elles, ce qui rejoint la décision en attente sur la renumérotation (`ETAT.md`).
3. **Le tir.** Ces armes ne tirent pas des balles : arc électrique, jet de givre, fléchette d'acide, flamme, trou noir. `Balistique.luau` est à lire avant de décider comment brancher leurs dégâts. L'aspect du tir est choisi (`ETAT.md`, « Effets de tir ») ; ce qui manque, ce sont les dégâts et le code serveur.
4. **Les bras et les animations.** Les bras du jeu sont posés par `Rig.luau` avec ses propres poses. Aucune pose n'existe pour les armes spéciales.
5. **La taille.** Les modèles font 6 à 9 studs de long. `EssaiArme.client.luau` les tient à l'échelle 0,3 : valeur d'essai, à valider par l'auteur.
6. **Le poids.** Presque toutes dépassent 30 000 triangles. À mesurer dans le jeu, et prévoir une version légère pour l'arme vue chez les autres joueurs.
7. **L'accès aux fichiers Roblox.** Le jeu doit avoir le droit d'utiliser les modèles et images privés de l'auteur (`roblox/ACCES-ROBLOX.md`). Non vérifié pour un jeu du même compte.

## Ordre conseillé (proposition, jamais essayée)

1. Dans une **place de test**, tenir une seule arme en vue du joueur avec `EssaiArme.client.luau`. C'est fait chez l'auteur pour sept armes ; ailleurs, il faut d'abord remonter l'arme (`roblox/import/README.md`). Commencer par le Gyroscope, le modèle le plus contrôlé.
2. Faire valider par l'auteur la taille en main et la position, arme par arme.
3. Brancher l'effet de tir de cette arme avec `roblox/studio/effets/Branchement.luau` (mode d'emploi : `roblox/studio/effets/BRANCHER.md`).
4. Lire `Combat.luau`, `Rig.luau` et `Balistique.luau`, puis proposer à l'auteur comment une arme spéciale entre dans le jeu : numéro, emplacement dans l'arsenal, munitions, dégâts.
5. L'ajouter au jeu dans une **copie** de la place, jamais dans la place publiée.
6. Mesurer images par seconde et mémoire, sur PC et sur téléphone.
7. Recommencer pour les autres armes.

Le jeu continue d'évoluer chez l'auteur après la version publiée : lui demander sa dernière version avant de commencer. Elle n'est pas dans ce dépôt.

## Ce qui manque encore, en clair

- Le jeu à jour, la place de test et les armes montées (`.rbxm`).
- Les numéros Roblox des fichiers (`roblox/ACCES-ROBLOX.md`).
- Des bras, des poses et des animations pour ces armes.
- Les chiffres de jeu : dégâts, munitions, cadence, portée. Ceux de `roblox/studio/effets/BRANCHER.md` sont choisis pour la démonstration.
- Les sons.
- Le code serveur du tir de ces armes.
- Un numéro et un emplacement dans l'arsenal pour chacune.
- La façon de passer de l'aspect de base à l'aspect amélioré (Chalumeau, Gyroscope) : jamais décidée.
- Une version légère pour l'arme vue chez les autres joueurs.

`roblox/import/EssaiArme.client.luau` est la version finale de l'essai jouable : elle tient l'arme par `MainDroite` et branche les effets de toutes les armes par `Branchement`. `roblox/studio/effets/EssaiArme-branche.client.luau` en est une version de travail plus ancienne.
