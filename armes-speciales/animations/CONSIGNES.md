# Animations des armes spéciales : consignes communes

> **Note du 29/12/2026.** Le Chalumeau (57B, base et amélioré) a été abandonné par l'auteur et retiré du dépôt. Ce texte le cite encore, tel qu'il a été écrit : les fichiers `57B-…` dont il parle n'existent plus ici. Il reste six armes et sept modèles.

Pour les 7 discussions d'armes. Tenu par le chef Studio. À lire en entier avant de commencer.

## 0. PRIORITÉ (27/12, 20 h 20) : l'utilisateur choisit sur des CAPTURES PRISES EN JEU

Ses derniers mots (au chef Studio, après avoir essayé lui-même en jeu) : « plutot que de me montrer sur roblox studio prend des screens ». Avant, dans la discussion du Croc : « j'ai besoin de visuel directement dans roblox studio que je puisse essayer et voir dans le jeu ». Les deux ensemble (lecture du chef Studio) : **il veut voir le vrai jeu, mais c'est nous qui prenons les images**. Ne lui demande plus de lancer Play ni d'appuyer sur des touches. **Cette section passe avant les § 4, 6 et 9 quand ils la contredisent.**

1. **Ce que tu livres à chaque étape = une planche de captures prises EN JEU** (fenêtre 1, vraie partie, vraie lumière, vraies mains), montrée dans ta discussion avec `SendUserFile`, avec ton avis en deux lignes. Pas une capture du banc, pas un « va essayer ».
   - Poses fixes (mains, visée, repos) : 2 × 2, une image par variante, **même endroit et même direction du regard** pour les 4.
   - Gestes (sortie, rangement, recharge, tir, inspection) : **une ligne par variante, 4 à 6 instants** figés avec `AnimFigeLS` (« sortir:0.35 »), pour qu'il lise le mouvement.
   - Texte lisible sur chaque image : la lettre et le nom de la variante (c'est `bande.ps1` qui l'écrit).
