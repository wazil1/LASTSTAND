# LASTSTAND, copie de travail : état au 27/12/2026

> **Note du 29/12/2026.** Le Chalumeau (57B, base et amélioré) a été abandonné par l'auteur et retiré du dépôt. Ce texte le cite encore, tel qu'il a été écrit : les fichiers `57B-…` dont il parle n'existent plus ici. Il reste six armes et sept modèles.

Étape 1 (le jeu tourne sur la copie) : faite. Étape 2 (les 9 armes spéciales dans la copie) : faite en version d'essai, voir « Armes spéciales : ce qui est en place » à la fin, avec ses écarts.

## D'où vient cette version

| Source | Date | Contenu |
|---|---|---|
| Dossier voisin `scratch-2026-12-25-a69aff\LASTSTAND\LAST-STAND-corrige.rbxl` | 26/12/2026 19:02 | **la plus récente, c'est elle qui est copiée** |
| GitHub `wazil1/LASTSTAND`, version publiée `survie-90-clics-v1` (commit d2bc563) | 25/12/2026 | « Survie 90, Clics V1 » : `.rbxl` + ZIP de sources |
| GitHub, branche `main` (commit 1370101) | 25/12/2026 16:44 | seulement `README.md` |
| GitHub, branche `armes-speciales` (commit e604b73) | 27/12/2026 02:05 | seulement le dossier des armes spéciales, pas le jeu |

- Le jeu n'est pas sous git : il n'y a pas de commit pour la version du 26/12. Elle existe seulement sur ce PC, elle n'est pas sur GitHub.
- Le dossier d'origine n'a pas été modifié (lecture seule).
- À confirmer par l'utilisateur : que `LAST-STAND-corrige.rbxl` est bien sa « dernière version jouable ». Le même dossier contient aussi `LAST-STAND-test-coop.rbxl` (26/12 18:36) et douze sauvegardes `avant-…`.

## Contenu de la copie

- `LASTSTAND-copie.rbxl` : copie de `LAST-STAND-corrige.rbxl` (empreinte SHA-256 identique au moment de la copie, `ac3182e1…`).
- `sources-v1/` : sources de la version publiée du 25/12 (`src/` = 1 408 scripts Luau, `scripts.json`, `Audio/`, `Installer-sons.ps1`). Pratique pour chercher dans le code avec les outils du disque.
- `captures/` : captures en jeu du 27/12.

Écart entre `sources-v1/src` et la place du 26/12 (comparaison des tailles, 1 410 scripts contre 1 408) :
- modifiés : `ServerScriptService/Survie`, `Survie/Section`, `StarterPlayerScripts/Combat`, `Combat/Butte`, `Combat/Hud`, `StarterPlayerScripts/Menus` ;
- nouveaux : `StarterPlayerScripts/ChatMenu`, `StarterPlayerScripts/NettoyageCartes`.
Pour ces scripts, lire la version de la place dans Studio. Les numéros de ligne donnés plus bas viennent de `sources-v1` : dans `Survie` et `Combat` ils peuvent être décalés de quelques lignes.

## Ouvrir et lancer

Pas de Rojo, pas de script de construction : la place contient tout.

1. Une fois par version de Studio : lancer `sources-v1\Installer-sons.ps1` dans PowerShell (24 MP3 copiés dans le dossier `content\sounds` de Studio). Déjà fait sur ce PC (dossiers `LSOST84`, `LSAmb85`, `LSComboV2`, `LSMenu90`, `LSBilan90` présents).
2. Ouvrir `LASTSTAND-copie.rbxl` dans Roblox Studio (double-clic, ou Fichier > Ouvrir). Elle s'ouvre dans une 2e fenêtre si « Armes test » est déjà ouverte.
3. F5. Le menu s'affiche ; cliquer « Lancer la partie ».
4. En jeu : clic gauche tirer, clic droit viser, 1/2 arme, 3 frag, 4 tactique, R recharger, F interagir, G sac, H signal, M menu.

La place est un fichier local, jamais publiée (`persistedToCloud = false`). Sauvegarder écrit seulement dans ce fichier.

## Ce qui marche (essai du 27/12, en jeu dans Studio)

- Menu principal (Jouer, Équipement, Collection, Carrière), carte Cap Azur : `captures/01-menu.jpg`.
- « Lancer la partie » : la carte se charge, le joueur apparaît en vue FPS avec le M4A1 (30 / 150), mini-carte et HUD : `captures/02-en-jeu-m4a1.jpg`.
- Tir du M4A1 : le chargeur passe de 30 à 15 en une rafale : `captures/03-tir-vague1.jpg`.
- Vague 01, 20 hostiles : les ennemis arrivent, tirent et tuent le joueur : `captures/04-ennemis.jpg`.
- Écran de fin de mission et gain d'XP : `captures/05-fin-mission.jpg`.

## Console

Aucune erreur ni avertissement pendant l'essai. Deux lignes d'information seulement : `QUARTIER46 Halles 3365 3266` et `CAP63 14 2 2172`.

## Pas vérifié

- Qu'un ennemi meurt sous mes tirs (je n'ai pas visé d'ennemi ; +39 XP en fin de mission, origine non vérifiée).
- Les autres cartes (Gizeh, Venise, Las Vegas), les autres armes, les grenades, le coop, les sons à l'oreille.
- Les essais ont duré environ une minute, sur une seule vague.

## À savoir : ce ne sont pas des zombies

Les ennemis sont des soldats armés qui tirent (rôles 51 à 58) et un hélicoptère. Il n'y a pas de logique « zombie » dans le code.

## Le système d'armes

