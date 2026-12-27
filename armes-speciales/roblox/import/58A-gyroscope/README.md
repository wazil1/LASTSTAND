# À mettre dans Roblox : 58A Gyroscope

| Fichier | Rôle |
|---|---|
| `58A-gyroscope.fbx` | le modèle léger, **sans images** : 34904 triangles, 39 pièces, 1,72 ; 5,26 ; 6,62 studs (largeur ; hauteur ; longueur) |
| `manifeste.json` | la fiche : pièces, tailles, pivots, points d'attache, et le nom des 38 images (24.3 Mo) rangées dans `../images/` |
| `manifeste.luau` | la même fiche, lisible par `../Montage.luau` dans Studio |

Ces fichiers sont écrits par `../manifeste.py` : ne pas les modifier à la main. Marche à suivre : `../README.md`.

Tableau des pièces et des points d'attache : `../../58A-gyroscope/README.md`.

## Écarts connus avec les images validées

Relevés dans Blender avant le montage dans Studio.

- **À prendre :** `roblox/import/58A-gyroscope/` (modèle, `manifeste.json`, `manifeste.luau`) et les images que la fiche nomme dans `roblox/import/images/`.
- **Vu par l'utilisateur :** profil et vue joueur, juste avant la dernière retouche (plaque DANGER gauche).
- **Écarts connus :**
  - Filaments violets du tube un peu plus unis que l'original.
  - `Disque`, `Bouche_Disque`, `Courant_Entree` et `Courant_1` à `Courant_5` doivent être visibles des deux côtés : la fiche le demande déjà, le vérifier dans Studio.
  - Contours des bras légèrement anguleux de près.