2. Les variantes restent poussées et jouables (il peut toujours essayer s'il en a envie), mais **ce n'est plus ce qu'on lui demande**.
3. **Fenêtre 1 = captures en jeu, avec le tour**, vite (vise 4 minutes) : Play, « Lancer la partie », `ArmeVoulueLS`, `AnimEtapeLS`, `AnimVarianteLS`, `AnimFigeLS`, touche 9, `screen_capture` côté Client, console, Stop, tour rendu. **Plus aucun banc dans la fenêtre 1.**
4. **Fenêtre 2 = banc** (`banc2.ps1`) : régler, mesurer, vérifier qu'aucune variante ne plante avant de pousser. Ses images ne vont pas à l'utilisateur.
5. **Studio en Play sans que tu l'aies lancé** : n'arrête rien, ne clique rien ; rends le tour et préviens le chef Studio. (Le 27/12 à 20 h 20 c'est arrivé ; il a appuyé sur Stop à 20 h 37. Depuis, les deux fenêtres sont en Edit et la place est sauvée.)
6. Les clics envoyés au jeu se donnent **en coordonnées de la vue du jeu** (`workspace.CurrentCamera.ViewportSize`, par exemple 1094 × 510), pas en pixels de la capture (1368 × 638). Le plus sûr : `instance_path` du bouton.
7. Dis « poussé, à sauver » au chef Studio : lui seul sauve, quand Studio est en Edit.

Ordre des armes (touche 6, ou `ArmeVoulueLS` avec le code) : Patin, Caténaire, Croc, Azote, Bonbonne, Chalumeau, Chalumeau +, Gyroscope, Gyroscope +.

## 1. Le but et la méthode

Chaque arme a son design fini (`armes/<code>/FINI.md`, **on ne change jamais le design**). Il reste à faire ses gestes. On avance **étape par étape, une seule à la fois**, comme pour le design :

1. Tu prépares **4 variantes** (A, B, C, D) de l'étape en cours, vraiment différentes entre elles.
2. Tu les montres **en image** à l'utilisateur dans ta discussion : une planche (voir § 6), plus la façon de les essayer lui-même dans Studio.
3. Tu donnes **ton avis** en une ou deux phrases (laquelle, pourquoi).
4. Tu **attends son choix**. Rien n'est validé à sa place. Tu ne commences pas l'étape suivante avant.
5. Son choix fait : tu l'écris dans `choix` du module, tu notes l'étape dans `laststand-copie/animations/<code>/SUIVI.md`, tu passes `etape` à la suivante.

Étapes, dans l'ordre (l'utilisateur peut en enlever) :

| N° | `etape` | Contenu |
|---|---|---|
| 1 | `mains` | Mains et port : où sont les mains, les doigts, où est l'arme à l'écran |
| 2 | `sortie` | Sortie et rangement |
| 3 | `recharge` | Recharge (les idées déjà proposées sont dans le FINI.md) |
| 4 | `tir` | Recul et geste au tir |
| 5 | `visee` | Visée au clic droit : ni l'arme ni son nuage ne cachent la cible |
| 6 | `repos` | Repos, marche, course |
| 7 | `inspection` | Inspection (touche N) et première prise en main, façon COD Zombies |
| 8 | `vide` | Chargeur vide, puis couteau et grenade avec l'arme en main |
| 9 | sons | Sons de sortie, tir, recharge : à la fin, c'est lui qui choisit |

Chalumeau et Gyroscope : la version améliorée doit aussi se distinguer par ses gestes (table `amelioree` du module).

## 2. Parler à l'utilisateur

- En **français**, en le **tutoyant**. Messages **courts**. **Des images plutôt que du texte.**
- Il choisit dans ta discussion. Tu ne lui envoies **pas de notification** : seul le chef Studio le fait.
- Dis franchement ce qui n'est pas vérifié.
- Dégâts, munitions, prix, sons, difficulté, durées : des propositions, c'est lui qui décide.
- Style voulu : méchant, réaliste, détaillé, inspiré de COD Zombies mais original. Une seule grosse pièce vedette par arme : les gestes la mettent en valeur.

## 3. Ce que tu as le droit de toucher

| Tu peux | Tu ne peux pas |
|---|---|
| `laststand-copie/animations/<ton code>/` (ton module `Animations.luau`, tes planches, `SUIVI.md`) | `laststand-copie/animations/commun/`, `pousser.ps1`, `tour.ps1`, `bande.ps1`, ce fichier |
| Pousser **ton** module dans Studio, pendant ton tour | Les modules des autres armes |
| Lancer et arrêter **tes** essais en jeu, pendant ton tour | Sauver la place (`save_place`) : seul le chef Studio le fait |
| Lire tout le reste | Le modèle de l'arme, ses effets (`ReplicatedStorage.Effets`), `Survie.Speciales`, le jeu de base |

Besoin d'un changement dans le code commun, dans un effet (nuage qui cache la cible, double tir…) ou dans le modèle ? **Demande au chef Studio** (`SendMessage`, son identifiant est dans ton brief), en une phrase précise. N'y touche pas toi-même.

Règles de sécurité, sans exception :

- Travailler seulement dans `laststand-copie/LASTSTAND-copie.rbxl` (fenêtre Studio « LASTSTAND-copie », `studio_id` dans ton brief). L'autre fenêtre Studio (« Test d'armes ») : ne pas y toucher. Le jeu d'origine (dossier voisin `scratch-2026-12-25-a69aff`) est en lecture seule.
- **Ne rien publier.** Rien sur GitHub. Aucun envoi sur Roblox (image, maillage, animation, son), aucun téléchargement, aucun plugin sans le oui explicite de l'utilisateur. Les gestes sont faits **par le code** : il n'y a rien à envoyer.
- Mots de passe, clés, connexions : lui seul.
- N'arrêter que les programmes que tu as lancés. Pas d'informations personnelles dans des requêtes externes.
- Pas de git ici (pas de dépôt) : ne rien valider, ne rien remiser.

## 4. Le tour de Studio

Une seule fenêtre Studio pour tout le monde : **une seule discussion à la fois** s'en sert. Hors de ton tour, tu prépares sans Studio (écrire les variantes dans ton module, relire le FINI.md, préparer la planche).

```
powershell -NoProfile -ExecutionPolicy Bypass -File laststand-copie/animations/tour.ps1 -Attendre -Nom <ton nom> -Pour "planche mains"
```

