> Écrit avant le montage dans Studio. L'état actuel est dans `ETAT.md`, à la racine de `armes-speciales`.

# Mettre une arme dans une place Roblox de test

**Rien n'a été envoyé. Tout ce dossier est local. Les étapes 3 et 4 envoient sur le compte : accord de l'utilisateur d'abord, en disant quoi et combien.**

## Marche à suivre
1. **Préparer** (local, environ 10 s par arme, sans carte graphique), une fois les cuissons et `assembler.py` finis :
   `blender -b --factory-startup --python-exit-code 1 --python roblox/import/manifeste.py -- roblox/58A-gyroscope`
   Lire les lignes `ATTENTION`. Relancer autant de fois que voulu : seules les images qui ont changé prennent un nouveau nom.
2. **Place neuve**, vide, jamais le jeu. Lancer d'abord `essai-lumiere.luau` dans la barre de commande : il n'envoie rien.
3. **Forme** : Fichier > Importer, `import/<arme>/<arme>.fbx`. « Scale Unit » sur Stud, « Import Only As Model » activé, « Merge Meshes » désactivé.
   « Upload to Roblox » est **actif par défaut** et met le modèle dans l'inventaire.
4. **Images** : celles de `import/images/` citées par la fiche de l'arme. Noter chaque numéro dans `identifiants.luau`, en face de son nom. Ces numéros sont gardés quand on relance l'étape 1.
5. **Monter** : mettre `Montage.luau`, `identifiants.luau` et `<arme>/manifeste.luau` en ModuleScript dans `ServerStorage.Import`, puis dans la barre de commande :
   `local I = game.ServerStorage.Import; local M = require(I.Montage:Clone()); M.monter(workspace["58A-gyroscope"], require(I["58A-gyroscope"]:Clone()), require(I.identifiants:Clone()))`
   Marche aussi sans aucun numéro d'image : l'arme est grise, mais place, taille et mécanismes se vérifient.
6. **Contrôler** : `M.verifier(modele, manifeste)` doit rendre une liste vide.

## Ce qui serait envoyé (mesuré le 26/12 vers 23 h 30, à refaire après les dernières cuissons)
| Arme | Modèle | Images | Poids des images | Triangles |
|---|---|---|---|---|
| 52A-patin | 3,6 Mo | 41 | 30,7 Mo | 57272 |
| 52C-catenaire | 2,6 Mo | 32 | 29,2 Mo | 39009 |
| 54B-croc | 2,8 Mo | 52 | 28,1 Mo | 42432 |
| 54C-azote | 2,6 Mo | 39 | 27,0 Mo | 35102 |
| 58A-gyroscope-amelioree | 2,5 Mo | 43 | 24,2 Mo | 34472 |
| 58A-gyroscope | 2,5 Mo | 38 | 24,2 Mo | 34472 |
| **Total des 6** | **16,4 Mo** | **231** | **160,4 Mo** | |

Les images communes ne sont comptées qu'une fois dans le total. Chiffres à jour : `total.json`. Le Chalumeau (2 versions) n'est pas compté ici.
Pour un premier essai, **une seule arme suffit**.

## Limites et coûts (doc officielle, version du 18/12/2026)
| Sujet | Ce qui est écrit |
|---|---|
| Fichier par Open Cloud | 20 Mo au plus |
| Maillage | 20 000 triangles au plus, une matière, un jeu d'UV |
| Images | 1024 au plus pour ces matières ; normale OpenGL ; rugosité, métal et lumière en gris |
| Prix | **pas trouvé écrit** pour les images et les modèles. Par Open Cloud, mettre `"expectedPrice": 0` : l'envoi échoue au lieu de coûter |
| Mise à jour | un modèle .fbx peut être mis à jour ; une image **jamais** : une image changée est un nouvel envoi |
| Contrôle | chaque envoi passe par la modération |
| Visibilité | par défaut, images et maillages sont utilisables par tous, **sans retour en arrière**. Pour les réserver, activer « Asset Privacy » dans le tableau de bord **avant** d'envoyer (choix de l'utilisateur) |

## Ce que fait `Montage.luau`
- Retrouve l'arme même arrivée tournée ou à la taille x100, la remet droite, bouche vers -Z, 1 unité Blender = 1 stud (option `echelle`).
- Crée `Racine`, invisible, au centre : elle porte les points d'attache. Pièces mobiles en `Motor6D` (animer `Transform`), les autres soudées.
- S'arrête sans rien toucher si une pièce manque ou si la forme ne correspond pas à la fiche.
- Lumière : Roblox la multiplie par la couleur en dessous. `outils/retouches.py` le corrige à l'assemblage et ses valeurs sont prises telles quelles ; seule une arme pas encore retouchée est corrigée par `manifeste.py`. `gainLumiere` règle l'ensemble, `emission = "brute"` garde les valeurs de Blender.

## Vérifié ou non
- **Vérifié** : noms, taille, pivots, UV, normales et tangentes du .fbx, relus dans le fichier et comparés au .glb. `Montage` essayé sur 5 armes dans un faux Roblox, qui refuse toute propriété absente de la doc.
- **Pas vérifié, Studio était fermé** : le comportement réel de l'importeur, le droit d'écrire les images depuis un module, l'aspect de la lumière, du verre et de la glace, la teinte lue en sRVB.
- **Miroir** : refus essayé sur le Gyroscope, calculé pour 4 autres armes. Le Patin est symétrique, un miroir n'y serait pas vu : contrôler à l'œil.
- `forceMax` vaut 60 : le maximum accepté par Roblox n'est pas écrit dans la doc.
