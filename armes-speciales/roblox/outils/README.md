# La chaîne de conversion Blender vers Roblox

Tous les scripts se lancent depuis le dossier `armes-speciales`. La méthode complète est dans `../CONVERSION.md`, les commandes dans `../../DEMARRER.md`, partie 5.

## Dans l'ordre

`../CONVERSION.md` numérote ces étapes autrement (8 étapes, avec la préparation) : se fier au nom des scripts, pas aux numéros.

| Fichier | Rôle | Carte graphique |
|---|---|---|
| `mesurer.py` | liste numérotée des morceaux d'une arme (`morceaux.txt`) | non |
| `alleger.py` | relance `arme.py` avec des formes plus simples : `leger.blend` | non |
| `deplier.ps1`, `deplier.py` | déplie les UV, un atlas par processus : `uv/<atlas>.blend` | non |
| `texturer.py`, `cuisson.py` | cuit les images de l'arme détaillée vers la légère : `textures/` | oui |
| `assembler.py`, `retouches.py` | découpe en pièces nommées, pivots, points d'attache : `roblox.blend`, `.glb`, `.fbx` | non |
| `comparer.py` | rend la version légère avec la caméra de l'image validée et colle les deux images | oui |
| `../import/manifeste.py` | écrit le `.fbx` sans images, la fiche et les images nommées dans `../import/` | non |

## Les autres

| Fichier | Rôle |
|---|---|
| `lancer.ps1` | lance un script Blender en prenant le verrou `laststand-rendu` (un seul Blender lourd à la fois) |
| `finir.ps1` | enchaîne `texturer.py`, `assembler.py` et `comparer.py` pour une arme |
| `controle.py` | contrôle un `.glb` ou `.fbx` : triangles, trous, matières, UV, noms. Ne modifie rien |
| `symetrie.py` | fait porter aux deux côtés le motif du côté droit, pour coller aux images validées rendues en miroir |
| `recolte.ps1` | liste les armes finies (celles qui ont un `FINI.md`). Sur une copie fraîche du dépôt, les dates sont celles de la copie et `VersionLegere` vaut `False` partout : les fichiers de travail ne sont pas dans le dépôt |
| `essai.py` | essaie ces outils sur un cube, jamais sur une arme |

## À savoir

- `alleger.py` écrit une empreinte des scripts de l'arme (`empreinte.txt`). Les étapes suivantes refusent de continuer si `arme.py` ou `commun/` a changé : il faut alors reprendre depuis `mesurer.py` et `alleger.py`.
- **Listes `a,b,c`** : avec `powershell -File`, elles arrivent collées en un seul mot. Appeler les scripts avec `&`, dans une fenêtre PowerShell où l'on a d'abord tapé `Set-ExecutionPolicy -Scope Process Bypass` : `& .\roblox\outils\lancer.ps1 -Script roblox\outils\texturer.py -Arguments roblox\54C-azote,carter`.
- Les scripts prennent le premier `blender.exe` trouvé sous `C:\Program Files\Blender Foundation` : n'y laisser qu'une version.
- Essayer d'abord en petit et sans carte graphique : `...,128,cpu`.
- Ces outils n'ont pas été relancés en entier depuis une copie de ce dépôt : les fichiers de travail d'origine n'y sont pas.
