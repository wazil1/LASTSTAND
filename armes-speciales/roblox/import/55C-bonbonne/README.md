# À mettre dans Roblox : 55C Bonbonne

| Fichier | Rôle |
|---|---|
| `55C-bonbonne.fbx` | le modèle léger, **sans images** : 44266 triangles, 28 pièces, 1,42 ; 1,47 ; 6,46 studs (largeur ; hauteur ; longueur) |
| `manifeste.json` | la fiche : pièces, tailles, pivots, points d'attache, et le nom des 44 images (22.9 Mo) rangées dans `../images/` |
| `manifeste.luau` | la même fiche, lisible par `../Montage.luau` dans Studio |

Ces fichiers sont écrits par `../manifeste.py` : ne pas les modifier à la main. Marche à suivre : `../README.md`.

Tableau des pièces et des points d'attache : `../../55C-bonbonne/README.md`.

## Écarts connus avec les images validées

Relevés dans Blender avant le montage dans Studio.

- **À prendre :** `roblox/import/55C-bonbonne/` (modèle, `manifeste.json`, `manifeste.luau`) et les images que la fiche nomme dans `roblox/import/images/`.
- **Vu par l'utilisateur :** profil, vue joueur et gros plan de la bouteille de cette version.
- **Écarts connus :**
  - Sarbacane sans poignée, détente ni crosse : c'est voulu, ne rien ajouter.
  - La vipère de la bouteille doit rester lisible en vue joueur (demande de l'utilisateur). La pièce `Fond` doit garder `DoubleSided` désactivé, sinon le liquide cache la vipère.
  - Verre sans réfraction : la vipère paraît un peu plus petite et la bouteille a moins de reflets.
  - Bulles et petites racines enlevées, liquide fixe.
  - Pompons rouges sans poils fins ; le verre des fléchettes est remplacé par le liquide.
  - Traits verts du tube légèrement plus clairs que l'original.
  - Effets : `roblox/effets/55C-bonbonne.luau`, à valider, essayés seulement hors de Studio.
