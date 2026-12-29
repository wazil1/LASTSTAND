# Animations des armes spéciales

Les gestes des armes vues par le joueur : mains, sortie, recharge, recul, visée. Tout est fait **par le code**, côté client. Aucune animation n'est publiée sur Roblox.

**Travail en cours.** Ce dossier est une photo prise le 28/12/2026 à 00 h 35. L'auteur choisit étape par étape, sur 4 variantes (A, B, C, D) montrées en images. Ce qui n'a pas de choix n'est pas décidé.

## Où on en est

| Arme | mains | sortie | recharge | tir | visee | repos | inspection | vide | Étape en cours |
|---|---|---|---|---|---|---|---|---|---|
| Patin (`52A-patin`) | **C** | **C** |  |  |  |  |  |  | recharge |
| Caténaire (`52C-catenaire`) | **B** | **C** |  |  |  |  |  |  | recharge |
| Croc (`54B-croc`) | **B** | **C** | **D** | **D** |  |  |  |  | visee |
| Azote (`54C-azote`) | **B** | **B** | **B** | **C** |  |  |  |  | visee |
| Bonbonne (`55C-bonbonne`) | **C** |  |  | **A** |  |  |  |  | sortie |
| Gyroscope (`58A-gyroscope`) | **B** | **B** |  |  |  |  |  |  | recharge |

Ordre des étapes : mains, sortie, recharge, tir, visée, repos, inspection, vide, puis les sons. Le détail de chaque choix, avec les mots exacts de l'auteur, est dans `<code>/SUIVI.md`.

## Ouvrir en premier

1. `CONSIGNES.md` : la méthode, le format d'un module, les règles d'animation. Les § 5, 10 et 11 servent pour écrire un geste.
2. `<code>/SUIVI.md` de l'arme qui t'intéresse.
3. `<code>/Animations.luau` : les variantes et les choix (`choix = { … }`).

## Contenu

| Chemin | Rôle |
|---|---|
| `commun/Moteur.luau` | Place à chaque image l'arme, les gants, les avant-bras et les pièces mobiles. Recul à ressort. |
| `commun/Gants.luau` | Les gants du jeu, refaits phalange par phalange. |
| `commun/Banc.luau` | Montre une arme figée à un instant, en mode Edit, pour régler. |
| `commun/ArmesSpeciales.client.luau` | Le script du joueur : touches, tirs, effets. Même fichier que `../integration/scripts/ArmesSpeciales.client.luau`. |
| `<code>/Animations.luau` | Les gestes d'une arme. Dans Studio, c'est le module `ReplicatedStorage.AnimationsSpeciales.<code>`. |
| `<code>/SUIVI.md` | Journal de l'arme : variantes, choix, ce qui reste à vérifier. |
| `<code>/planches/` | Les planches montrées à l'auteur (`.png`), leurs captures (`.jpg`) et leur plan (`.json`). |
| `pousser.ps1` | Envoie un module du disque vers Studio (en local). |
| `banc2.ps1`, `tour.ps1` | Banc dans une deuxième fenêtre Studio ; file d'attente quand plusieurs agents partagent Studio. |
| `bande.ps1`, `planche.ps1` | Assemblent une planche à partir d'un plan. |

Codes : `52A-patin`, `52C-catenaire`, `54B-croc`, `54C-azote`, `55C-bonbonne`, `58A-gyroscope`. Le Gyroscope a une version améliorée, réglée dans la table `amelioree` du même module.

## Ce qu'il faut autour

Ces scripts ne marchent pas seuls. Ils attendent, dans la place :

- les 7 modèles d'armes dans `ReplicatedStorage.ArmesSpeciales` (fabrication : `../roblox/`) ;
- leurs effets dans `ReplicatedStorage.Effets` (`../roblox/effets/`) ;
- le module serveur `Survie.Speciales` (`../integration/scripts/`) ;
- les mains du jeu LAST STAND (`ReplicatedStorage.FPS`), qui viennent du jeu lui-même.

La marche pour tout assembler est dans `../integration/README.md`.

## Refaire une planche

```
powershell -NoProfile -ExecutionPolicy Bypass -File planche.ps1 -Plan 54B-croc/planches/tir/plan.json
```

Les chemins d'un plan sont relatifs au dossier du plan. `planche.ps1` les complète puis appelle `bande.ps1`. Les planches de ce dossier ont été refaites ainsi (Windows PowerShell 5.1).

## Changé pour le dépôt

- Le nom du compte Roblox de l'auteur est couvert par un rectangle sombre, en bas à gauche des captures en jeu. Les planches ont été refaites à partir de ces captures.
- Dans les plans, les chemins du PC sont devenus relatifs. Les captures qui étaient rangées ailleurs sont dans `planches/captures-citees/`.
- Les identifiants des fenêtres Studio sont remplacés par `<studio_id>` : prends les tiens avec `list_roblox_studios`.
- `planche.ps1` est ajouté. Le reste est copié tel quel.

## Pas dans le dépôt

- Les vidéos des gestes (`video-*.mp4` citées dans les `SUIVI.md`) : le nom du compte y est visible et elles pèsent 40 Mo chacune.
- La file d'attente de Studio (`TOUR.md`, `tour/`, `tour2/`) et les modèles de plan.
- La place d'essai (`.rbxl`). Les `CONSIGNES.md` parlent de `laststand-copie/…` : c'est le dossier de travail de l'auteur, dont ce dossier est la partie `animations/`.

## À savoir

- Les modules sont ceux du disque. Un module peut être en avance sur ce qui est sauvé dans la place d'essai.
- Rien n'a été relancé dans Studio depuis ce dépôt.
- Le Chalumeau (57B) a été abandonné par l'auteur le 29/12/2026 : son module, son journal et ses planches sont retirés. `CONSIGNES.md` le cite encore, et `commun/ArmesSpeciales.client.luau` a perdu ses deux noms d'affichage, retirés à la main.
- Durées, recul, instant « prêt à tirer » : des propositions, pas des décisions.
- `ESSAIS = true` en tête de `ArmesSpeciales.client.luau` (touches 0, 7, 8, titre vert) : à mettre à `false` avant une version jouable.
