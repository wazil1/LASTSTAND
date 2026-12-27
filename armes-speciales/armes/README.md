# Les dessins des armes (Blender)

Un dossier par arme. Chaque arme est construite entièrement par un script Python lancé dans Blender : il n'y a aucun fichier `.blend` à ouvrir.

| Dossier | Arme | Élément |
|---|---|---|
| [`52A-patin/`](52A-patin/) | Patin | électricité |
| [`52C-catenaire/`](52C-catenaire/) | Caténaire | électricité |
| [`54B-croc/`](54B-croc/) | Croc | gel |
| [`54C-azote/`](54C-azote/) | Azote | givre |
| [`55C-bonbonne/`](55C-bonbonne/) | Bonbonne | acide |
| [`57B-chalumeau/`](57B-chalumeau/) | Chalumeau | feu |
| [`58A-gyroscope/`](58A-gyroscope/) | Gyroscope | gravité |

Dans chaque dossier :

- `README.md` : l'entrée, à lire en premier ;
- `FINI.md` : la fiche de l'arme validée (script, images, pièces mobiles, lumière, idées de tir) ;
- `arme.py` : le script à lancer, par `rendre.ps1` ;
- `commun/` : la bibliothèque de formes et de matières, **propre à chaque arme** ;
- `rendus/` : les images validées par l'auteur ;
- `DIFFICULTES.md` : erreurs rencontrées sur cette arme, et leurs solutions.

Les sept dossiers `commun/` se ressemblent mais ne sont pas identiques (3 versions d'`atelier.py`, 5 de `textures.py`, 2 de `croc_modele.py`). Ne pas les fusionner et n'en retirer aucun fichier : les modules s'importent entre eux, et la conversion Roblox garde une empreinte de ces fichiers (une somme de contrôle) pour refuser de mélanger deux versions.

Le code d'une arme, par exemple `52A` : le nombre est son numéro dans la série LS (les armes du jeu vont de LS 01 à LS 50, les armes spéciales de 51 à 58), la lettre est la proposition retenue par l'auteur parmi les trois dessinées pour ce numéro. Les mots du projet sont expliqués dans `../GLOSSAIRE.md`.

Repère commun : bouche vers +X, haut vers +Z, côté droit vers -Y. Voir `../REGLES.md`.
