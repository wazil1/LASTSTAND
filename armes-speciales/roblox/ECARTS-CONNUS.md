> Écrit avant le montage dans Studio. L'état actuel est dans `ETAT.md`, à la racine de `armes-speciales`.

# Écarts connus des modèles Roblox

Écrite le 27/12/2026 à 01:49. À cette date, rien n'était encore envoyé sur Roblox ni ouvert dans Studio.

**Lumière : c'est la correction dans `manifeste.py` qui est en place.** `retouches.py` a déjà ajusté force et teinte à la façon de Roblox ; la fiche les transmet telles quelles. Garder les options par défaut de `Montage.luau` : ne pas passer `emission = 'brute'`, et ne rien corriger une deuxième fois.

Toutes les comparaisons ont été faites dans Blender. Rien n'a encore été vu dans Roblox. « Vu » veut dire que l'image lui a été montrée, pas qu'il l'a validée. Tout envoi demande l'accord de l'utilisateur.

| Arme | Triangles | Pièces | Modèle | Images | Fiche |
|---|---|---|---|---|---|
| 52A Patin | 57 272 | 17 | `52A-patin.fbx`, 3,4 Mo, 23:56 | 41, 29,1 Mo | 23:56 |
| 52C Caténaire | 40 622 | 36 | `52C-catenaire.fbx`, 2,6 Mo, 00:17 | 32, 27,8 Mo | 00:17 |
| 54B Croc | 42 432 | 26 | `54B-croc.fbx`, 2,6 Mo, 01:45 | 54, 26,8 Mo | 01:45 |
| 54C Azote | 35 102 | 17 | `54C-azote.fbx`, 2,4 Mo, 23:58 | 39, 25,5 Mo | 23:58 |
| 57B Chalumeau | 23 544 | 22 | `57B-chalumeau.fbx`, 1,8 Mo, 01:48 | 18, 4,6 Mo | 01:48 |
| 57B Chalumeau amélioré | 23 544 | 22 | `57B-chalumeau-amelioree.fbx`, 1,8 Mo, 01:48 | 18, 4,8 Mo | 01:48 |
| 58A Gyroscope | 34 904 | 39 | `58A-gyroscope.fbx`, 2,4 Mo, 01:49 | 38, 23,2 Mo | 01:49 |
| 58A Gyroscope amélioré | 34 904 | 39 | `58A-gyroscope-amelioree.fbx`, 2,4 Mo, 01:49 | 43, 23,2 Mo | 01:49 |
| 55C Bonbonne | 44 266 | 28 | `55C-bonbonne.fbx`, 3,0 Mo, 00:36 | 46, 21,8 Mo | 00:36 |

## 52A Patin

- **À prendre :** `roblox/import/52A-patin/` (modèle, `manifeste.json`, `manifeste.luau`) et les images que la fiche nomme dans `roblox/import/images/`.
- **Vu par l'utilisateur :** les trois angles d'une version précédente. Puis la vue joueur de cette version.
- **Écarts connus :**
  - Plus lourde que les autres (57 000 triangles).
  - Verre de l'ampoule sans réfraction : courants intérieurs un peu moins visibles.
  - Les éclairs sont un effet à ajouter (`roblox/effets/52A-patin.luau`).

## 52C Caténaire

- **À prendre :** `roblox/import/52C-catenaire/` (modèle, `manifeste.json`, `manifeste.luau`) et les images que la fiche nomme dans `roblox/import/images/`.
- **Vu par l'utilisateur :** profil et vue joueur, juste avant la dernière retouche (« 750 V » du médaillon gauche).
- **Écarts connus :**
  - Fil du bois de la crosse plus discret que l'original.
  - « 750 V » du médaillon gauche remis à l'endroit ; gravure plus pâle que l'original.
  - Tube éteint noir uni au lieu de brun fumé, vitre de culasse un peu plus grise.
  - Contours de la crosse et du médaillon légèrement anguleux de près.
  - Les éclairs sont un effet à ajouter (`roblox/effets/52C-catenaire.luau`).

