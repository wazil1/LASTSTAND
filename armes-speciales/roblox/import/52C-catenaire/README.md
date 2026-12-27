# À mettre dans Roblox : 52C Caténaire

| Fichier | Rôle |
|---|---|
| `52C-catenaire.fbx` | le modèle léger, **sans images** : 40622 triangles, 36 pièces, 1,00 ; 2,54 ; 6,45 studs (largeur ; hauteur ; longueur) |
| `manifeste.json` | la fiche : pièces, tailles, pivots, points d'attache, et le nom des 32 images (29.2 Mo) rangées dans `../images/` |
| `manifeste.luau` | la même fiche, lisible par `../Montage.luau` dans Studio |

Ces fichiers sont écrits par `../manifeste.py` : ne pas les modifier à la main. Marche à suivre : `../README.md`.

Tableau des pièces et des points d'attache : `../../52C-catenaire/README.md`.

## Écarts connus avec les images validées

Relevés dans Blender avant le montage dans Studio.

- **À prendre :** `roblox/import/52C-catenaire/` (modèle, `manifeste.json`, `manifeste.luau`) et les images que la fiche nomme dans `roblox/import/images/`.
- **Vu par l'utilisateur :** profil et vue joueur, juste avant la dernière retouche (« 750 V » du médaillon gauche).
- **Écarts connus :**
  - Fil du bois de la crosse plus discret que l'original.
  - « 750 V » du médaillon gauche remis à l'endroit ; gravure plus pâle que l'original.
  - Tube éteint noir uni au lieu de brun fumé, vitre de culasse un peu plus grise.
  - Contours de la crosse et du médaillon légèrement anguleux de près.
  - Les éclairs sont un effet à ajouter (`roblox/effets/52C-catenaire.luau`).