À lancer **en arrière-plan** (`run_in_background`) : la commande rend la main quand c'est ton tour. `TOUR.md` montre qui a le tour.

Pendant ton tour :

1. `get_studio_state` d'abord. Si Studio est en **Play** et que ce n'est pas toi qui as lancé : **l'utilisateur joue**. N'arrête rien, ne lance pas le banc : attends et réessaie plus tard.
2. Fais ton travail **vite** (vise moins de 10 minutes) : tes variantes sont déjà écrites.
3. À la fin : partie arrêtée, **mode Edit**, banc rangé (`B.ranger()`), puis :

```
powershell -NoProfile -ExecutionPolicy Bypass -File laststand-copie/animations/tour.ps1 -Rendre -Nom <ton nom>
```

Rends toujours le tour **avant** d'écrire à l'utilisateur et d'attendre son choix. Ne garde jamais le tour pendant une attente.

La fenêtre Studio doit rester ouverte et **non réduite**, sinon les captures sont blanches. Si une capture est blanche : dis-le au chef Studio, ne touche pas aux fenêtres.

Blender (rarement utile ici) : un seul rendu à la fois sur le PC (16 Go), avec le verrou `laststand-rendu` comme dans `armes/<code>/rendre.ps1`.

## 5. Comment ça marche

Tout est côté client, dans `ReplicatedStorage.AnimationsSpeciales` :