## 54B Croc

- **À prendre :** `roblox/import/54B-croc/` (modèle, `manifeste.json`, `manifeste.luau`) et les images que la fiche nomme dans `roblox/import/images/`.
- **Vu par l'utilisateur :** les trois angles d'une version précédente. Puis la vue joueur de cette version, tambour rempli de bleu.
- **Écarts connus :**
  - Tambour : sans réfraction, une paroi bleue translucide (`Lueur_Tambour`) et un nuage agrandi remplacent le verre. À regarder en premier dans Studio.
  - Ordre d'affichage des couches transparentes du tambour à vérifier.
  - `Lueur_Tambour` doit être visible des deux côtés : la fiche le demande déjà, le vérifier dans Studio.

## 54C Azote

- **À prendre :** `roblox/import/54C-azote/` (modèle, `manifeste.json`, `manifeste.luau`) et les images que la fiche nomme dans `roblox/import/images/`.
- **Vu par l'utilisateur :** les trois angles d'une version précédente. Puis côté gauche et vue joueur de cette version, bouteille gauche corrigée.
- **Écarts connus :**
  - Pointes de la bouche : gravure moins marquée à gauche que sur l'image validée.
  - Numéro « 54 » de la crosse en partie caché et moins net.
  - Glace sans réfraction : couleur et transparence peintes.

## 57B Chalumeau

- **À prendre :** `roblox/import/57B-chalumeau/` (modèle, `manifeste.json`, `manifeste.luau`) et les images que la fiche nomme dans `roblox/import/images/`.
- **Vu par l'utilisateur :** profil et côté gauche, juste avant la dernière retouche (« 57 » des bouteilles).
- **Écarts connus :**
  - Feu un peu plus lisse que l'original.
  - Aucune image validée du côté gauche pour cette version : comparée au rendu de l'original.
  - Vue joueur jamais comparée.

## 57B Chalumeau amélioré

- **À prendre :** `roblox/import/57B-chalumeau-amelioree/` (modèle, `manifeste.json`, `manifeste.luau`) et les images que la fiche nomme dans `roblox/import/images/`.
- **Vu par l'utilisateur :** profil et côté gauche de cette version.
- **Écarts connus :**
  - Mêmes remarques que la version de base.
  - Mêmes formes que la version de base, mais son propre modèle : les volets ont un dépliage différent. Ne pas réutiliser le modèle de base.

## 58A Gyroscope

- **À prendre :** `roblox/import/58A-gyroscope/` (modèle, `manifeste.json`, `manifeste.luau`) et les images que la fiche nomme dans `roblox/import/images/`.
- **Vu par l'utilisateur :** profil et vue joueur, juste avant la dernière retouche (plaque DANGER gauche).
- **Écarts connus :**
  - Filaments violets du tube un peu plus unis que l'original.
  - `Disque`, `Bouche_Disque`, `Courant_Entree` et `Courant_1` à `Courant_5` doivent être visibles des deux côtés : la fiche le demande déjà, le vérifier dans Studio.
  - Contours des bras légèrement anguleux de près.

## 58A Gyroscope amélioré

- **À prendre :** `roblox/import/58A-gyroscope-amelioree/` (modèle, `manifeste.json`, `manifeste.luau`) et les images que la fiche nomme dans `roblox/import/images/`.
- **Vu par l'utilisateur :** profil et vue joueur de cette version.
- **Écarts connus :**
  - Mêmes remarques que la version de base.
  - Fissures lumineuses : le motif de droite est repris à gauche, comme sur l'image validée.

## 55C Bonbonne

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

## Communs à toutes

- Verre et liquide sans réfraction.
- Filets de vis simplifiés.
- Les armes dépassent presque toutes les 30 000 triangles visés, sans dépasser 20 000 par pièce.
