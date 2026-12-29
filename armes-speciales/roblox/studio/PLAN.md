# Montage des armes dans Roblox Studio : plan

> **Note du 29/12/2026.** Le Chalumeau (57B, base et amélioré) a été abandonné par l'auteur et retiré du dépôt. Ce texte le cite encore, tel qu'il a été écrit : les fichiers `57B-…` dont il parle n'existent plus ici. Il reste six armes et sept modèles.

Écrit le 26/12/2026 à 23 h 25 par le chef de l'équipe Studio. **En attente** : rien n'est ouvert, rien n'est envoyé, Studio n'a pas été touché.

Départ : message de `roblox-armes` disant que son travail est fini, ou demande directe de l'utilisateur.

## Où en sont les livraisons (23 h 23, contrôle de dates et de tailles)

Commande : `& .\roblox\studio\verifier-livraisons.ps1`

| Arme | Livraison | Pièces | Triangles | Images |
|---|---|---|---|---|
| 52A Patin | à jour | 17 | 57 272 | 41 |
| 52C Caténaire | à jour | 36 | 39 009 | 32 |
| 54B Croc | modèle réassemblé après la fiche | 26 | 42 432 | 54 |
| 54C Azote | à jour | 17 | 35 102 | 39 |
| 58A Gyroscope | à jour | 39 | 34 472 | 38 |
| 58A Gyroscope amélioré | poignée pas recuite | 39 | 34 472 | 43 |
| 57B Chalumeau, deux versions | pas livré | | | |

- « À jour » ne veut pas dire « corrigé » : les défauts de `controle/rapport.md` peuvent encore faire changer ces fichiers.
- Les armes dépassent le budget de 30 000 triangles du `LISEZ-MOI.md`, surtout le Patin. À mesurer dans Studio avant d'en faire un problème.
- Envoi prévu à ce stade : 231 images (153 Mo) et 6 modèles, plus les 2 Chalumeaux et jusqu'à 14 images d'effets. Compte exact à refaire au signal.

## Mise à jour du 27/12, 0 h 25 : tout est livré et vérifié

Ce paragraphe remplace le tableau ci-dessus. `verifier-livraisons.ps1` : OUI pour les 8 modèles. Lumière : garder l'option `emission` par défaut, la correction n'est plus faite deux fois (vérifié dans les 8 fiches). Le Chalumeau amélioré a son propre modèle. Liste à envoyer : `ENVOI.md`. Écarts connus : `roblox/LIVRAISON.md`. À regarder en premier : tambour du Croc, courants des Gyroscopes.

**En attente de l'utilisateur** : Studio ouvert, accord d'envoi, compte, confidentialité.

## Mise à jour du 27/12, 0 h 35 : accord reçu, Studio ouvert

