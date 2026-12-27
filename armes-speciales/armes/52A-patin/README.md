# 52A Patin (électricité)

Fusil électrique bâti sur un rail de métro volé. Un seul gros tir perçant à la fois.

**État :** dessin validé par l'auteur du projet le 26/12/2026. Modèle Roblox, montage et effets : voir `../../ETAT.md`.

## Ouvrir en premier

`FINI.md`. Tout ce qui est décidé pour cette arme y est écrit.

## Fichiers

| Fichier | Rôle |
|---|---|
| `FINI.md` | **la fiche de l'arme** : choix retenus, images validées, pièces mobiles avec leurs axes, verre et lumière, idées de tir, conseils de conversion |
| `arme.py` | le script de l'arme ; construction : `vide()` puis `p52A()` |
| `rendre.ps1` | lance Blender sur `arme.py` en prenant le verrou `laststand-rendu` |
| `commun/armes3d.py` | première version des armes ; quelques fonctions servent encore |
| `commun/atelier.py` | formes de base, matières usées, studio photo (décor, lampes, rendu) ; `vide()` remet la scène à zéro |
| `commun/croc_modele.py` | modèle de base du Croc (pour le 54B, c'est la base réelle de l'arme) ; d'autres armes en reprennent des fonctions |
| `commun/pieces.py` | pièces communes aux armes, au-dessus d'`atelier.py` |
| `commun/textures.py` | matières détaillées, calculées (aucune image) |
| `DIFFICULTES.md` | erreurs rencontrées sur cette arme et leurs solutions |

`FINI.md` et `DIFFICULTES.md` ont été écrits au moment où le dessin a été validé, avant le travail dans Roblox :

- pour l'état actuel (Roblox, effets choisis, mesures), `../../ETAT.md` fait foi ;
- « à lire sans modifier ce dossier » s'adressait aux autres équipes de l'époque, pas à qui reprend le travail ;
- ils citent parfois des fichiers qui ne sont pas dans ce dépôt : copies figées (`arme-v...py`), essais, variantes refusées, anciens dossiers de `rendus/`. Ils sont restés sur le PC de l'auteur et ne servent pas à reprendre le travail.

## Images validées et relevés (`rendus/`)

Leur sens est expliqué dans `FINI.md`.

- `rendus/v2-complete/d1.png`
- `rendus/v2-complete/d2.png`
- `rendus/v2-complete/d3.png`
- `rendus/v2-complete/d4.png`
- `rendus/v2-complete/d5.png`
- `rendus/v2-complete/d6.png`
- `rendus/v2-complete/hero.png`
- `rendus/v2-cote-gauche/gauche.png`
- `rendus/v2-cote-gauche/joueur.png`
- `rendus/v2-deux-cotes/hero.png`

## Rendre l'arme

Depuis le dossier `armes-speciales`, en petite qualité :

```powershell
powershell -ExecutionPolicy Bypass -File .\armes\52A-patin\rendre.ps1 -Sortie rendus\essai -Largeur 640 -Ech 8 -Vues hero
```

L'image arrive dans `rendus\essai\`. Vues : `hero` (côté droit), `d1` à `d6` (gros plans), `gauche` et `joueur` (scène en miroir, à lancer à part). Pour plusieurs vues à la fois, voir `../../DEMARRER.md`, partie 2.

Aucun plugin Blender nécessaire.

## À respecter

- Le rail reste en acier noirci, **sans aucun éclair dessus**.
- Les éclairs sont un effet : derrière les 3 hublots, aux balais, dans l'ampoule, à l'archet, à la couronne.
- Ne pas définir la variable `PATIN_ESSAI` : elle sert aux variantes.

Règles communes à toutes les armes : `../../REGLES.md`.

## Modifier

1. Changer `arme.py` ou un module, rendre en petit, regarder l'image.
2. Comparer aux images de `rendus/`, des deux côtés et en vue joueur.
3. Mettre `FINI.md` à jour.
4. Si la forme ou l'ordre des pièces a changé, la conversion Roblox est à refaire : `../../roblox/CONVERSION.md`.

## Côté Roblox

| Quoi | Où |
|---|---|
| Recette de conversion | `../../roblox/52A-patin/` |
| Modèle, fiche et images | `../../roblox/import/52A-patin/` |
| Effets de tir | `../../roblox/effets/52A-patin.luau` |
| Écarts connus avec les images validées | `../../roblox/ECARTS-CONNUS.md` |
