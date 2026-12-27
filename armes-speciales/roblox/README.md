# Côté Roblox

Tout ce qui sert à faire passer les armes de Blender à Roblox, puis à les monter et les animer dans Studio. État : `../ETAT.md`.

## Dossiers

| Dossier | Contenu |
|---|---|
| `<code>/` (9 dossiers) | la recette de conversion de chaque modèle |
| `outils/` | la chaîne de conversion : alléger, déplier, cuire les images, assembler, comparer |
| `import/` | ce qu'on met dans Roblox : modèles `.fbx`, fiches, images, `Montage.luau` |
| `effets/` | effets de tir et lueurs, un module Luau par arme |
| `studio/` | montage des neuf modèles dans Roblox Studio, notes brutes : une fiche par arme, captures, réglages de lumière, rapport de contrôle |

## Les neuf modèles

Ces chiffres sont lus dans les fiches `import/<code>/manifeste.json` du dépôt : ils font foi. Des notes plus anciennes citent d'autres nombres de triangles ou d'images, parce que des modèles ont été refaits depuis.

| Modèle | Triangles | Pièces | Mobiles | Images | Poids des images |
|---|---|---|---|---|---|
| [`52A-patin/`](52A-patin/) | 57272 | 17 | 5 | 41 | 30.5 Mo |
| [`52C-catenaire/`](52C-catenaire/) | 40622 | 36 | 21 | 32 | 29.2 Mo |
| [`54B-croc/`](54B-croc/) | 42432 | 26 | 15 | 52 | 28.1 Mo |
| [`54C-azote/`](54C-azote/) | 35102 | 17 | 6 | 39 | 26.8 Mo |
| [`55C-bonbonne/`](55C-bonbonne/) | 44266 | 28 | 18 | 44 | 22.9 Mo |
| [`57B-chalumeau/`](57B-chalumeau/) | 23544 | 22 | 18 | 18 | 4.8 Mo |
| [`58A-gyroscope/`](58A-gyroscope/) | 34904 | 39 | 25 | 38 | 24.3 Mo |
| [`57B-chalumeau-amelioree/`](57B-chalumeau-amelioree/) | 23544 | 22 | 18 | 18 | 5.1 Mo |
| [`58A-gyroscope-amelioree/`](58A-gyroscope-amelioree/) | 34904 | 39 | 25 | 43 | 24.3 Mo |

Une image partagée par deux modèles est comptée dans chacun. En tout : 299 images.

## Documents

| Fichier | Contenu |
|---|---|
| `CONVERSION.md` | la méthode de conversion, étape par étape, et les options d'une recette |
| `ECARTS-CONNUS.md` | ce qui diffère des images validées, modèle par modèle |
| `PIEGES-CONNUS.md` | **à lire avant de modifier quoi que ce soit** : problèmes rencontrés, causes, solutions |
| `DIFFICULTES-CONVERSION.md` | histoire de la conversion : ce qui a raté et pourquoi |
| `ACCES-ROBLOX.md` | les fichiers déjà envoyés sont privés : comment y accéder ou les renvoyer |
| `REMPLACEMENTS.md` | images recuites le 27/12/2026 pour corriger les aiguilles peintes sur les cadrans (présent si la correction a eu lieu) |

## L'essentiel

- Roblox n'a pas de réfraction : verre, glace et liquide sont une couleur et une transparence peintes.
- Les arcs électriques, la flamme, la vapeur et les lampes ne sont pas dans les modèles : ce sont des effets (`effets/`).
- Les armes dépassent presque toutes les 30 000 triangles visés, sans dépasser 20 000 par pièce.
- Repère Roblox : X droite, Y haut, bouche vers -Z ; 1 unité Blender = 1 stud.
