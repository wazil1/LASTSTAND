# Les mots du projet

## Le jeu et les armes

| Mot | Sens |
|---|---|
| LS 01 à LS 50 | les 50 armes déjà dans le jeu, numérotées |
| LS 51 à LS 58 | les armes spéciales. Trois propositions (A, B, C) ont été dessinées par numéro, soit 24 ; l'auteur en a retenu 7 |
| `52A`, `54B`... | le code d'une arme spéciale : son numéro LS et la lettre de la proposition retenue |
| aspect de base, aspect amélioré | deux habillages de la même arme (Chalumeau, Gyroscope). Comment le joueur passe de l'un à l'autre n'est pas décidé |
| « camo » | camouflage : habillage spécial d'une arme, à la façon de Call of Duty |
| « 115 » | marquage tiré de Call of Duty Zombies, refusé par l'auteur et remplacé par « 750 V » |
| pistolet laser de Black Ops 2 | l'arme de poing de Call of Duty qui a servi de référence pour la tenue à une main du Gyroscope |
| Survie 90, Clics, IA, bilan de mission | noms de parties du jeu et de leurs versions, dans le `README.md` de la racine |

## Les trois « fiches »

| Nom | Fichier | Contenu |
|---|---|---|
| fiche de l'arme | `armes/<code>/FINI.md` | le dessin validé : choix, images, pièces mobiles, idées de tir |
| fiche du modèle | `roblox/import/<code>/manifeste.json` (et `.luau`) | le modèle Roblox : pièces, tailles, pivots, images |
| fiche de contrôle | `roblox/studio/rendus/<code>/fiche.md` | ce qui a été vu dans Roblox Studio |

## Blender

| Mot | Sens |
|---|---|
| `hero` | la vue principale d'une arme, de trois quarts |
| `d1`, `d2`... | gros plans |
| `gauche`, `joueur` | côté gauche, et vue du joueur en jeu. Rendues en miroir : ne rien en tirer |
| `oA`, `qB`, `pE`, `pF` | versions du Chalumeau : `oA` base, `qB` améliorée, `pE` et `pF` en train de tirer. Le chiffre qui suit est l'angle de vue (2 trois quarts avant, 3 trois quarts arrière, 4 côté gauche, 5 côté droit) |
| `p52A()`, `p54B()`, `p55S()`, `harpon()`, `arme()` | la fonction qui construit l'arme, dans son `arme.py`. Les noms viennent de l'histoire de chaque arme |
| `Ech` | nombre d'échantillons du rendu : plus il est grand, plus l'image est propre et lente |
| planche | une image qui en colle plusieurs, pour comparer |
| verrou `laststand-rendu` | un seul Blender lourd à la fois sur la carte graphique |
| OptiX, CUDA | deux façons de calculer sur une carte NVIDIA |
| plugin | extension de Blender, du catalogue officiel |

## Conversion vers Roblox

| Mot | Sens |
|---|---|
| morceau | un objet créé par `arme.py`, repéré par son numéro de création |
| pièce | un ou plusieurs morceaux réunis sous un nom, pour Roblox |
| recette | `roblox/<code>/recette.py` : quels morceaux font quelle pièce, avec quels pivots |
| UV, déplier | mettre la surface d'une pièce à plat pour y poser une image |
| atlas | une image partagée par plusieurs pièces |
| cuisson | calculer les images (couleur, relief, rugosité, métal, lumière) de la version légère à partir de l'arme détaillée |
| empreinte | une somme de contrôle : celle des scripts d'une arme (`empreinte.txt`), ou celle des pixels d'une image (dans son nom) |
| faux moteur, faux Roblox | un petit programme qui imitait Roblox pour essayer les modules d'effets avant Studio. Il n'est pas dans ce dépôt |

## Roblox

| Mot | Sens |
|---|---|
| stud | l'unité de longueur de Roblox |
| place | un fichier de niveau Roblox ; la place de test n'est pas le jeu |
| MeshPart | une pièce 3D |
| `Racine` | la pièce invisible au centre de l'arme, qui porte les points d'attache |
| point d'attache | un repère nommé (`Bouche`, `MainDroite`...), en Roblox un `Attachment` |
| Motor6D | une liaison qui fait tourner une pièce autour de son pivot |
| Open Cloud | l'interface de Roblox pour envoyer des fichiers par programme |
| « Restricted », « Open Use » | fichier privé, ou utilisable par tous (`roblox/ACCES-ROBLOX.md`) |
| « idées » | options d'un effet de tir, éteintes tant que l'auteur ne les a pas choisies |
| appel de dessin | une commande envoyée à la carte graphique ; moins il y en a, plus le jeu est fluide |
