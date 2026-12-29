> Écrit avant le montage dans Studio. L'état actuel est dans `ETAT.md`, à la racine de `armes-speciales`.

# Armes de LASTSTAND vers Roblox

> **Note du 29/12/2026.** Le Chalumeau (57B, base et amélioré) a été abandonné par l'auteur et retiré du dépôt. Ce texte le cite encore, tel qu'il a été écrit : les fichiers `57B-…` dont il parle n'existent plus ici. Il reste six armes et sept modèles.

**État (2026-12-26) : conversion locale en cours, avec l'accord de l'utilisateur. Ordre : Croc, Gyroscope (2 versions), Caténaire, Patin, Azote (corps F), Chalumeau (2 aspects). La Bonbonne, finie à 23 h 30, passe après les six autres. Rien n'a été envoyé sur Roblox : chaque envoi demande un nouvel accord.**

## Démarrer une arme
Il faut les deux : le fichier `armes/<code>-<nom>/FINI.md` et le feu vert de l'utilisateur. Liste des armes finies : `roblox/outils/recolte.ps1`.

`FINI.md` doit donner : script et vue, images validées, pièces mobiles (axe et course), matières spéciales (verre, liquide, lumière), effets.

## Règles Roblox (doc officielle lue le 2026-12-26)
| Sujet | Règle |
|---|---|
| Triangles | 20 000 maximum par maillage |
| Géométrie | fermée, sans épaisseur nulle |
| Matière | une seule par maillage |
| UV | un seul jeu, entre 0 et 1 ; superpositions permises |
| Normale | OpenGL, espace tangent ; exporter les tangentes |
| Rugosité, métal, masque lumineux | gris 8 bits, même taille que la couleur |
| Lumière | masque + `EmissiveStrength` + `EmissiveTint` |
| Transparence | `AlphaMode` = Transparency ; dégradé doux si `MeshPart.Transparency` est à 0,02 ou plus |
| Formats | .fbx, .obj, .gltf |
| Importeur | « Upload to Roblox » ACTIF par défaut ; « Set Pivot to Scene Origin » actif ; double face désactivée |

Pas tranché par la doc, à mesurer dans Studio :
- taille des textures : la même page dit 4096 puis 1024 ; prévoir 1024 par pièce ;
- points d'attache créés depuis des objets vides : non écrit ; les poser dans Studio ;
- textures du .glb rangées seules dans SurfaceAppearance : non écrit ;
- page `parts/meshes` illisible ce jour (coupure réseau).

## Méthode par arme
1. `mesurer.py` : liste numérotée des morceaux. La version légère garde les mêmes numéros.
2. Écrire `roblox/<code>-<nom>/recette.py` : pièces, pivots, atlas, points d'attache (modèle : `54C-azote`).
3. `alleger.py` (20 s) : relance `arme.py`, sans le modifier, avec des formes de base plus simples.
4. `deplier.ps1` : UV, plusieurs atlas en parallèle ; les faces cachées prennent peu de place.
5. `texturer.py` par `lancer.ps1` : cuisson, 1 à 3 atlas par passage. Tester d'abord sans carte graphique avec `...,128,cpu`.
6. `assembler.py` : MeshParts, pivots, attaches, contrôle, .glb et .fbx.
7. `comparer.py` par `lancer.ps1` : angle validé, puis `joueur`. Regarder, corriger, montrer.
8. Après accord sur l'envoi (quoi, combien) : place de test neuve, capture, vue première personne, coût.

Les étapes 5 à 7 d'un coup : `finir.ps1 -Dossier roblox\54B-croc -Lots "canons+tambour,mains"` (lots vides : assemble et compare seulement).

Si `arme.py` change en route, recommencer à l'étape 1. `alleger.py` garde une empreinte des scripts (`empreinte.txt`) ; les étapes suivantes refusent de mélanger deux versions.

## Options d'une recette
| Option | Effet |
|---|---|
| `verre`, `uni=(couleur, force, opacité)` | pièce sans texture : verre, ou Neon |
| `alpha` | image avec transparence (glace, arcs) |
| `ouvert` | nappe mince : `MeshPart.DoubleSided = true` |
| `EMPILER` + `famille(i)` | pièces identiques : une seule place dans l'image. `famille` limite le partage aux vraies jumelles (neige, givre) |
| `MIROIR` | forme symétrique : une moitié retournée, image plus nette |
| `CUITS`, `CUITS_NUM`, `GARDER` | détails peints dans l'image, ou gardés en volume |
| `REFERENCES`, `decor`, `apres` | vues officielles gauche et joueur, avec leurs lampes |
| `MODULES`, `FONCTION = 'monobloc.construire:oA'` | modèle rangé dans un autre fichier que `arme.py` |
| `RETOUCHES` | assombrir ou renforcer un atlas (`couleur`, `force`) |
| `GROSSIR` | agrandir une pièce que la réfraction du verre grossissait |
| `AJOUTS` | pièce dessinée pour remplacer un effet absent de Roblox (lueur du tambour du Croc) |
| `DEMELER` | sépare peinture et usure sur une tige très fine |
| `avant_cuisson(H)` | change les matières de l'original juste avant la cuisson, en mémoire |
| `formes(arme, vieux)` | formes simplifiées propres à une arme (Bonbonne) |
| `interieur=True` | paroi vue par l'intérieur (fond du liquide) |
| `COUPER_LONG` | coupe les bandes d'UV trop longues |
| `direct` dans `REFERENCES` | vraie caméra, sans miroir (Bonbonne) |

`retouches.py`, appelé par `assembler.py`, prépare la lumière comme Roblox la calcule : lumière multipliée par la couleur. Il marque chaque atlas `emission_roblox` et ne le refait pas.

`$env:AUDIT='1'` puis `deplier.ps1` : liste les copies mal placées sans rien écrire.

Deux aspects sur les mêmes formes (Gyroscope) : la recette `-amelioree` reprend la recette de base ; copier `leger.blend`, `uv/`, `empreinte.txt` et `effets.blend`, puis ne recuire que les images qui changent.

## Budget
Environ 30 000 triangles pour l'arme en main, 20 000 au plus par pièce. Une seule arme est vue de près à la fois. Version plus légère à prévoir pour les armes des autres joueurs.

Fichier texturé d'environ 27 Mo : au-dessus des 20 Mo d'Open Cloud. Envoyer la forme et les images séparément.

## Ce que Roblox ne copiera pas
- Vraie réfraction du verre et de la glace : couleur, transparence et lueur cuites à la place.
- Vernis (coat) : approché par la rugosité.
- Matières calculées en direct (liquide qui bout) : image fixe, mouvement à ajouter en effet.
- Éclairage du rendu Blender : celui du jeu sera différent.

## Outils
- `lancer.ps1` : lance un script Blender avec le verrou `laststand-rendu`.
- `cuisson.py` : textures du détaillé vers le léger, matières mélangées comprises.
- `controle.py` : triangles, trous, matières, UV et noms d'un .glb ou .fbx.
- `recolte.ps1` : quelles armes sont finies.
- `essai.py` : vérifie ces outils sur un cube.
