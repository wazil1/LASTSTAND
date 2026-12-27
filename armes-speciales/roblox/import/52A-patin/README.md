# À mettre dans Roblox : 52A Patin

| Fichier | Rôle |
|---|---|
| `52A-patin.fbx` | le modèle léger, **sans images** : 57272 triangles, 17 pièces, 1,79 ; 2,84 ; 8,93 studs (largeur ; hauteur ; longueur) |
| `manifeste.json` | la fiche : pièces, tailles, pivots, points d'attache, et le nom des 41 images (30.5 Mo) rangées dans `../images/` |
| `manifeste.luau` | la même fiche, lisible par `../Montage.luau` dans Studio |

Ces fichiers sont écrits par `../manifeste.py` : ne pas les modifier à la main. Marche à suivre : `../README.md`.

Tableau des pièces et des points d'attache : `../../52A-patin/README.md`.

## Écarts connus avec les images validées

Relevés dans Blender avant le montage dans Studio.

- **À prendre :** `roblox/import/52A-patin/` (modèle, `manifeste.json`, `manifeste.luau`) et les images que la fiche nomme dans `roblox/import/images/`.
- **Vu par l'utilisateur :** les trois angles d'une version précédente. Puis la vue joueur de cette version.
- **Écarts connus :**
  - Plus lourde que les autres (57 000 triangles).
  - Verre de l'ampoule sans réfraction : courants intérieurs un peu moins visibles.
  - Les éclairs sont un effet à ajouter (`roblox/effets/52A-patin.luau`).
