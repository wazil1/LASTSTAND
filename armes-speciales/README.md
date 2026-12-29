# LAST STAND · Armes spéciales

Six armes spéciales pour **LAST STAND**, un jeu de tir de survie par vagues sur Roblox. Chaque arme est dessinée dans Blender par un script Python, puis convertie en modèle léger pour Roblox, avec ses effets de tir.

**Les armes sont à l'essai dans une copie du jeu, pas dans le jeu publié.** On peut les sortir, tirer et tuer des ennemis en mission ; elles ne sont pas encore dans le menu Équipement (dossier [integration/](integration/)). Le jeu lui-même est dans les [versions publiées](https://github.com/wazil1/LASTSTAND/releases) du dépôt.

Ce dossier est fait pour être repris par quelqu'un qui n'a pas suivi le travail, avec ou sans IA. Tout ce qu'il faut savoir est écrit ici, en français.

## Lire dans cet ordre

1. Cette page : la carte.
2. [ETAT.md](ETAT.md) : ce qui est validé, vérifié, vu dans Studio ou seulement proposé, et ce qui reste à faire.
3. [REGLES.md](REGLES.md) : direction artistique, décisions de l'auteur, axes, échelle, limites de Roblox.
4. [DEMARRER.md](DEMARRER.md) : installer et lancer sur un PC vierge.
5. [DANS-LE-JEU.md](DANS-LE-JEU.md) : ce qui est prêt et ce qu'il faut construire pour que les armes soient jouables dans le jeu, puis [integration/README.md](integration/README.md) : l'essai déjà fait dans une copie du jeu, et [animations/README.md](animations/README.md) : les mains et les gestes, en cours.
6. Le `README.md` puis le `FINI.md` de l'arme qui t'intéresse, dans `armes/`.
7. [roblox/PIEGES-CONNUS.md](roblox/PIEGES-CONNUS.md) avant de toucher à la conversion ou à Roblox Studio.

Un mot inconnu (`hero`, atlas, cuisson, recette, « idées », LS 52A...) : [GLOSSAIRE.md](GLOSSAIRE.md).

## Les six armes

| Code | Arme | Élément | En une phrase | Triangles (Roblox) | Pièces |
|---|---|---|---|---|---|
| 52A | [Patin](armes/52A-patin/) | électricité | fusil bâti sur un rail de métro volé | 57 272 | 17 |
| 52C | [Caténaire](armes/52C-catenaire/) | électricité | fusil à dynamos, fusibles et pantographe | 40 622 | 36 |
| 54B | [Croc](armes/54B-croc/) | gel | deux canons, un croc de boucher, une main gelée dans un tambour de glace | 42 432 | 26 |
| 54C | [Azote](armes/54C-azote/) | givre | lance à azote liquide, pointe de glace | 35 102 | 17 |
| 55C | [Bonbonne](armes/55C-bonbonne/) | acide | sarbacane de bronze à tête de vipère | 44 266 | 28 |
| 58A | [Gyroscope](armes/58A-gyroscope/) | gravité | arme de poing à trou noir ; deux aspects | 34 904 | 39 |

Les six dessins sont validés par l'auteur. Le Gyroscope a un aspect de base et un aspect amélioré, soit **sept modèles Roblox**.

Une septième arme, le Chalumeau (57B, feu), a été abandonnée par l'auteur le 29/12/2026 et retirée du dépôt. Les journaux des séances passées (`integration/ETAT.md`, `integration/retours-joueur/`, `animations/CONSIGNES.md`, `roblox/studio/`) la citent encore, avec des fichiers `57B-…` qui n'existent plus ici.

## Carte des dossiers

| Dossier | Contenu | Commencer par |
|---|---|---|
| `armes/<code>/` | le dessin d'une arme : script Blender, fiche, images validées | `README.md`, puis `FINI.md` |
| `outils/` | appels aux plugins Blender, utilisés par l'Azote et le Gyroscope | `README.md` |
| `roblox/` | tout ce qui concerne Roblox | `README.md` |
| `roblox/<code>/` | la recette de conversion d'un modèle : pièces, pivots, points d'attache | `README.md`, puis `recette.py` |
| `roblox/outils/` | la chaîne de conversion Blender vers Roblox | `README.md` |
| `roblox/import/` | ce qu'on met dans Roblox : modèles `.fbx`, fiches, images, script de montage | `README.md` |
| `roblox/effets/` | effets de tir et lueurs, un module Luau par arme | `README.md` |
| `roblox/studio/` | montage des modèles dans Roblox Studio, notes brutes : fiches par arme, captures, réglages de lumière, rapport de contrôle | `README.md` |
| `integration/` | les armes à l'essai dans une copie du jeu : journal, scripts ajoutés au jeu, retours d'un testeur, captures | `README.md` |
| `animations/` | mains et gestes à la première personne : moteur commun, un module par arme, journal des choix, planches | `README.md` |

## Si tu es une IA

- **« l'utilisateur »** dans les fiches désigne l'auteur du projet, celui qui a validé les armes.
- **« validé »** : il a vu l'image et a dit oui. **« vu »** : image montrée, sans réponse claire. **« proposé », « à valider »** : idée jamais acceptée, à ne pas traiter comme une décision.
- **« vérifié »** est toujours suivi du lieu : dans Blender, dans Studio, dans un faux moteur. Un contrôle fait dans Blender ne dit rien de Roblox.
- Ne change pas la forme d'une arme validée sans demande claire, et ne modifie pas `arme.py` à la légère : la conversion repère les pièces par leur numéro de création.
- Les vues `gauche` et `joueur` sont rendues en miroir : n'en tire jamais de positions.
- Un seul Blender lourd à la fois : passe par `rendre.ps1` ou `roblox/outils/lancer.ps1`.
- N'envoie rien sur Roblox sans l'accord du propriétaire du compte ([roblox/ACCES-ROBLOX.md](roblox/ACCES-ROBLOX.md)).
- Regarde chaque image que tu produis, dis ce qui est vérifié et ce qui ne l'est pas, et tiens [ETAT.md](ETAT.md) à jour.

## Ce qui n'est pas dans ce dépôt

- Les essais, variantes refusées et anciennes versions de chaque arme.
- Les fichiers de travail de la conversion (`.blend`, images intermédiaires) : `roblox/outils/` les refabrique.
- Les numéros Roblox des images et des modèles déjà envoyés : ils appartiennent au compte de l'auteur ([roblox/ACCES-ROBLOX.md](roblox/ACCES-ROBLOX.md)).
- La place Roblox de test, où les armes sont montées, et la copie du jeu où elles sont à l'essai.

Tout ce qui est ici a été fabriqué pour le projet : aucune image ni aucun modèle ne vient d'ailleurs. Les plugins Blender (licence GPL) sont seulement appelés, pas copiés.