Analyse par lecture de `sources-v1/src` (rien n'a été exécuté pour la vérifier). `RS` = ReplicatedStorage, `SSS` = ServerScriptService, `SPS` = StarterPlayer/StarterPlayerScripts.

### Identifiants

- **Numéro LS** (01 à 50) : les deux premiers chiffres de l'id, par exemple `"03-m4a1"`. Il relie le module `RS/FPS/lsNN`, les poses, les stats, les munitions et les sons (`SSS/Survie/Regles.luau:14-15`, `SPS/Menus/Paquetage.luau:3-5`).
- **Index de catalogue** : position dans la liste `armes={...}`. Sert aux kits et aux aperçus de menu. Ajouter en fin de liste, ne jamais insérer.

### Où une arme est déclarée

| Donnée | Emplacement | Si absent |
|---|---|---|
| Nom, catégorie, niveau requis, emplacement | `SSS/Catalogue.luau` et `SPS/Menus/Catalogue.luau` (deux copies identiques) | arme invisible ou refusée |
| Cadence, rafale, recul, recharge | `SSS/Profils.luau` et `RS/Mesures.luau` (deux copies identiques) | classe refusée |
| Dégâts, portée | `RS/Gunsmith.luau:87-103` (`G.ballistics`) | erreur serveur au tir |
| Chargeur, réserve, dispersion | `RS/Chargeur.luau` (`sizes` 3-7, `stocks` 119-126, `tuning` 38-87) | erreur si pas de chargeur |
| Son | `SPS/Combat/Sensations.luau:44-50` | silence |
| Aperçu de menu | `SPS/Menus/Geometrie.luau` (`profils[i]`, obligatoire), `SPS/Menus/B<i>.luau` | erreur dans le menu |

- Pas de prix : une arme se débloque par niveau de carrière (`required87`, 0 = indisponible). Aucun achat d'arme en mission.
- Dégâts à la tête fixes : 105.

### Modèle et vue joueur

- L'arme est **construite par code**, pas stockée comme modèle. `RS/FPS/lsNN` assemble des pages `p0..pN` en un JSON (`meta, groups, mats, clips, sight, mag, slide`). `Rig.load` (`RS/FPS/Rig.luau:267-307`) en fait des MeshParts (EditableMesh).
- Elle s'affiche dans un **ViewportFrame** plein écran (`RS/FPS/StandUI.luau:23-32`), pas dans le monde. Pas de Motor6D ni de bras Roblox ; les bras sont dans `FPS/common`.
- Repère : canon vers -Z, poignée près de l'origine.
- Boucle d'affichage : `render` dans `SPS/Combat.luau:766-922` (visée 870-879, recul 883-886, recharge 566-572 et 868). Changement d'arme : `equip` (575-608).
- `RS/Poses/` sert aux ennemis et aux coéquipiers vus de l'extérieur, pas à la vue FPS.

### Tir de bout en bout

1. Entrée : `SPS/Combat.luau` (ContextActionService, `bindings.Fire` ligne 42, `fire05` 484-535).
2. `shot()` (630-647) joue recul et son, puis `Combat:FireServer(session, life, "shoot", heldId, camPos, direction, sequence)`. Pas de rayon côté client.
3. Serveur : `SSS/Survie.server.luau:744-756` puis `command` (521-743) : contrôle de l'arme, des munitions, de l'origine, de la cadence.
4. Rayon serveur : `Balistique.cast` (`SSS/Survie/Balistique.luau:43-82`).
5. Dégâts : `m.ai.hit` (731), puis `creditKill` (736).
6. Retours au client sur le remote `Combat` : `tir`, `refusTir`, `trace`, `impact40`, `hit`, `credits`. Effets dans `event` (`SPS/Combat.luau:1124-1321`).

Remotes (instances de la place, dans ReplicatedStorage) : `Combat`, `Deploiement`, `Atelier`, `ModuleLS`.

### Choisir une arme

Menu Équipement → `sendClass` (`SPS/Menus.client.luau:2683-2698`) → `Deploiement:FireServer("classe", n, items)` → `deployment` (`SSS/Survie.server.luau:1078-1090`) → `Regles.valider`. Un kit = principale, secondaire, couteau.

### Ennemis et dégâts

- Créés par `ai.deploy` (`SSS/Survie/Adversaires.luau:298-350`), dans `workspace.Infanterie`.
- **Pas de Humanoid** : un ennemi est une table Lua avec ses PV dans `f.hp`. `TakeDamage` ne fait rien.
- Point d'entrée des dégâts : `ai.hit(part, p, dir, spec, distance, progressWeapon, scale)` (`Adversaires.luau:160-188`). Pour compter une élimination : `creditKill` (`Survie.server.luau:441`).

## Pour brancher les armes spéciales (étape suivante)

Points d'insertion repérés :
- **Serveur** : `Survie.server.luau:718-722`, après les contrôles et avant `Balistique.cast`. Aiguiller selon l'arme vers un nouveau module, en gardant l'action `"shoot"`.
- **Client** : un nouveau `tag` au début de `event` (`Combat.luau:1124`).
- Modèles à suivre : lance-grenades `launchGrenade` (`Survie.server.luau:451-519`) pour un projectile ou une zone ; `f.ravUntil` (ralentissement) et `f.blindUntil` (aveuglement) dans `Adversaires.luau`.

Difficultés prévisibles, à traiter :
1. **Les armes spéciales sont des modèles tenus dans le monde ; LASTSTAND dessine ses armes dans un ViewportFrame.** Particules, Beam et Trail ne se dessinent pas dans un ViewportFrame. Il faudra soit tenir l'arme spéciale dans le monde devant la caméra (comme `EssaiArme`), soit adapter `Rig`.
2. Les dégâts ne passent pas par un Humanoid : les effets des armes spéciales devront appeler `ai.hit`.
3. La cadence est lue à deux endroits (JSON `lsNN` côté client, `Profils` côté serveur) : un écart donne des `refusTir`.
4. Portée minimale forcée à 310 studs côté serveur (ligne 719).
5. Des cas sont codés en dur pour les numéros 9, 20, 38, 41, 47, 48, 49.
6. Les coéquipiers voient une silhouette provisoire si l'arme n'a pas ses entrées dans `Poses`.
7. Dégâts, munitions et niveau requis des armes spéciales sont des choix de jeu : à proposer à l'utilisateur, pas à décider seul.

## Armes spéciales : ce qui est en place (27/12/2026)

Les 9 armes peuvent être sorties, tenues et tirées en mission dans la copie, avec leurs effets, et elles blessent et tuent les ennemis. C'est une version d'essai : elle ne passe pas par le menu Équipement.

### Comment essayer

F5, « Lancer la partie », puis en mission :
- **5** : sortir ou ranger l'arme spéciale. **6** : arme spéciale suivante (ordre : Patin, Caténaire, Croc, Azote, Bonbonne, Chalumeau, Chalumeau +, Gyroscope, Gyroscope +).
- **Clic** : tirer (bouton tenu : l'arme retire à sa cadence ; le Chalumeau brûle tant qu'on tient). **R** : recharger. **1 / 2** : revenir aux armes normales.
- Le nom de l'arme et ses munitions s'affichent en vert au-dessus du compteur du jeu.

### Ce qui a été ajouté dans la place

| Où | Quoi |
|---|---|
| `ReplicatedStorage.ArmesSpeciales` | les 9 modèles montés, copiés de `ReplicatedStorage.ArmesEssai` de « Armes test » |
| `ReplicatedStorage.Effets` | les modules d'effets et `Branchement`, copiés tels quels de « Armes test » |
| `ServerStorage.EssaiArme-reference` | l'exemple `EssaiArme` de « Armes test », désactivé, pour mémoire |
| `StarterPlayerScripts.ArmesSpeciales` (nouveau LocalScript) | tient l'arme devant la caméra (modèle dans le monde, échelle 0,3, prise `MainDroite`), lit les touches, lance les effets par `Branchement.prendre(m, true)` (tir « avec les idées »), envoie les tirs au serveur |
| `ServerScriptService.Survie.Speciales` (nouveau module) | vérifie chaque tir (mission, joueur debout, arme en main, cadence, munitions, origine près de la tête) et blesse les ennemis ; crée le remote `ReplicatedStorage.ArmeSpeciale` |
| `ServerScriptService.Survie` | 2 lignes ajoutées avant `local function live(m)` : appel de `Speciales` |
| `StarterPlayerScripts.Combat` | 2 retouches, marquées `ARMES SPECIALES` : le clic ne tire plus l'arme normale et sa vue est cachée tant que l'attribut `ArmeSpecialeLS` du joueur est posé |

Les scripts ajoutés n'existent que dans la place (pas de copie sur disque). `armes-speciales/armes-speciales.rbxm` est le fichier qui a servi à transporter modèles et effets d'une place à l'autre.

Transport : `SerializationService` dans « Armes test » (lecture seule, rien n'y a été modifié), puis `game:GetObjects` dans la copie. Le fichier a été posé un instant dans le dossier `content` de Studio, puis retiré.

### Dégâts : comment ils passent

- Tir droit : `Balistique.cast` puis `ai.hit`, comme les armes du jeu (murs, vitres, tête comptés pareil).
- Zone, sauts, venin, flamme : `f.hp` directement, comme les grenades du jeu, puis `ai.kill` et `creditKill` (crédits et XP de carrière versés).
- Azote : ralentit l'ennemi touché par `f.ravUntil`, le champ que le jeu utilise déjà.

### Valeurs : PROPOSITIONS à valider par l'utilisateur

Table `REGLAGES` en tête de `Survie.Speciales`. Rien n'est décidé.

| Arme | Dégâts | Portée | Cadence | Chargeur | Recharge | En plus |
|---|---|---|---|---|---|---|
| Patin | 120 | 220 | 1 s | 5 | 2,4 s | zone 8 studs à 50 % |
| Caténaire | 80 | 200 | 0,5 s | 6 | 2,2 s | saute sur 3 ennemis à 14 studs, 60 % |
| Croc | 160 | 120 | 0,4 s | 8 | 2,6 s | |
| Azote | 70 | 200 | 0,3 s | 12 | 2 s | ralentit 4 s |
| Bonbonne | 45 | 180 | 0,5 s | 16 | 2,4 s | venin 12 par seconde pendant 5 s |
| Chalumeau | 14 par dixième de seconde | 30 | continu | 200 (20 s) | 3 s | cône de 18° |
| Chalumeau + | 22 par dixième de seconde | 38 | continu | 300 (30 s) | 3 s | cône de 20° |
| Gyroscope | 90 | 250 | 0,4 s | 8 | 2 s | zone 10 studs à 60 % |
| Gyroscope + | 140 | 250 | 0,4 s | 12 | 2 s | zone 16 studs à 60 % |

Aussi à décider : la réserve (illimitée pour l'essai), comment on obtient une arme (aujourd'hui : tout joueur en mission, touche 5), le tir répété bouton tenu.
Repère : une « Recrue » meurt en un tir de Patin, de Croc ou de Gyroscope, et en deux fléchettes de Bonbonne. Un seul tir de Gyroscope + a tué 5 ennemis groupés : sans doute trop fort.

### Essais en jeu (carte Cap Azur, vagues 1 et 2)

Méthode : arme sortie avec 5 / 6, tir au clic pour les effets et la capture. Pour les dégâts, un outil d'essai envoie au serveur le même message que le script, en visant l'ennemi visible le plus proche, et compte les réponses « hit » du serveur. Pour avoir le temps, le joueur avait 1 000 000 PV pendant l'essai (réglage du test seulement, pas dans la place).

| Arme | Capture (`captures/armes-speciales/`) | Effets vus pendant le tir | Dégâts constatés |
|---|---|---|---|
| Patin | `52A-patin.jpg` | étincelles ; 213 bandes actives | 4 tirs, 4 tués |
| Caténaire | `52C-catenaire.jpg` | arcs sur l'arme ; 284 bandes | 4 tirs, 11 touches, 7 tués (sauts) |
| Croc | `54B-croc.jpg` | nuage de vapeur | 4 tirs, 4 tués |
| Azote | `54C-azote.jpg` | éclat et brume | 2 tirs, 2 tués |
| Bonbonne | `55C-bonbonne.jpg` | lueur verte à la gueule | 6 tirs, 3 tués |
| Chalumeau | `57B-chalumeau.jpg` | flamme tenue ; 43 bandes, 17 émetteurs | 33 dixièmes de seconde, 14 touches, 4 tués |
| Chalumeau + | `57B-chalumeau-amelioree.jpg` | flamme tenue | 4 dixièmes de seconde, 8 touches, 6 tués |
| Gyroscope | `58A-gyroscope.jpg` | onde violette, lumière sur l'ennemi | 1 tir, 1 tué |
| Gyroscope + | `58A-gyroscope-amelioree.jpg` | onde violette | 1 tir, 5 tués |

Aussi vérifié : les munitions baissent et la recharge les rend ; ranger avec 5 enlève le modèle et rend l'arme normale, qui retire (M4A1 30 → 19) ; aucune erreur de script dans la console.

### Écarts et limites, dits franchement

1. **Pas dans le menu Équipement** : pas de fiche au catalogue, pas d'aperçu, pas de niveau requis, pas de place dans le kit. C'est le gros morceau restant si l'on veut des armes « du jeu » (voir « Où une arme est déclarée »).
2. **Les coéquipiers ne voient ni l'arme ni ses effets** : tout est affiché chez le tireur seulement. Pas essayé à plusieurs joueurs.
3. **Dégâts essayés par l'outil, pas en visant à la souris** : le chemin serveur est le même, mais je n'ai pas visé un ennemi à la main. Le trait qui part vers le point visé (Patin, Caténaire) n'apparaît pas sur les captures, prises entre deux tirs.
4. **Bonbonne tenue trop bas** : elle est en bas à droite, en partie sous le compteur de munitions. La prise est celle de la place de test.
5. **Armes grandes à l'écran** : même échelle 0,3 et même prise que dans « Armes test », mais le champ de vision de LASTSTAND est plus serré (64 contre 70). À régler à l'œil avec l'utilisateur.
6. **Une image d'effet de la Bonbonne n'arrive pas** : avertissement de console `rbxassetid://0 ... No asset content representation found` (numéro écrit dans `Effets.55C-bonbonne`). Cause non cherchée ; à voir avec l'équipe des effets.
7. **Clic droit (viser)** : le zoom du jeu marche encore, mais l'arme spéciale ne bouge pas. Pas de recul, pas de son de tir, pas d'animation de sortie.
8. **Grenades, couteau et recharge de l'arme normale** restent actifs pendant qu'on tient une arme spéciale (R recharge les deux).
9. **Manette et tactile** : pas branchés (clavier et souris seulement).
10. **Touches** : 5 et 6 passent par le système InputAction. Clic, R, 1 et 2 sont lus avec `UserInputService`, parce que le jeu les prend déjà avec `ContextActionService` et qu'une InputAction ne les reçoit alors pas (essayé).
11. **Arme et murs** : le modèle est dans le monde, il peut traverser un mur quand on s'y colle.
12. **Fluidité non mesurée** dans LASTSTAND (Patin, Bonbonne et Croc dépassent 30 000 triangles ; Patin et Caténaire ont beaucoup de bandes).
13. Essayé sur Cap Azur seulement, en solo, quelques minutes.

## Après la séance du joueur-testeur (27/12/2026, soir)

Retours complets : `retours-joueur/seance-1.md`. Ce qui a été fait ensuite, sauvé dans `LASTSTAND-copie.rbxl` (fichier local) :

### Fait : le gros compteur suit l'arme spéciale

`Combat.Hud` affiche maintenant, quand une arme spéciale est tenue, son nom, son chargeur, l'emplacement 5, la réserve « / ∞ » et « RECHARGE ». En rangeant l'arme, il revient à l'arme normale. Vu en jeu : PATIN 5, BONBONNE 16, CHALUMEAU 200, GYROSCOPE 8, GYROSCOPE + 12.

### En essai, derrière deux interrupteurs (éteints au départ)

| Touche | Effet | Réglage dans `StarterPlayerScripts.ArmesSpeciales` |
|---|---|---|
| 7 | tenue ancienne / proposée | `TENUE_PROPOSEE_AU_DEPART`, table `ESSAIS[code].decalage` |
| 8 | recul visuel non / oui | `RECUL_AU_DEPART`, table `ESSAIS[code].recul` |

L'échelle 0,3 choisie par l'utilisateur n'a pas été changée : la tenue proposée ne fait que décaler la prise (en studs, droite / haut / arrière).

| Arme | Décalage proposé | Recul proposé (recul en studs, levée en degrés, durée en s) |
|---|---|---|
| Patin | 0,1 / -0,22 / 0 | 0,16 / 2,2 / 0,28 |
| Caténaire | aucun | 0,1 / 1,4 / 0,2 |
| Croc | aucun | 0,2 / 3 / 0,26 |
| Azote | aucun | 0,07 / 1 / 0,16 |
| Bonbonne | -0,2 / 0,42 / 0,25 | 0,05 / 0,8 / 0,16 |
| Chalumeau et Chalumeau + | 0,18 / -0,3 / -0,25 | 0,012 à 0,016 / 0,15 à 0,2 / 0,1 |
| Gyroscope et Gyroscope + | 0,3 / -0,3 / -0,45 | 0,12 à 0,14 / 2 à 2,4 / 0,22 à 0,24 |

### Planche avant / après

`captures/tenue/planche-tenue.png` (5 armes, ancienne à gauche, proposée à droite), plus les 10 captures séparées dans le même dossier.

Mon avis, à faire trancher par l'utilisateur sur images :

- **Gyroscope et Gyroscope +** : net progrès, l'arme ne touche plus le viseur.
- **Bonbonne** : remontée, elle sort de sous le compteur ; elle reste petite.
- **Patin** : peu convaincant, l'arme descend et sort en partie de l'écran sans paraître moins grosse.
- **Chalumeau** : presque pas de différence visible ; un simple décalage ne suffit pas, il faudrait réduire la taille (non fait, c'est à l'utilisateur de le dire).

### Pas vérifié

- **Recul** : avec la touche 8, l'arme tire toujours (Gyroscope + : 12 → 8 en tenant le clic) et la console reste propre, mais je n'ai pas d'image qui montre le mouvement. À juger en jouant.
- Les ennemis à l'écran changent d'une capture à l'autre (non réglable), et certaines sont teintées de rouge par les dégâts reçus.
- La ligne verte d'aide passe encore sur l'arme (le testeur n'aimait pas) : à déplacer ou à retirer une fois les essais finis.
- Rien changé au son, aux dégâts ni à la difficulté.
## Intégration des armes spéciales : tour 2 (27/12/2026, nuit)

Cap donné par l'utilisateur : on ne travaille que les armes spéciales, pas le jeu de base. Sauvé dans `LASTSTAND-copie.rbxl` (fichier local). Captures : `captures/integration/`.

### Mode d'essai (copie seulement)

Touche **9** en mission : le joueur ne meurt plus (vie tenue très haute par le serveur). Rappuyer sur 9 rend la vie normale. La ligne verte en bas à droite l'indique. Interrupteur général : `MODE_ESSAI` en tête de `ServerScriptService.Survie.Speciales`, **à mettre à false avant toute version jouable**.

### Corrigé

| Défaut | Correction | Vérifié en jeu |
|---|---|---|
| Après une mort ou une fin de mission, le serveur gardait l'arme spéciale « en main » : l'arme normale ne tirait plus et restait cachée | Le serveur range l'arme dès que le joueur n'est plus debout ou change de mission, et accepte « ranger » même mort | Oui : mort avec le Patin en main, tout est remis à zéro ; 2e mission lancée, arme normale puis spéciale utilisables |
| R rechargeait aussi l'arme normale cachée | R ne recharge que l'arme tenue | Oui : chargeur normal inchangé (30) pendant la recharge du Patin |
| Deux appuis sur R relançaient l'effet de recharge ; R chargeur plein jouait l'effet pour rien | Garde côté joueur | Oui |
| La molette changeait d'arme normale sous l'arme spéciale | La molette range l'arme spéciale, comme 1 et 2 | Oui |
| Avec une arme normale à lunette, le clic droit aurait affiché la lunette par-dessus l'arme spéciale | Lunette coupée tant qu'une arme spéciale est tenue | Non (pas d'arme à lunette dans le kit d'essai) |
| La ligne verte d'aide passait sur l'arme | Déplacée tout en bas à droite, sous le compteur | Oui |

### Ajouté (propositions, à faire juger)

- **Visée au clic droit** : l'arme se rapproche du centre (réglage `VISEE`) et un petit point blanc remplace le viseur, que le jeu cache quand on vise. Vu sur Patin et Caténaire.
- **Marques sur les cibles** : un ennemi gelé (Azote) est teinté bleu, empoisonné (Bonbonne) vert, brûlé (Chalumeau) orange, le temps de l'effet. Visible par tous les joueurs. Le dessin est vérifié (marques posées à la main sur 4 ennemis) ; en vrai jeu elles se voient peu, parce que les dégâts proposés tuent presque toujours en un coup.
- **Arcs de la Caténaire** : un trait clair relie la cible aux ennemis voisins touchés. Vérifié par le compte (3 tirs, 9 touches, 6 arcs), pas par une image.

### Aussi vérifié

- Passage de la vague 1 à la vague 2 avec une arme spéciale en main : elle reste en main et tire toujours.
- Console propre sur trois parties (seulement les deux lignes habituelles du jeu).

### Pas vérifié

- **Achats à l'entracte** : pas ouvert la boutique avec une arme spéciale en main.
- **Mort puis réapparition en équipe** : en solo la mort termine la mission ; le retour d'un joueur éliminé n'a pas été essayé.
- **Couteau (V) et grenades (3, 4)** : restent actifs avec l'arme spéciale, le couteau frappe sans geste visible. Laissé tel quel.
- Dégâts toujours essayés par l'outil de tir, pas en visant à la souris : c'est le rôle du joueur critique.
- Tenue, recul, son, dégâts, force des effets : toujours en attente du choix de l'utilisateur.
## Tenue en main : choix de l'utilisateur (28/12/2026)

L'utilisateur a tranché sur la planche `captures/tenue/planche-tenue.png` :

| Arme | Décision | Dans le script `ArmesSpeciales` |
|---|---|---|
| Gyroscope, Gyroscope + | tenue proposée, d'office | table `TENUE` |
| Bonbonne | tenue proposée, d'office | table `TENUE` |
| Patin | ancienne tenue gardée | rien |
| Caténaire, Croc, Azote | inchangés | rien |
| Chalumeau, Chalumeau + | à réduire un peu et à tourner légèrement : **encore en essai**, il n'a pas vu le réglage | table `ESSAIS` (échelle 0,82, rotation), touche 7 pour comparer |

La touche 7 ne sert plus qu'au Chalumeau. État au moment où j'écris : le changement est fait dans le script, **pas encore essayé en jeu ni sauvé** (le joueur critique occupe la fenêtre) ; l'image avant/après du Chalumeau reste à faire.

## Mains sur les armes spéciales (28/12/2026, en chantier)

Demande de l'utilisateur : les armes flottent sans mains. Le jeu de base a ses propres mains : cinq pièces rigides fabriquées par `ReplicatedStorage.FPS.Rig` (L gant gauche, R gant droit, I index, A manche gauche, C manche droite), en tissu, à la couleur de la tenue, posées par les clés d'animation de chaque arme. On les reprend telles quelles (copie des pièces depuis `PlayerGui.ArmeFPS.VueFPS.RigLS`), rien à télécharger.

Dans `ArmesSpeciales` : table `MAINS` (une liste de prises par arme), touche 0 pour passer d'une prise à l'autre (0 = sans mains). Pour l'instant le Croc seul, 4 prises : A classique, B sous le tambour, C à une main, D mains rapprochées. **Pas encore essayé en jeu** ; la planche de 4 images reste à faire, et les autres armes attendent le choix de l'utilisateur.
## Mains du Croc et Chalumeau : essayés en jeu (28/12/2026)

Remplace les mentions « pas encore essayé » des deux sections précédentes. Sauvé dans `LASTSTAND-copie.rbxl`.

### Mains (touche 0, éteintes au départ)

- La copie des cinq pièces de mains du jeu s'affiche bien dans le monde, à la couleur de tenue de la classe jouée. Console propre.
- Réglages retenus pour l'essai : mains à 0,85 de leur taille d'origine ; manches allongées (gauche x 2,4, droite x 1,5) pour que leur bout sorte de l'écran ; gant droit posé sur le col de la crosse, incliné de 20°.
- Planche : `captures/mains/planche-mains-croc.png` (4 prises : A gauche sous les canons, B gauche devant le tambour, C une main arme remontée, D deux mains arme remontée), plus les 4 captures entières.
- **Constat** : dans la tenue actuelle du Croc, la poignée est juste sous le bord bas de l'écran et sous le bandeau du jeu, donc **la main droite ne se voit pas** (prises A et B) ; seul le bras gauche apparaît. Elle ne se voit que si l'arme remonte d'environ 0,2 stud (prises C et D).
- Limites : gants rigides (doigts non pliés autour de l'arme, comme dans le jeu de base), gants sombres sur une arme sombre, pas de geste de recharge ni de tir. Les mains ne se rangent pas pendant la visée : pas regardé.
- Les valeurs finales ont été essayées en réglage à la volée, puis écrites dans la table `MAINS` ; pas relancé après cette écriture.

### Chalumeau

`captures/tenue/planche-chalumeau.png` : avant (échelle 0,3) / après (réduit à 0,82 et tourné de 14°, léger roulis). Après, on lit la buse, les ailettes rouges, les bonbonnes et le manomètre au lieu d'un tube gris. Le réglage proposé est actif au départ ; touche 7 pour comparer. En attente de l'avis de l'utilisateur.

### Tenue d'office (Gyroscopes, Bonbonne)

Écrite dans la table `TENUE`. Mêmes valeurs que la « tenue proposée » déjà vue en jeu ; pas re-capturée depuis le passage en d'office.

### Retours de la séance 2 du joueur critique, pas encore traités

`retours-joueur/seance-2.md`. À regarder ensuite : un clic court part parfois en 2 coups (Gyroscope, Azote) ; anneau blanc qui reste près du viseur après un tir de Gyroscope ; en visée, l'arme ou son nuage cache la cible (Caténaire, Croc, Azote) ; aucun trait ni impact visible pour le Patin et la Bonbonne ; Chalumeau trop faible à côté des autres (dégâts : choix de l'utilisateur) ; le « 5 » du compteur se lit comme un chargeur.
## Mains : reprises des poses des armes du jeu (28/12/2026, demande de l'utilisateur)

L'utilisateur : « pour faire les mains regarde ce qui a déjà été fait avec les autres armes ». Remplace l'essai précédent (prises réglées à l'œil, rangé dans `captures/mains/essai-1-a-l-oeil/`).

### Ce que fait le jeu

Chaque arme du jeu (`ReplicatedStorage.FPS.ls01` à `ls50`) donne, dans son clip `idle`, la place des cinq pièces de mains dans le repère de l'arme, dont l'origine est la poignée. Familles relevées :

| Famille | Armes du jeu | Main droite | Main gauche (centre du gant, depuis la poignée) |
|---|---|---|---|
| Crosse droite | 29 Olympia, 17 Model 1887, 15 Kar98k, 25 M1 Garand, 28 PPSh | inclinée de 28° | à plat, 1,06 stud devant, à hauteur de la poignée |
| Poignée pistolet | 3 M4A1, 12 SPAS-12, 38 M60, 2 AK-47… | droite | à plat, 1,0 à 1,1 devant, 0,25 plus haut |
| Mitraillette courte | 4 MP5, 9 MP40, 30 Uzi, 19 P90 | droite | à plat, 0,45 à 0,7 devant |
| Poignée avant verticale | 44 Striker, 23 AUG, 22 MP7, 20 RPG-7 | droite | redressée de 76°, 0,66 à 1,13 devant |
| Arme de poing | 6 Desert Eagle, 13 M1911, 43 Python, 46 M9 | droite | en coupe sous la main droite |

Dans le jeu de base aussi, la main droite est sous le bord de l'écran : on ne voit que le bras gauche.

### Ce que fait maintenant `ArmesSpeciales`

Pour une arme spéciale, la table `MAINS` dit de quelle arme du jeu on prend la pose de chaque main (`droite`, `gauche`). Le gant droit est posé sur l'attache `MainDroite`, la main gauche est alignée en longueur sur l'attache `snap` (en général `MainGauche`). Mains à leur vraie taille (k = 1) : l'écart des attaches du Croc (1,01 stud) est presque celui de l'Olympia (1,06). Seule retouche : la manche gauche est allongée (x 1,8) pour que son bout sorte de l'écran.

### Planche du Croc

`captures/mains/planche-mains-croc.png` : A pose de l'Olympia, B pose du SPAS-12, C pose du Striker, D pose d'une arme de poing (rien de visible : les deux mains sont sous l'écran). Essayé en jeu, console propre, sauvé. Les autres armes attendent le choix.

### Correspondances proposées pour la suite (pas encore faites)

Patin : famille poignée pistolet (M60). Caténaire : poignée pistolet (M4A1). Azote : poignée avant verticale (AUG), à incliner. Chalumeau : poignée avant verticale ou poignée pistolet, à voir en image. Gyroscope : arme de poing, main droite seule (règle validée), donc rien de visible sans remonter l'arme. Bonbonne : aucune arme du jeu ne s'y prête (sarbacane sans poignée), prise à inventer.
## Mains : choix de l'utilisateur et les 9 armes (28/12/2026)

L'utilisateur : « la A mais faut que la main aille plus bas chercher la poignée qu'on a créée sur l'arme et fais pareil pour les prochaines ».

- Croc : prise A (pose de l'Olympia) retenue. La main gauche est maintenant posée sur la poignée cordée sous les canons (attache `MainGauche`), en hauteur aussi : centre du gant 0,09 stud sous l'attache (paume sous la poignée).
- Même règle pour toutes : pose d'une arme du jeu, puis main gauche posée sur l'attache `MainGauche` de l'arme spéciale (`bas = -0.09` pour une poignée couchée, `bas = 0` pour une poignée debout).
- Table `MAINS` : Croc = Olympia ; Patin = M60 + main du SPAS-12 sous la pompe ; Caténaire = M4A1 + main du Striker (poignée debout) ; Azote = AUG ; Chalumeau et + = M4A1, main sous la coque ; Gyroscope et + = arme de poing, main droite seule (sous l'écran, rien de visible) ; Bonbonne = deux mains sous le tube, mains réduites à 0,6 (à taille 1 elles cachent l'arme) : prise inventée, à faire valider.
- Les mains sont maintenant affichées d'office (`MainsVarianteLS = 1`) ; la touche 0 les enlève.
- Planche : `captures/mains/planche-mains-9-armes.png`. Essayé en jeu sur les 9, console propre, sauvé.
- Pas fait : inclinaison de la main sur la poignée avant de l'Azote ; mains pendant la visée, le tir et le rechargement (elles suivent l'arme, sans geste).
## Animations : moteur commun et un module par arme (27/12/2026, nouveau chef Studio)

Demande de l'utilisateur : mains et port, sortie et rangement, recharge, animations, étape par étape avec 4 choix, une discussion par arme. Consignes : `animations/CONSIGNES.md`. Tour de Studio : `animations/TOUR.md` (`tour.ps1`).

- Sauvegarde d'avant : `sauvegardes/avant-animations-2026-12-27.rbxl`.
- Nouveau dossier `ReplicatedStorage.AnimationsSpeciales` : `Moteur`, `Gants`, `Banc` et un module par arme (`52A-patin` … `58A-gyroscope`). Version de référence sur le disque : `animations/commun/` et `animations/<code>/Animations.luau`, envoyés par `animations/pousser.ps1` (local, rien sur Roblox).
- `StarterPlayerScripts.ArmesSpeciales` **remplacé** par `animations/commun/ArmesSpeciales.client.luau` : il ne garde que les touches, les tirs, les effets et les états ; tout ce qui bouge passe par le Moteur. L'ancienne table `MAINS` est devenue la variante A de l'étape `mains` de chaque arme (même pose).
- Mains : les gants du jeu, refaits phalange par phalange côté client (EditableMesh, rien d'envoyé). Tenue de la classe jouée lue dans l'attribut `PersonnageLS` (59 à 62).
- Touches : 5 sortir / ranger ; 6 arme suivante ; N inspecter ; essais : **0 variante suivante**, **7 rejouer le geste**, **8 ralenti**, 9 sans mort. Les anciennes touches 7 (tenue), 8 (recul) et 0 (cacher les mains) n'existent plus : la tenue fait partie de l'étape `mains`, le recul de l'étape `tir`. En attendant ces choix : petit recul et décalage de visée provisoires (`Moteur.TIR_PROVISOIRE`, `Moteur.VISEE_PROVISOIRE`).
- Chalumeau : son port réduit (0,82, tourné de 14°) est la variante A de ses mains, **toujours pas validé**.
- `ESSAIS = true` en tête du script client (touches 0, 7, 8 et titre vert) : **à mettre à false avant toute version jouable**, comme `MODE_ESSAI` du serveur.
- Essayé en jeu le 27/12 (Cap Azur) : les 9 armes sortent, tir, recharge calée sur le serveur, visée, inspection, changement de variante, retour à l'arme normale, arme retirée quand le joueur tombe ; console propre ; place sauvée.
- Pas essayé : événements de clip, recharge à vide, tirs alternés, clone dans un groupe, gestes propres aux versions améliorées.
- Passation de l'ancien chef Studio (27/12, des informations, pas des décisions) : avis de la session principale sur les mains du Croc = prise D avec des gants plus clairs et des doigts visibles (l'utilisateur, lui, a choisi A ; les gants peuvent être éclaircis par `Gants.ECLAT`, réglage commun) ; une image d'effet de la Bonbonne (<numero>) ne s'affiche peut-être pas ; Patin (57 272 triangles), Bonbonne (44 266) et Croc (42 432) sont lourds ; l'avertissement de console « No asset content representation found » ne vient pas de nos scripts.

## Deux fenêtres Studio, recul à ressort, plugins (27/12/2026 soir, chef Studio des animations)

Demande de l'utilisateur : « il y a 2 fenetre roblox studio sois sur de les utiliser et va chercher sur internet des plug in interessant puis ameliore tes agents animations avec les plug in ».

- **Fenêtre 2 (« Test d'armes », place d'origine des modèles) = poste de banc seulement.** `animations/banc2.ps1` y pose les modules lus sur le disque (`ServerStorage.BANC_CLONE`) et, avec `-Fond`, les mains et matières du jeu d'origine lues dans `scratch-2026-12-25-a69aff` (`BANC_FPS`, `BANC_GUNSMITH`). Tout est `Archivable = false` : rien n'est sauvé là-bas, on n'y pousse rien, on n'y lance pas Play. File d'attente à part : `tour.ps1 … -Fenetre 2` (dossier `tour2`, `TOUR2.md`).
- `Gants.FPS()`, `Gants.atelier()` et `Moteur` cherchent d'abord dans le jeu, sinon dans ces dossiers de banc (et les armes dans `ArmesEssai`).
- **Recul à ressort** dans `commun/Moteur.luau` (`tir.<variante>.ressort = { p, r, hasard, raideur, amorti }`, figé pour les planches par `"ressort"`). Mesuré sur le banc de la fenêtre 2. **Pas poussé dans la fenêtre 1, pas essayé en jeu** (l'utilisateur jouait dans les deux fenêtres). Copie de l'ancien moteur : seulement dans la place (ReplicatedStorage.AnimationsSpeciales) et dans la sauvegarde.
- `CONSIGNES.md` § 9 à 12 : deux fenêtres, ressort, dix règles d'animation, plugins.
- **Plugins : rien d'installé, rien de téléchargé.** Apex Animator (gratuit, Creator Store <numero>), Moon Animator (payant) et l'éditeur d'animation de Studio fabriquent des animations à publier sur Roblox : pas notre voie (gestes par le code, rien à envoyer). Skills d'animation trouvés sur GitHub (nonlooped/roblox-suite, sentinelcore/roblox-skills) : seulement du texte sur AnimationTrack, rien sur les armes à la première personne. On a pris les techniques (ressort, règles d'animation), pas les outils.
- Pas vérifié : l'image du banc dans la fenêtre 2 (Play en cours au moment de l'essai).
- 27/12, 20 h 05 : l'utilisateur veut juger **en jeu** (« j'ai besoin de visuel directement dans roblox studio que je puisse essayer et voir dans le jeu »). Fenêtre 1 réservée à ses essais : plus de banc là-bas, les discussions n'y font que pousser et un essai court (`CONSIGNES.md` § 0). Les 7 modules sont poussés avec 4 variantes de mains (Caténaire, Azote, Bonbonne, Gyroscope poussés par le chef depuis le disque après contrôle sur le banc de la fenêtre 2). **Place pas encore sauvée** (Play en cours).
- 27/12, 20 h 15 : **mains absentes une fois chez l'utilisateur** (console : « Failed to create empty EditableMesh … memory budget limits », puis `Patine:69 … AddUV`). Cause retenue : la réserve de mémoire des maillages modifiables est pleine un instant au début d'une partie (contrôle fait dans sa partie : la création remarche ensuite, et nos gants ne gardent aucun maillage modifiable). Correctif dans le code commun : `Gants` réessaie 12 fois en 3 s et nettoie tout si ça échoue ; le script client reprend l'arme 2 s plus tard (4 fois au plus) tant que les gants manquent. **Code commun repoussé dans la fenêtre 1** (Gants, Moteur avec le recul à ressort, Banc, script client), actif au prochain Play. Vérifié sur le banc de la fenêtre 2 ; **le cas de la réserve pleine n'a pas pu être reproduit**, et rien n'est encore essayé en jeu ni sauvé (Play de l'utilisateur en cours).
- 27/12, 20 h 20 : nouvelle demande de l'utilisateur au chef Studio : « plutot que de me montrer sur roblox studio prend des screens ». `CONSIGNES.md` § 0 refait : on livre des **planches de captures prises en jeu** (fenêtre 1), on ne lui demande plus de jouer. Les deux fenêtres étaient restées en Play (écran de fin de mission, bouton « Voir le bilan » sans effet sur mes clics, aucune entrée souris reçue par le jeu) : rien arrêté, demandé à l'utilisateur d'appuyer sur Stop. Toujours pas sauvé.
- 27/12, 20 h 42 : l'utilisateur a arrêté ses deux parties. **Place sauvée** (LASTSTAND-copie.rbxl) avec les 7 modules et le code commun du soir. Essai en jeu fait par le chef : gants créés (35 pièces), Caténaire, Bonbonne et Gyroscope pris avec leurs 4 prises de mains, un tir (8 → 7), console sans erreur. Planches de captures en jeu rangées dans `<code>/planches/mains-jeu.png` pour ces trois armes et envoyées à l'utilisateur. Pas fait : le Gyroscope + en image, le recul à ressort en jeu (aucune variante ne s'en sert encore), le cas de la réserve de mémoire pleine.
- 27/12, 22 h 25 : limite d'usage atteinte vers 20 h 55, trois discussions coupées en plein tour (Patin, Caténaire, Chalumeau). Le chef a retiré deux tickets restés bloqués : anim-chalumeau (fenêtre 1, pris à 20 h 52) et anim-patin (fenêtre 2, pris à 20 h 52). Les deux fenêtres étaient en Edit, rien ne traînait dans le Workspace. File de la fenêtre 1 ensuite : Gyroscope, Bonbonne, Caténaire, Azote. Le Chalumeau et le Patin reprennent un ticket quand ils repartent.
- 27/12, 22 h 50 : la discussion du Chalumeau, en reprenant après la coupure, avait relancé une partie sans avoir le tour ; les autres rendaient leur ticket en boucle. Le chef a arrêté cette partie (22 h 32), sauvé la place avec les 7 modules à jour (patin 8081, caténaire 1805, croc 6720, azote 9994, bonbonne 2714, chalumeau 7251, gyroscope 1232), puis repris en jeu les mains du Gyroscope (C corrigée), du Gyroscope + (A à D), de la Bonbonne et de la Caténaire. Planches : `58A-gyroscope/planches/mains-jeu.png` et `mains-jeu-plus.png`, `55C-bonbonne/planches/mains-jeu.png`, `52C-catenaire/planches/mains-jeu.png`, envoyées à l'utilisateur. Console sans erreur. Pendant cette partie, quelqu'un d'autre a bougé le joueur et tiré quelques secondes (sans doute l'utilisateur dans la fenêtre) : sans conséquence, captures refaites. Restent à capturer en jeu : sortie C de l'Azote, sorties C et D du Patin, sorties du Chalumeau (base et +), recharge du Croc.
- 27/12, 22 h 55, demande d'effet en attente (Bonbonne, étape tir) : si l'utilisateur garde un geste où l'embout va à la bouche, passer `DUREE_SOUFFLE` de 0,10 à environ 0,14 s dans `ReplicatedStorage.Effets.55C-bonbonne` (le souffle part entre 0,12 et 0,16 s après le clic). Fléchette en vol peu visible : à revérifier en jeu par la discussion Bonbonne avant toute retouche. Rien de changé pour l'instant.
- 27/12, 23 h 20 : fléchette de la Bonbonne mesurée en vol par sa discussion : elle existe mais fait 0,03 × 0,02 × 0,17 stud, donc invisible. Le chef a ajouté un ESSAI dans `ReplicatedStorage.Effets.55C-bonbonne` (fonction `lancer`, 37425 → 38669 caractères) : attribut du joueur `VolFlechetteLS` = "A" comme avant, "B" grossie ×4, "C" traînée verte, "D" grossie ×3 + traînée. Sans attribut, rien ne change. Syntaxe vérifiée, pas encore essayé en jeu, **à sauver**. À faire ensuite : l'utilisateur choisit sur captures, le chef fige la lettre et retire l'essai.
- 27/12, 23 h 20 : place sauvée par le chef (modules des étapes sortie, recharge et tir poussés depuis 22 h 50, plus l'essai de fléchette de la Bonbonne).
- 27/12, 23 h 30 : premier essai en jeu des 4 fléchettes par la Bonbonne : elles marchent mais aucune ne se voit depuis les yeux du joueur (vues par le bout, brume devant). Essais renforcés par le chef (38669 → 38771) : B ×7, C traînée 0,4 stud / 0,45 s / lumineuse, D ×6 + traînée + vol à 55 studs/s. **À sauver**, pas essayé en jeu. Piste suivante si ça ne suffit pas : départ depuis la gueule vue à l'écran.
- 27/12, 23 h 29 : place sauvée (essais de fléchette renforcés compris).
- 27/12, 23 h 35 : deuxième essai en jeu par la Bonbonne : seule la D (grosse, lente, traînée) se voit, un trait vert de la gueule au viseur ; B et C partent trop vite pour la capture. Essais refaits par le chef et **sauvés** (38889) : A témoin, B taille d'origine + traînée + vol lent 55, C ×6 + vol 90 + traînée 0,8 s, D ×6 + traînée 0,45 s + vol lent 55. À savoir : la touche 8 (ralenti) ne ralentit pas les effets, seulement le geste.
- 27/12, 23 h 40 : troisième essai en jeu par la Bonbonne : la fléchette grossie ne se voit pas (vue par le bout), seule la traînée compte ; la traînée de la variante rapide disparaissait à l'impact avec la copie. Corrigé et **sauvé** par le chef (39130) : taille d'origine partout, A témoin, B lent 55 + traînée 0,4, C rapide 90 + traînée 0,4, D lent 55 + traînée 0,8 de large ; à l'impact la copie devient invisible et la traînée finit de s'effacer (Debris, 0,45 s).
- 27/12, 23 h 45 : quatrième essai en jeu par la Bonbonne : la correction marche. Planche `55C-bonbonne/planches/vol-jeu-4.png` montrée à l'utilisateur dans la discussion Bonbonne (son avis : C, puis D). **En attente de son choix** ; ensuite le chef fige la lettre dans l'effet, retire l'attribut d'essai, règle `DUREE_SOUFFLE` selon le geste de tir retenu, et sauve.
- 27/12, 23 h 45 : les 7 discussions attendent un choix de l'utilisateur (Croc : recharge ; Azote : recharge ; Patin, Caténaire, Chalumeau, Gyroscope : sortie ; Bonbonne : geste de souffle et trait de la fléchette). Tous les modules poussés sont sauvés (patin 8081, caténaire 10908, croc 17925, azote 22327, bonbonne 6793, chalumeau 7251, gyroscope 7587). Banc éclairé ajouté au code commun (Banc 3978), vérifié en image dans la fenêtre 2 (première image lisible du banc), poussé dans la fenêtre 1 et sauvé. Remarque commune des discussions : elles ne voient que des instants figés, jamais le geste en mouvement.
- 27/12, 23 h 55 : sur proposition de la discussion principale, le chef a filmé en jeu (une seule partie, 23 h 43 à 23 h 51, console sans erreur) l'étape en attente de chaque arme : A, B, C, D à la suite, à vitesse normale, chacune deux fois. Fichiers (26 à 30 s, 40 à 45 Mo, 1360 × 624, avec le son) : `52A-patin/planches/video-sortie.mp4`, `52C-catenaire/planches/video-sortie.mp4`, `54B-croc/planches/video-recharge.mp4`, `54C-azote/planches/video-recharge.mp4`, `55C-bonbonne/planches/video-tir.mp4` et `video-flechette.mp4`, `57B-chalumeau/planches/video-sortie.mp4` et `video-sortie-plus.mp4`, `58A-gyroscope/planches/video-sortie.mp4` et `video-sortie-plus.mp4`. **Non visionnées par le chef** (aucun outil pour lire un mp4). Chaque discussion les montre à l'utilisateur. Avis transmis : variété des sorties (trois « de l'épaule » possibles : Azote B choisie, Patin C, Chalumeau D) ; traînée de la fléchette à affiner après son choix.
- 28/12, 0 h 05 : **choix de l'utilisateur, fléchette de la Bonbonne : « Le C »** (trait fin, vol rapide), rapporté par la discussion Bonbonne. Le chef a figé ce réglage dans `ReplicatedStorage.Effets.55C-bonbonne` (38573 caractères) : traînée verte 0,4 de large, 0,45 s, vol à 90 studs/s, taille d'origine ; l'attribut d'essai `VolFlechetteLS` est retiré. Vérifié en jeu : 4 fléchettes tirées, 4 avec traînée, 90 studs/s, console sans erreur. Sauvé. Pas décidé : affiner le trait (plus fin, plus vert, fondu au départ), geste de souffle et `DUREE_SOUFFLE`.
- 28/12, 0 h 10 : **choix de l'utilisateur, tir de la Bonbonne : « Le A »** (souffle sec, droit à la bouche), rapporté par la discussion Bonbonne. Le chef a passé `DUREE_SOUFFLE` de 0,10 à 0,14 s dans l'effet 55C-bonbonne (38647), sauvé, pas encore essayé en jeu : la Bonbonne vérifie à son prochain passage que la fléchette part pendant le souffle. La Bonbonne passe à l'étape sortie.
- 28/12, 0 h 30 : retouches acceptées par l'utilisateur (« Ok pour tout » dans la discussion principale). Traînée de la fléchette de la Bonbonne affinée dans l'effet 55C-bonbonne (39210) : demi-largeur 0,11 (au lieu de 0,2), vert (70,235,45), LightEmission 0,45, naît en pointe sur 8 studs de vol ; vitesse inchangée (90). Sauvé, vu en jeu (`55C-bonbonne/planches/trait-fin-jeu.jpg`), console sans erreur. Retouche du départ de la sortie C du Patin transmise à anim-patin. Entre 0 h 14 et 0 h 22 l'utilisateur jouait lui-même dans la copie (le chef a gardé le tour). Pour lancer une partie quand la fenêtre a changé de taille : cliquer par `instance_path` `LocalPlayer.PlayerGui.LastStand.Frame.Jouer` puis `...Frame.Départ`, et remettre `ArmeVoulueLS` à nil avant de la poser.
