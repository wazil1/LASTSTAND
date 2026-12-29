# Les armes spéciales à l'essai dans une copie du jeu

Depuis le 27/12/2026, les modèles peuvent être sortis, tenus et tirés **en mission, dans une copie de LAST STAND**, avec leurs effets, et ils blessent et tuent les ennemis. C'est une version d'essai : elle n'est ni dans le jeu publié, ni dans le menu Équipement.

Journal et scripts repris le 28/12/2026 à 0 h 30, pendant le travail. Les captures de ce dossier datent du 27/12 à 19 h. Depuis, tout ce qui bouge (arme, mains, gestes) passe par un moteur d'animation : voir `../animations/`.

## Ouvrir en premier

1. `ETAT.md` : le journal de l'intégration, tenu par l'équipe. Il dit d'où vient la copie du jeu, comment le jeu gère ses armes, ce qui a été ajouté, les valeurs proposées, les essais, les écarts. Les dernières sections remplacent les premières quand elles se contredisent.
2. `retours-joueur/seance-2.md` : le dernier retour d'un testeur, arme par arme, avec la première chose à changer pour chacune.
3. `scripts/` : le code ajouté au jeu.

## Contenu

| Fichier | Rôle |
|---|---|
| `ETAT.md` | journal de l'intégration (état brut, écrit par l'équipe pour elle-même) |
| `scripts/ArmesSpeciales.client.luau` | script du joueur : lit les touches, lance les effets, envoie les tirs au serveur. L'arme, les mains et les gestes sont placés par le moteur de `../animations/commun/` |
| `scripts/Speciales.luau` | module du serveur : vérifie chaque tir et blesse les ennemis ; table `REGLAGES` des dégâts, portées, chargeurs |
| `scripts/RETOUCHES-DU-JEU.md` | les quelques lignes ajoutées à trois scripts du jeu (`Combat`, `Combat/Hud`, `Survie`) |
| `retours-joueur/` | deux séances d'un testeur (une discussion d'assistant IA qui joue et critique), avec ses captures |
| `captures/` | captures en jeu : `armes-speciales/` (les modèles en mission), `tenue/` (avant et après réglage de la tenue), `integration/` (visée, marques sur les cibles), `mains/` (mains posées sur les armes) |

## Touches de l'essai

En mission : **5** sortir ou ranger l'arme spéciale, **6** arme suivante, **clic** tirer, **clic droit** viser, **R** recharger, **N** inspecter, **1 / 2 / molette** revenir aux armes normales. Touches d'essai : **0** variante suivante du geste en cours de choix, **7** rejouer le geste, **8** ralenti, **9** ne plus mourir.

## Refaire cet essai ailleurs

Il faut, dans l'ordre :

1. Une copie du jeu. La version publiée « Clics V1 » est dans les [versions publiées](https://github.com/wazil1/LASTSTAND/releases) du dépôt. L'essai a été fait sur une version plus récente (26/12/2026), qui n'est pas publiée : demander à l'auteur.
2. Les sept modèles montés, dans `ReplicatedStorage.ArmesSpeciales` : suivre `../roblox/import/README.md`.
3. Les modules d'effets et `Branchement`, dans `ReplicatedStorage.Effets` : `../roblox/effets/` et `../roblox/studio/effets/Branchement.luau`.
4. `scripts/ArmesSpeciales.client.luau` comme LocalScript dans `StarterPlayer.StarterPlayerScripts`.
5. Le moteur d'animation, dans un dossier `ReplicatedStorage.AnimationsSpeciales` : `Moteur`, `Gants`, `Banc` (`../animations/commun/`) et un ModuleScript par arme, nommé par son code (`../animations/<code>/Animations.luau`).
6. `scripts/Speciales.luau` comme ModuleScript nommé `Speciales`, enfant du script `ServerScriptService.Survie`.
7. Les retouches de `scripts/RETOUCHES-DU-JEU.md`.

Cette marche à suivre est déduite du journal. Elle n'a pas été rejouée depuis ce dépôt.

## Ce qui est décidé, ce qui ne l'est pas

Décidé par l'auteur, d'après le journal :

- taille en main : échelle 0,3 ;
- tenue : Gyroscopes et Bonbonne prennent la tenue proposée, le Patin garde l'ancienne, Caténaire, Croc et Azote ne changent pas ;
- mains : celles du jeu de base, main gauche posée sur la poignée de l'arme spéciale ;
- mains, port et gestes, arme par arme et étape par étape : le tableau des choix est dans `../animations/README.md`.

Propositions, jamais acceptées :

- **toutes les valeurs de jeu** (dégâts, portée, cadence, chargeur, recharge, réserve illimitée) ;
- la façon d'obtenir une arme (aujourd'hui : tout joueur, touche 5) ;
- la visée, les marques de couleur sur les cibles ;
- le recul et les gestes des étapes pas encore choisies (`../animations/README.md`).

## Ce qui manque encore

- Les armes dans le menu Équipement : fiche au catalogue, aperçu, niveau requis, place dans le kit.
- Les coéquipiers ne voient ni l'arme ni ses effets. Jamais essayé à plusieurs.
- Les gestes qui restent à choisir (`../animations/`), les sons de tir, la manette et le tactile.
- Les points relevés par le testeur à la séance 2 : tir invisible du Patin et de la Bonbonne, clic court qui part en deux coups, arme qui cache la cible en visée.
- `MODE_ESSAI` (touche 9) est allumé dans `Speciales.luau` : **à mettre à `false` avant toute version jouable**. Même chose pour `ESSAIS`, en tête de `ArmesSpeciales.client.luau`.
- Fluidité non mesurée dans le jeu.

## À savoir pour lire ces notes

- Dans le journal, plusieurs sections datées du 28/12/2026 ont été écrites le 27/12 au soir : la date est celle notée par l'équipe.
- Les ennemis du jeu actuel sont des soldats armés, pas des zombies.
- Le Chalumeau (57B) a été abandonné par l'auteur le 29/12/2026. Ses lignes ont été retirées de `scripts/` à la main, sans relancer le jeu ; ses captures sont retirées. Le tir en cône (`genre == "cone"` dans `Speciales.luau`) et le tir continu restent dans le code, sans arme pour s'en servir. Le journal et les retours du testeur le citent encore.
- Sur les captures, le nom du joueur affiché par le jeu est masqué par un rectangle sombre, en bas à gauche.
- Absent de ce dépôt : la copie du jeu (`LASTSTAND-copie.rbxl`), le fichier `armes-speciales.rbxm` qui a servi à transporter les modèles d'une place à l'autre (il contient les numéros Roblox privés de l'auteur), les sources du jeu (`sources-v1/`, déjà dans la version publiée) et six planches de comparaison (`planche-*.png`) citées par le journal. Les captures séparées des mêmes essais sont là.
- `<numero>` remplace un numéro Roblox.