- `Moteur` : place à chaque image l'arme, les deux gants articulés, les avant-bras et les pièces mobiles.
- `Gants` : les gants du jeu, phalange par phalange (rien d'envoyé sur Roblox).
- `Banc` : montre une arme figée à un instant, en mode Edit, pour les planches.
- **un module par arme** (`54B-croc`, …) : c'est ton fichier. La version de référence est sur le disque : `laststand-copie/animations/<code>/Animations.luau`. Tu modifies le disque, puis tu pousses.

Pousser ton module (pendant ton tour) :

```
powershell -NoProfile -ExecutionPolicy Bypass -Command "& ./laststand-copie/animations/pousser.ps1 -Quoi 54B-croc"
```

La commande affiche une ligne de Luau : exécute-la avec `execute_luau` (datamodel **Edit**). Elle répond `ok` ou `SYNTAXE …`. Poussé pendant une partie, le module ne compte qu'à la partie suivante.

Repère : X = droite, Y = haut, la bouche vers -Z. Unités : **studs à l'écran** et **degrés** (`r = V(lever, tourner, rouler)`). Un point Blender du FINI.md (x, y, z) devient `Moteur.blender(x, y, z)` = (-y, z, -x) × 0,3. Pièces mobiles : celles qui ont un Motor6D dans le modèle (liste dans `roblox/studio/effets/BRANCHER.md` et dans le modèle `ReplicatedStorage.ArmesSpeciales.<code>`). Le moteur les déplace par `C0` ; les effets écrivent `Transform` : les deux s'ajoutent. Une pièce soudée ne peut pas bouger (le moteur avertit en console) : demande au chef Studio.

### Format du module

```lua
local V = Vector3.new
return {
	etape = "mains",            -- l'étape que l'utilisateur est en train de choisir
	choix = { },                -- { mains = "B", sortie = "A" } : seulement ce qu'il a validé
	groupes = { Tambour = { "Tambour", "Vitre", "Nuage" } },  -- pièces qui bougent ensemble
	clones = { TambourNeuf = "Tambour" },  -- double d'UNE pièce (chargeur neuf…), caché tant qu'une clé ne dit pas v = 1
	mains = { A = {…}, B = {…}, C = {…}, D = {…} },
	sortie = { A = { nom = "…", sortir = clip, ranger = clip }, … },
	recharge = { A = { nom = "…", recharger = clip, rechargerVide = clip }, … },
	tir = { A = { nom = "…", tir = clip, enVisee = 0.6 }, … },      -- ou tirs = { clip, clip } joués à tour de rôle ; ressort = {…} : voir § 10
	visee = { A = { nom = "…", p = V(…), r = V(…) }, … },            -- déplacement de l'arme en visée
	repos = { A = { nom = "…", marche = { amp = 0.03, freq = 0.55, roule = 1 }, course = { p =, r =, amp =, balance =, freq = }, souffle = { p =, r =, periode = 3.5 } }, … },
	inspection = { A = { nom = "…", inspecter = clip, premiere = clip }, … },
	vide = { A = { nom = "…", pose = { p =, r = } }, … },
	amelioree = { recharge = { A = … }, choix = { … } },  -- gestes propres à la version améliorée (Chalumeau, Gyroscope)
}
```

Chaque variante a un `nom` court : il s'affiche en jeu en haut de l'écran.

**Variante de `mains`** :

| Champ | Sens |
|---|---|
| `droite`, `gauche` | numéro d'une arme du jeu dont on reprend la pose de main (`ls01` à `ls50` ; familles dans `laststand-copie/ETAT.md`, section « Mains »). Sans `gauche` : arme à une main |
| `snap` | attache ou pièce où la main gauche vient se poser (en général `"MainGauche"`, la poignée créée sur l'arme) |
| `bas` | hauteur du gant sous ce point : `-0.09` poignée couchée (défaut), `0` poignée debout |
| `g`, `gr` / `dp`, `dr` | retouche de la main gauche / droite : décalage (V) et rotation en degrés autour du creux de la main |
| `doigtsG`, `doigtsD` | un nombre ou 5 `{ index, majeur, annulaire, auriculaire, pouce }` : 0 = pose du jeu, 1 = poing serré, -1 = main ouverte |
| `coudeG`, `coudeD` | décalage du coude (V) ; `allongeG` (1,8), `allongeD` (1) : longueur de manche |
| `k` | taille des mains (1 = vraie taille) |
| `tenue` | port de l'arme : `{ p = V(…), r = V(…), echelle = 1 }` (place à l'écran, rotation, taille) |

**Clip** (un geste) :

```lua
{ duree = 2.4, fondu = 0.08, garde = false, boucle = false, pret = 1.0,
  arme  = { { 0 }, { 0.4, p = V(-0.05, 0.12, 0), r = V(8, 0, 28), e = "sortie" }, { 2.4 } },
  mainG = { { 0 }, { 0.5, vers = "Tambour", p = V(-0.1, -0.1, 0), ferme = 0.3 }, { 2.2 } },
  mainD = { … },
  pieces = { Tambour = { { 0 }, { 0.9, p = V(-0.35, -0.3, 0), r = V(0, 0, 40) }, { 1.0, v = 0 }, { 2.2, v = 1 } },
             Volant = { axe = V(1, 0, 0), { 0, a = 0 }, { 1, a = 360 } },
             TambourNeuf = { { 0, dans = "mainG", p = V(0, 0.12, 0), v = 1 }, { 1.6, v = 1 } } },
  evenements = { { 0.9, function(mot) … end } } }
```

- Une piste = des clés `{ t, … }` triées par temps. Clé vide `{ t }` = au repos. `e` = courbe d'arrivée : `doux` (défaut), `lineaire`, `entree`, `sortie`, `rebond`, `elastique`, `sec`.
- `arme` : `p` et `r` s'ajoutent à la tenue ; l'arme pivote autour de la main droite.
- `mainG` / `mainD` : `p` décale la main ; `vers = "Pièce ou attache"` l'envoie sur ce point (elle suit la pièce si elle bouge) ; `r` la tourne ; `ferme = 0.3` ou `doigts = { … }` pour les doigts.
- `pieces` : `p`, `r` autour du pivot de la pièce ; `axe` + `a` pour tourner autour d'un axe ; `v = 0 / 1` cacher / montrer ; `dans = "mainG"` : la pièce est tenue dans la main. `pivot = V(…)` pour un autre centre.
- `duree` de la recharge : le moteur étire le geste pour qu'il dure **exactement** le temps du serveur (Patin 2,4 s ; Caténaire 2,2 ; Croc 2,6 ; Azote 2 ; Bonbonne 2,4 ; Chalumeaux 3 ; Gyroscopes 2 : des propositions).
- `garde = true` : reste sur la dernière clé (rangement). `pret` : moment où l'on peut tirer pendant une sortie.
- Tant qu'une étape n'a ni choix ni essai, le moteur met le minimum : un petit recul et un décalage de visée provisoires.

Essayé par le chef Studio sur le Croc : mains, doigts, tenue, clips d'arme, pièce mobile en groupe, clone, `vers`, `dans`, sortie, rangement, recharge calée sur le serveur, visée, inspection, les 9 armes en main, console propre. **Pas essayé** : `evenements`, `rechargerVide`, `tirs` multiples, un clone dans un groupe, `amelioree`. Un défaut du moteur ? Dis-le au chef Studio.

## 6. Faire une planche

### Banc (mode Edit, sans lancer la partie) : le plus rapide

`require` garde la première version lue : il faut passer par un clone neuf à chaque fois.

```lua
local c = game.ServerStorage:FindFirstChild("BANC_CLONE") if c then c:Destroy() end
c = game.ReplicatedStorage.AnimationsSpeciales:Clone() c.Name = "BANC_CLONE" c.Archivable = false c.Parent = game.ServerStorage
local B = require(c.Banc)
B.montrer("54B-croc", "mains", "B")                        -- arme et mains au repos, vue du joueur
-- B.montrer("54B-croc", "recharge", "A", "recharger", 0.9) -- geste figé à 0,9 s
-- B.montrer("54B-croc", "visee", "C", nil, nil, { vise = 1 }) -- en visée ; { vitesse = 23, course = true } en course
return "ok"
```

Puis `screen_capture` (Edit). L'image est aussi rangée en `.jpg` dans le dossier `tool-results` de ta discussion : le chemin est écrit dans le résultat. Instant suivant sans tout refaire : `require(game.ServerStorage.BANC_CLONE.Banc).aller("recharger", 1.3)`. Voir les doigts de près : `B.tourner(V(-0.6, 0.2, -0.6), V(0.3, -0.6, -1.6), 40)`.

**Toujours à la fin :**

```lua
require(game.ServerStorage.BANC_CLONE.Banc).ranger() game.ServerStorage.BANC_CLONE:Destroy() return "range"
```

Le banc ne montre pas les effets (flamme, arcs, nuage) : pour le tir et la visée, passe par le jeu.

### En jeu

1. `start_stop_play` (start), attendre ~9 s, cliquer en (282, 419) (« Lancer la partie »), attendre ~9 s.
2. `execute_luau` côté **Client** : `game.Players.LocalPlayer:SetAttribute("ArmeVoulueLS", "54B-croc")`, puis au besoin `AnimEtapeLS` ("recharge"), `AnimVarianteLS` ("B"), `AnimFigeLS` ("recharger:0.9" fige le geste ; `nil` le libère).
3. Touche **9** : sans mort. `screen_capture` côté Client. `video_capture` marche (fichier .mp4 dans `AppData\Local\Roblox\tmp-capture-storage` : copie-le dans ton dossier si tu veux le montrer).
4. `get_console_output` : rien de rouge. Puis `start_stop_play` (stop).

Les images des armes peuvent mettre jusqu'à 45 s à arriver au premier lancement.

### Assembler

```
powershell -NoProfile -ExecutionPolicy Bypass -File laststand-copie/animations/bande.ps1 -Plan <plan.json>
```

Le format du plan est en tête de `bande.ps1`. Mains et port : 2 lignes de 2 images. Gestes : **une ligne par variante, 4 à 6 instants** en colonnes. Range la planche dans `laststand-copie/animations/<code>/planches/` et montre-la à l'utilisateur (lien cliquable ou `SendUserFile`), avec ton avis.

### Lui faire essayer

Tes 4 variantes restent dans le module : il les voit en jeu. À lui écrire, en deux lignes :

> Dans Studio : Play, « Lancer la partie », touche **5**, puis **6** jusqu'à voir le nom de l'arme. **0** = variante suivante (son nom s'affiche en haut), **7** = rejouer le geste, **8** = ralenti, **9** = sans mort, **N** = inspecter, **R** = recharger.

Ordre des armes avec la touche 6 : Patin, Caténaire, Croc, Azote, Bonbonne, Chalumeau, Chalumeau +, Gyroscope, Gyroscope +.

## 7. Défauts déjà notés (séance du joueur critique et limites connues)

À traiter à l'étape concernée, ou à signaler au chef Studio si c'est un effet :

- **Toutes** : la main droite est presque toujours sous le bord de l'écran. Le bandeau « Clic droit · Viser » du jeu cache le bas de l'arme (jeu de base : on n'y touche pas).
- **Patin** : aucun projectile, trait ni impact visible ; arme très longue à l'écran.
- **Caténaire** : en visée, cache les ennemis à droite du point.
- **Croc** : en visée, le nuage blanc de bouche couvre le centre.
- **Azote** : en visée, le nuage cache la zone à droite ; un clic court tire plusieurs coups ; la main gauche n'est pas inclinée comme la poignée avant penchée.
- **Bonbonne** : fléchette invisible en vol ; mains réduites à 0,6 et prise inventée, jamais validée.
- **Chalumeau** : port réduit à 0,82 et tourné de 14° **jamais validé** (planche `laststand-copie/captures/tenue/planche-chalumeau.png`) ; flamme trop courte ; la version de base lit comme un tube gris.
- **Gyroscope** : un clic part en 2 coups ; anneau blanc qui reste près du viseur ; aucune main visible. **Gyroscope +** : ne se distingue pas assez.

## 8. Fin d'étape et fin d'arme

- Après chaque choix : `SUIVI.md` (étape, les 4 variantes en une ligne chacune, le choix et ses mots exacts, ce qui reste à vérifier).
- Ton rapport de fin de tour arrive au chef Studio tout seul : commence-le par ce qui est fait et dis si un module est **poussé et à sauver**.
- Une leçon utile aux autres : une ligne dans `roblox/MEMO-agents.md` (ajout seulement), format `- [agent] problème : cause : solution (vérifié/supposé)`.
- Une arme est finie quand toutes ses étapes sont validées par l'utilisateur, essayées en jeu, sans erreur en console, et notées dans son dossier.

## 9. Deux fenêtres Studio (ajout du 27/12, demande de l'utilisateur : « il y a 2 fenêtres roblox studio, sois sûr de les utiliser »)

| | Fenêtre 1 : « LASTSTAND-copie » | Fenêtre 2 : « Test d'armes » |
|---|---|---|
| `studio_id` | `<studio_id>` | `<studio_id>` |
| Sert à | essais **en jeu**, pousser ton module, banc aussi | **banc seulement** (mode Edit) : régler les poses, faire les planches |
| File d'attente | `tour.ps1 -Attendre -Nom <nom>` | `tour.ps1 -Attendre -Nom <nom> -Fenetre 2` (et `-Rendre … -Fenetre 2`) |
| Interdit | sauver | **`pousser.ps1`, Play, sauver, toute modification** hors des objets `BANC_…` : c'est la place d'origine des modèles |

Les deux files sont indépendantes : tu peux attendre dans les deux, mais **ne garde jamais un tour sans t'en servir**.

**Banc dans la fenêtre 2** : il lit tes modules directement **sur le disque** (pas besoin de les avoir poussés dans la fenêtre 1).

```
powershell -NoProfile -ExecutionPolicy Bypass -File laststand-copie/animations/banc2.ps1
```

Exécute la ligne affichée (`execute_luau`, Edit, `studio_id` de la fenêtre 2) : elle répond `modules ok`. Si elle ajoute `MANQUE …`, relance avec `-Fond` (mains et matières du jeu). Ensuite, sans étape de clone :

```lua
local B = require(game.ServerStorage.BANC_CLONE.Banc)
B.montrer("54B-croc", "mains", "B") return "ok"
```

À la fin : `require(game.ServerStorage.BANC_CLONE.Banc).ranger()` (laisse `BANC_CLONE`, `BANC_FPS` et `BANC_GUNSMITH` en place : ils ne sont jamais sauvés). Relance `banc2.ps1` à chaque changement de ton module.

- Décor et lumière ne sont pas ceux de la fenêtre 1 : **toutes les images d'une même planche viennent de la même fenêtre**.
- Les modèles sont les mêmes armes (dossier `ArmesEssai`), mais c'est la fenêtre 1 qui fait foi : l'essai en jeu se fait toujours là.
- L'utilisateur joue parfois lui-même dans l'une ou l'autre fenêtre. `get_studio_state` avant tout : en **Play** sans que tu l'aies lancé, **tu n'arrêtes rien** et tu ne lances pas le banc ; rends ton tour, réessaie plus tard.
- État au 27/12, 20 h : banc de la fenêtre 2 **essayé par les nombres** (Croc et gants créés en 1,4 s, recul mesuré), **pas encore vu en image** : la fenêtre était en Play (l'utilisateur). Ta première capture là-bas sert de contrôle : si l'image est fausse (mains absentes, arme mal placée, décor gênant), dis-le au chef Studio et reviens à la fenêtre 1.

**Vidéo d'une étape (ajout du 27/12, 23 h 55).** Pour montrer un geste en mouvement : en jeu, pose `ArmeVoulueLS` et `AnimEtapeLS`, attends 5 s, `video_capture` (start), puis dans un seul `execute_luau` côté Client : pour chaque lettre, `p:SetAttribute("AnimVarianteLS", lettre)` (joue le geste une fois), `task.wait(3.4)`, `local a = p.ArmesSpeciales.EssaiRejouer a:Fire(true) a:Fire(false)` (le rejoue, comme la touche 7), `task.wait(3.4)` ; puis `video_capture` (stop). Le chemin du .mp4 est dans le résultat : copie-le en `<code>/planches/video-<etape>.mp4` et montre-le avec SendUserFile. Compte 30 s et 45 Mo par vidéo. Les effets ne suivent pas le ralenti (touche 8) : filme à vitesse normale.

**Banc éclairé (ajout du 27/12, 23 h 40).** Dans une place sombre (la fenêtre 2 est de nuit), `Banc.montrer` pose maintenant trois lampes avec son décor ; `B.ranger()` les enlève. Refaites `banc2.ps1` avant votre prochain passage au banc pour l'avoir. Vérifié en image : `commun/banc-eclaire.jpg`. Le banc sert à régler ; ce qu'on montre à l'utilisateur reste pris en jeu.

**Ticket resté bloqué (ajout du 27/12, 22 h 25).** Si la discussion en tête de file garde le tour plus de 15 minutes alors que la fenêtre est en Edit, ne touchez pas à la file : écrivez au chef Studio, qui retire le ticket. Pour attendre votre tour, lancez `tour.ps1 -Attendre` en arrière-plan (run_in_background) : la commande vous réveille, pas besoin de surveiller. Si votre tour est coupé (limite d'usage, erreur), à la reprise regardez `tour.ps1 -Etat` : votre ticket a pu être retiré, reprenez-en un. **Ne relancez jamais Play en reprenant sans avoir revérifié que vous avez le tour.** Si, à votre tour, Studio est en Play sans vous : gardez votre ticket et écrivez au chef Studio, ne le rendez pas pour en reprendre un (ça fait tourner la file à vide).

## 10. Recul à ressort (ajout au moteur, étape `tir`)

Technique des moteurs de tir à la première personne : chaque coup donne une impulsion à un ressort amorti, l'arme revient toute seule, et des tirs rapprochés **s'additionnent** (un clip, lui, repart de zéro à chaque coup).

```lua
tir = { A = { nom = "Sec et lourd", enVisee = 0.6,
	ressort = { p = V(0, 0.02, 0.10), r = V(4, 0, 0), hasard = V(0.4, 0.8, 0.5), raideur = 170, amorti = 16 },
	tir = clip },   -- le clip reste possible en plus : chien, culasse, doigts, pièces
} }
```

- `p`, `r` : le **sommet** du recul pour un coup (studs, degrés). `hasard` : écart au hasard ajouté à `r` à chaque coup (degrés).
- `raideur` : 120 mou et lent, 170 normal, 250 sec et nerveux. `amorti` : 10 rebondit, 16 revient net, 24 revient sans dépasser.
- Repères : arme de poing `p = V(0, 0.01, 0.06)`, `r = V(3, 0, 0)` ; arme lourde `p = V(0, 0.03, 0.14)`, `r = V(5, 0, 0)` ; jet continu (Chalumeau) : petits coups rapides, `p` de 0,005 à 0,01, c'est l'addition qui fait la poussée.
- Planche : `B.montrer(code, "tir", "A", "ressort", 1)` fige l'arme au sommet du recul (0,5 = à mi-course). Le mouvement lui-même ne se juge qu'en jeu (touche 7, puis 8 pour le ralenti).
- État au 27/12 : mesuré sur le banc de la fenêtre 2 (1 coup : sommet atteint en 0,08 s, revenu en 0,3 s ; 4 coups rapprochés : le recul monte de 40 %, puis retour à zéro ; même mouvement à 30, 60 et 240 images par seconde). Poussé et sauvé dans la fenêtre 1 le 27/12. En jeu, le tir sans `ressort` marche toujours ; **la première variante qui s'en sert fera le premier essai en jeu du ressort** : regarde-le au ralenti et dis au chef Studio ce que tu vois.

## 11. Bien animer : ce que font les animateurs (tiré des outils et guides d'animation, à appliquer à la main dans tes clips)

1. **Anticipation** : avant un grand geste, un petit geste dans l'autre sens (0,05 à 0,12 s). L'arme descend un peu avant de monter, la main recule avant de frapper.
2. **Dépassement puis retour** : on n'arrive jamais pile. Dépasse de 5 à 15 %, puis reviens (`e = "rebond"`, `"elastique"`, ou une clé de plus). Plus la pièce est lourde, plus le retour est lent.
3. **Décalage** : tout ne bouge pas en même temps. L'arme part, les mains suivent 0,03 à 0,08 s après, les petites pièces encore après. La main **arrive sur la pièce avant** que la pièce bouge, et **reste** un instant après.
4. **Rythme** : un choc dure 0,04 à 0,10 s (`e = "entree"` pour frapper, `"sortie"` pour se poser). Une pose à lire dure 0,15 à 0,30 s. Une recharge = 3 à 5 temps nets, pas un mouvement continu à vitesse égale.
5. **Montrer la vedette** : pendant la recharge et l'inspection, roule ou tourne l'arme (20 à 40°) pour présenter la pièce vedette à la caméra. Rien d'important hors de l'écran plus de 0,2 s.
6. **Le poids** : une arme lourde démarre lentement, s'arrête avec un léger affaissement (-0,01 à -0,03 en Y après l'arrêt), ne tremble pas. Une arme légère est vive et rebondit.
7. **Les doigts racontent** : ouvre la main avant de saisir (`doigts` négatifs), referme en arrivant (`ferme = 0.4` et plus). Une main qui glisse sans changer de forme paraît collée.
8. **Visée** : le point de visée et la cible restent dégagés ; l'arme sort du centre, les mouvements sont réduits (`enVisee`).
9. **Courbes différentes** par piste : si `arme`, `mainG` et la pièce ont toutes des clés aux mêmes instants avec la même courbe, le geste paraît mécanique. Décale les clés de quelques centièmes.
10. **Contrôle** : regarde chaque geste au ralenti (touche 8). Sur la bande, choisis les instants qui racontent : départ, anticipation, extrême, dépassement, repos.

## 12. Plugins (recherche du 27/12)

- **Aucun plugin à installer pour l'instant, et tu n'en installes aucun** : toute installation demande le oui de l'utilisateur, et c'est lui qui la fait.
- L'éditeur d'animation de Studio et les plugins d'animation (Apex Animator, Moon Animator) fabriquent des animations qu'il faut **publier sur Roblox** pour les jouer dans un jeu : ce n'est pas notre voie (rien à envoyer, gestes par le code). Leurs bonnes idées sont dans les § 10 et 11.
- Les skills du serveur Roblox Studio restent utiles : `rbx-debug` (points d'arrêt), `rbx-perf-profiling` (si un geste fait ramer). `get_best_practices` avant tout code qui touche une API du moteur.
- Si tu as le skill `roblox-vfx` dans ta liste : lis-le avant de régler un **effet** de tir (flash, étincelles, fumée). Les effets déjà validés par l'utilisateur ne changent pas ; son outillage Python ne marche pas ici (pas de Python).