- Accord de l'utilisateur pour tout envoyer (`ENVOI.md`), avec Asset Privacy **activé avant**. Compte : celui connecté dans Studio, pas un groupe.
- Place de test : `roblox/studio/LASTSTAND-armes-test.rbxlx`, faite par `fabriquer-place.ps1`. Fiches, montage et effets sont dans `ServerStorage` ; tous les modules se chargent dans Studio.
- Se servir de `roblox/studio/Montage.luau` (teinte corrigée), pas de celui de `import/`.
- Lumière mesurée : émission multipliée par la couleur et par l'alpha, teinte lue en linéaire.
- Reste à faire par l'utilisateur : Asset Privacy (`create.roblox.com` ne s'ouvre pas dans mon navigateur), publier la place en privé (sans quoi Studio ne donne aucune permission d'envoi), autoriser le dossier.

## Étape 1 : vérifier

1. Relancer `verifier-livraisons.ps1` : tout doit être « OUI ».
2. Regarder les comparaisons Blender de chaque arme, y compris gauche et joueur.
3. Relire `controle/rapport.md` : quels défauts sont corrigés, lesquels sont acceptés. Une image envoyée puis recuite serait à renvoyer.
4. Une arme en retard ne bloque pas les autres. Je le dis à `roblox-armes` et je commence par ce qui est prêt.

5. Attendre le message « tout est livré » de `roblox-armes` : à 23 h 27, toutes les armes étaient encore en cuisson et tous les manifestes seront refaits. Le tableau ci-dessus est donc provisoire.
6. Lumière : `retouches.py` corrige maintenant force et teinte. Vérifier que `manifeste.py` ne corrige pas une deuxième fois ; sinon monter avec `emission = "brute"`. Signalé à `roblox-armes`.

## Étape 2 : demander à l'utilisateur, une seule fois

- Ouvrir Roblox Studio sur une place de test **neuve**, pas celle du jeu.
- Autoriser l'envoi : nombre exact de modèles et d'images, liste, taille, et nom du compte ou du groupe lu dans Studio.

Sans son oui, rien ne part. Mots de passe, clés et permissions : lui seul.

**Un seul expéditeur : moi.** Les sous-discussions n'envoient jamais rien. Cela évite les doubles et garde l'envoi égal à ce qui a été autorisé. Les numéros reçus vont dans `import/identifiants.luau`, qui appartient à `import-studio` : je travaille sur une copie dans `roblox/studio/` et je lui donne les numéros.

## Étape 3 : les 5 sous-discussions

| Nom | Travail | Écrit dans | Dossier dans la place |
|---|---|---|---|
| `studio-gravite-feu` | Gyroscope et Chalumeau, versions améliorées comprises ; **arme pilote** | `roblox/studio/gravite-feu/` | `ServerStorage/Armes/58A*`, `57B*` |
| `studio-elec` | Patin, Caténaire | `roblox/studio/elec/` | `ServerStorage/Armes/52A`, `52C` |
| `studio-froid` | Croc, Azote | `roblox/studio/froid/` | `ServerStorage/Armes/54B`, `54C` |
| `studio-effets` | effets de tir, lueurs, pièces mobiles | `roblox/studio/effets/` | `ServerStorage/Effets` |
| `studio-controle` | comparaisons, côté gauche, vue joueur, fluidité, mémoire | `roblox/studio/controle/` | `ServerStorage/Controle` |

**Ouverture en deux temps**, pour ne pas faire répéter la même erreur à trois équipes :
1. `studio-gravite-feu` et `studio-controle` : arme pilote.
2. Les trois autres dès que l'arme pilote est réussie, avec la méthode corrigée dans leur consigne.

## Étape 4 : l'arme pilote, Gyroscope normal (58A)

Pourquoi elle : une arme avec verre, transparence, lumière, texte, trou noir et 25 pièces mobiles. Si elle passe, les autres sont plus simples. Et c'est la première à avoir eu ses fichiers d'import.

1. `import/essai-lumiere.luau` **avant** l'arme : il répond à la question « la lumière est-elle éteinte par une couleur sombre ? » sans rien envoyer. S'il montre que oui, prévenir `roblox-armes` avant d'envoyer les images du Gyroscope amélioré.
2. Envoyer cette arme seulement : 1 modèle et 38 images.
3. `Montage.monter`, puis `Montage.verifier` : liste d'écarts vide.
4. Captures droite, gauche et joueur, avec le même cadrage que les images validées.
5. Je regarde, je fais corriger, puis je montre à l'utilisateur.

À trancher sur cette arme, car la documentation ne suffit pas :

| Question | Si ça rate |
|---|---|
| Taille et sens à l'arrivée | `Montage.luau` corrige ; sinon refaire l'export |
| Textures réduites par Roblox ? | noter la taille réelle, revoir le découpage des images |
| Relief dans le bon sens | contrôler les tangentes avec `roblox-armes` |
| Ordre des couches transparentes (courants, verre, disque) | moins de couches, ou verre plus discret |
| Force des lumières | réglage `gainLumiere`, sinon couleur recuite |
| Pivots des pièces mobiles | faire tourner chaque `Motor6D` d'un quart de tour, regarder |

## Étape 5 : les autres

- Ordre : Caténaire, Azote, Patin, Croc, Gyroscope amélioré, Chalumeau, Chalumeau amélioré. Le Croc attend son tambour corrigé, le Chalumeau sa livraison.
- Les versions améliorées réutilisent la forme de la version de base si les deux fichiers sont identiques : seules les images changent.
- Effets : d'abord ce qui est validé (flamme et volets du Chalumeau, arcs au repos, lueurs). Les idées non validées restent éteintes et sont montrées à l'utilisateur en petites vidéos, une arme à la fois.
- À harmoniser par `studio-effets` : les modules électriques s'appellent avec `effet:tirer()`, les autres avec `effet.tirer()`. Une seule façon de faire pour tous.
- La Bonbonne s'ajoute à la fin par la même méthode, quand elle aura son `FINI.md`.

## Partage de Studio

Une seule fenêtre pour tous. Le tour est donné par moi, par message, et noté dans `roblox/studio/TOUR.md`.

- Sans le tour : lire et préparer des fichiers seulement.
- Avec le tour : ne modifier que son dossier. Finir en mode édition, test arrêté, éclairage et caméra remis.
- Un seul test en jeu, une seule capture ou un seul enregistrement à la fois.
- Je sauve la place entre deux tours.
- Au début de chaque tour, vérifier le nom de la place. Si c'est celle du jeu : ne rien toucher et me prévenir.

## Règles à recopier dans chaque consigne

1. Charger d'abord les skills : `list_roblox_skills`, `rbx-import-asset`, `rbx-permissions`, `rbx-scene-analysis`, `rbx-perf-profiling`, puis `get_best_practices`. Effets : `roblox-vfx:roblox-vfx`.
2. Lecture seule : `scratch-2026-12-25-a69aff/LASTSTAND` (le jeu), `armes/`, `roblox/<code>-<nom>/`, `roblox/import/`, `roblox/effets/`. Pour changer un script, le copier dans son dossier `roblox/studio/`.
3. Lire `roblox/MEMO-agents.md`, puis le compléter en ajout seulement.
4. N'envoyer aucun fichier sur Roblox. L'importeur envoie par défaut : ne pas l'utiliser sans moi.
5. Rendus et cuissons Blender : verrou `laststand-rendu`. N'arrêter que les programmes qu'on a lancés. Aucun plugin nouveau.
6. Défaut de modèle ou de texture, défaut de dessin : me le dire, je transmets à la bonne discussion.
7. Demandes de l'utilisateur à respecter : aucun éclair sur le rail du Patin ni sur les tôles de la Caténaire ; croc avant du Croc fixe, rien devant ses canons ; mains lisibles des deux côtés ; poignée avant de l'Azote penchée ; Gyroscope à une main, griffes fixes ; seul le feu est coloré sur le Chalumeau de base.
8. PC de 16 Go partagé : pas de Blender pendant une mesure de fluidité.
9. Dire honnêtement ce qui n'a pas été vérifié.

## Fiche de contrôle, une par arme

- Image Studio à côté de l'image validée : droite, gauche, joueur.
- Triangles, mémoire des textures, nombre de pièces, images par seconde.
- `Montage.verifier` sans écart, pièces mobiles essayées une par une.
- Textes lisibles à l'endroit des deux côtés.
- Écarts restants, dits simplement.

Images de référence dans `armes/` :

| Arme | Droite | Gauche | Joueur |
|---|---|---|---|
| Patin | `52A-patin/rendus/v2-deux-cotes/hero.png` | `52A-patin/rendus/v2-cote-gauche/gauche.png` | même dossier, `joueur.png` |
| Caténaire | `52C-catenaire/rendus/final-complet/hero.png` | même dossier, `gauche.png` | `joueur.png` |
| Croc | `54B-croc/rendus/p7-final/hero.png` | `cote-gauche/gauche.png` | `cote-gauche/joueur.png` |
| Azote | `54C-azote/rendus/v2-final3/hero.png` | même dossier, `gauche.png` | `joueur.png` |
| Chalumeau | `57B-chalumeau/rendus/v14-finale/oA5.png` | **manque** pour la base | **manque** |
| Chalumeau amélioré | même dossier, `qB5.png` | `qB4.png` | **manque** |
| Gyroscope | `58A-gyroscope/rendus/final-gauche/hero.png` | même dossier, `gauche.png` | `joueur.png` |
| Gyroscope amélioré | `58A-gyroscope/rendus/final/ahero.png` | `58A-gyroscope/rendus/final-gauche/agauche.png` | même dossier, `ajoueur.png` |

Vues manquantes du Chalumeau : comparer aux rendus faits par `roblox-armes`, ou demander ces vues à la discussion du Chalumeau.

## Ce qui reviendra à l'utilisateur

1. La place de test et l'accord d'envoi.
2. L'arme pilote montée.
3. Les animations et effets de tir, presque tous non validés.
4. La taille des armes en main : elles font 6 à 9 studs de long, plus qu'un personnage. `Montage.luau` sait les réduire, la bonne valeur se choisit à l'œil.
5. Les images finales. Mettre les armes dans le jeu sera une demande à part.

## Prévenir l'utilisateur

Sa demande : « notifie moi quand il en aura besoin ».

- Seulement quand il doit agir : ouvrir Studio, accord d'envoi, choix d'animation ou d'effet, image finale. Jamais pour un simple avancement. Regrouper les demandes.
- Dans l'ordre : poser la question dans ma discussion, puis `PushNotification` (une phrase en français, moins de 200 caractères : quoi faire et où), puis un court message à <discussion>, qui relaie si la notification ne part pas.
- Les sous-discussions ne le notifient jamais : elles passent par moi.

## Terminé quand

Les six armes et les deux versions améliorées sont montées dans la place de test, chacune avec sa fiche de contrôle, et l'utilisateur les a vues.

## Bonbonne (55C), livree le 27/12 a 0 h 36

- Controle : OUI (dates et tailles), 44 266 triangles, 28 pieces. Vue joueur Blender regardee : tres proche, vipere lisible.
- Liste d'envoi a part : ENVOI-55C.md. Pas d'envoi sans l'accord de l'utilisateur ; fichiers pas encore copies dans envoi/.
- Piece Fond : DoubleSided reste desactive. Sans poignee, detente ni crosse : ne rien ajouter.
- A regarder en premier dans Studio : la vipere en vue joueur.
- La place ouverte a ete fabriquee avant : y ajouter sa fiche et son module d'effets au moment du montage.

## Dossier d'envoi

- Studio a refuse roblox/studio/envoi (sous AppData ; cause exacte non confirmee). Copie identique dans <dossier-local> a autoriser par l'utilisateur. A supprimer a la fin, avec son accord.

## Mise a jour du 27/12 : Gyroscope reussi, methode pour les autres

- 39 pieces, 34 892 triangles affiches, 38 appels de dessin, aucun ecart. Planche : `rendus/58A-gyroscope/comparaison.png`.
- Memoire des textures : 52,5 Mo pour toute la place pendant l'essai (l'arme seule n'est pas isolee). 60 images par seconde sur ce PC, arme seule a l'ecran.
- Pas encore vu : pieces mobiles en mouvement, effets.
- **Changement : chaque sous-discussion envoie les fichiers de ses armes**, uniquement ceux des listes `ENVOI.md` et `ENVOI-55C.md`, empreinte verifiee. Un fichier n'a qu'un seul expediteur.
- Repartition : gravite-feu = Gyroscope ameliore, les deux Chalumeaux. elec = Patin, Catenaire. froid = Croc, Azote. effets = 14 images d'effets et modules. controle = Bonbonne, puis controle de toutes les armes.
- Ordre des tours : donne par le chef, par message.
## Choix de l'utilisateur

- 27/12/2026 : Gyroscope, tir **avec toutes les idees** (anneaux, disque, courant, bagues, detente, charge, bille). Taille en main : B, echelle 0,3 (reponse « 2 », comprise comme la deuxieme image).

## A la fin

- Prevenir par SendMessage la discussion « Mettre LASTSTAND a jour sur GitHub » (<discussion>) quand tout est monte, regle et controle : un seul message, avec la liste des fichiers finaux (reglages, effets, fiches, planches). Pas avant.

## Etat au 27/12/2026, apres le tour des effets

- 9 modeles montes, lumiere reglee, planches et fiches dans rendus/<code>/ ; effets des 9 armes dans ServerStorage.Effets et ReplicatedStorage.Effets ; EssaiArme branche (Branchement) avec tenue par MainDroite ; place sauvee version 18.
- Tirs : seul le Gyroscope de base est choisi (toutes les idees). Les 8 autres attendent le choix de l'utilisateur (planches rendus/en-jeu/tirs-1.png et tirs-2.png).
- Reste : choix des tirs, memoire par arme, Bonbonne petite en main, avertissements d'images d'effets en console, budget de triangles depasse (Patin 57 272, Bonbonne 44 266, Gyroscopes 34 904), experience privee a verifier, dossier Documents\Armes-envoi a proposer de supprimer, prevenir la discussion GitHub a la fin.

## Choix du 27/12/2026 : tirs

L'utilisateur garde le tir avec les idées pour TOUTES les armes (réponse « Toutes les armes »). `choisi = true` sur les 9 modèles dans `effets/Branchement.luau` et dans les deux copies de la place (ServerStorage.Effets et ReplicatedStorage.Effets).

## Contrôle du 27/12/2026

Mémoire calculée par arme dans `controle/rapport.md` (plafond, surestimé). Fiches complétées d'une section « Relecture ». Reste : fluidité du Croc et de l'Azote avec effets, mémoire réelle ; bloqué tant que la fenêtre Studio est réduite (vue 3D blanche = fenêtre réduite dans la barre des tâches).
