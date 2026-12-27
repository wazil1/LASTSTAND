# À mettre dans Roblox : 54B Croc

| Fichier | Rôle |
|---|---|
| `54B-croc.fbx` | le modèle léger, **sans images** : 42432 triangles, 26 pièces, 1,56 ; 2,81 ; 7,72 studs (largeur ; hauteur ; longueur) |
| `manifeste.json` | la fiche : pièces, tailles, pivots, points d'attache, et le nom des 52 images (28.1 Mo) rangées dans `../images/` |
| `manifeste.luau` | la même fiche, lisible par `../Montage.luau` dans Studio |

Ces fichiers sont écrits par `../manifeste.py` : ne pas les modifier à la main. Marche à suivre : `../README.md`.

Tableau des pièces et des points d'attache : `../../54B-croc/README.md`.

## Écarts connus avec les images validées

Relevés dans Blender avant le montage dans Studio.

- **À prendre :** `roblox/import/54B-croc/` (modèle, `manifeste.json`, `manifeste.luau`) et les images que la fiche nomme dans `roblox/import/images/`.
- **Vu par l'utilisateur :** les trois angles d'une version précédente. Puis la vue joueur de cette version, tambour rempli de bleu.
- **Écarts connus :**
  - Tambour : sans réfraction, une paroi bleue translucide (`Lueur_Tambour`) et un nuage agrandi remplacent le verre. À regarder en premier dans Studio.
  - Ordre d'affichage des couches transparentes du tambour à vérifier.
  - `Lueur_Tambour` doit être visible des deux côtés : la fiche le demande déjà, le vérifier dans Studio.
