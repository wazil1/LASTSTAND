# 58A Gyroscope (gravité) : arme validée

L'utilisateur a validé l'arme entière le 26 décembre 2026. À lire sans modifier ce dossier. La conversion Roblox a été faite ensuite : voir `../../roblox/`.

Les deux côtés sont validés. Le côté gauche (compteur, plaque, marques, cadran, voyant, graduations, vis recopiés du côté droit) a été complété puis validé séparément, sur `rendus/final-gauche/planche-gauche.png`.

## L'arme

- **Arme de poing, tenue à UNE main**, comme le pistolet laser de Black Ops 2. Demande de l'utilisateur : pas de crosse, pas de prise avant.
- La pièce vedette est la roue avec son trou noir. Le reste doit rester discret.
- Deux versions, même géométrie, seules les matières changent :
  - **normale**, « l'atelier » : peinture bleu canard écaillée, acier un peu rouillé, laiton verdi, poignée brun-rouge ;
  - **améliorée**, « les fissures » : fonte noire fendue de violet près de la roue, laiton et cuivre brûlés, poignée noire.

## Script et vues

- Script : `arme.py`. Construire avec `random.seed(581); vide(); normale()` ou `random.seed(581); vide(); amelioree()`. Pas de fichier `.blend`.
- Modules utilisés : `gyro.py`, `coeurs.py` (`trou_noir`), `liaisons.py` (`coulee`), `interieurs.py` (`tube`), `pistolets.py` (`tambour_poignee`), `habits.py` (`atelier`, `fissures`), `details.py` (`marques`, `trophees`, `compteur`), `gauche.py` (`completer`), `commun/` et `outils/plugins.py`. Les autres fonctions et les `choix_p*.py` sont des essais non retenus.
- Rendu, toujours par `rendre.ps1` (verrou partagé) : `& .\armes\58A-gyroscope\rendre.ps1 -Sortie rendus\essai -Largeur 1280 -Ech 20 -Vues hero,d1`.
- Vues : `hero` (côté droit), `d1` roue, `d2` tube, `d3` griffes, `d4` poignée, `gauche`, `joueur`, `g1` roue à gauche, `g4` poignée à gauche. Préfixe `a` pour l'améliorée : `ahero`, `ad1`, `ajoueur`…
- `gauche`, `joueur`, `g1`, `g4` : la scène est retournée en miroir, puis l'image est retournée. **Ne pas exporter le modèle depuis ces vues.**
- Repère Blender : bouche vers +X, haut vers +Z, côté droit vers -Y. L'arme va d'environ x = 0,95 à 7,5 et z = -3,6 à 1,9.

## Images

- Vues par l'utilisateur au moment de la validation (`rendus/final/`) : `avant-apres.png`, `planche-normale.png`, `planche-amelioree.png`, et les vues séparées `hero`, `d1` à `d4`, `ahero`, `ad1` à `ad4`.
- Côté gauche, rendu après (`rendus/final-gauche/`) : `planche-gauche.png`, `gauche`, `joueur`, `g1`, `agauche`, `ajoueur`, plus `hero` refait avec le modèle complet. `g4.png` et `controle.png` viennent d'un essai antérieur.

## Pièces qui peuvent bouger

Rien n'est animé. Axes et positions viennent du modèle ; les mouvements sont des propositions, pas encore validées. Beaucoup de noms Blender se répètent (`tour`, `boite`, `tige`, `jante`) : repérer les pièces par nom et position.

Centre de la roue : **C = (2,75 ; 0 ; 0,10)**.

| Pièce | Objets | Axe | Mouvement proposé |
|---|---|---|---|
| Anneau extérieur du gyroscope | `anneau 2` (rayon 0,835), ses 48 `gravure`, et ses pivots | rotation autour de **Z**, par C | tourne lentement au repos, vite au tir |
| Anneau intérieur | `anneau 3` (rayon 0,665), ses 40 `gravure`, et ses pivots | rotation autour de **(0,81 ; 0,58 ; 0)**, par C ; cet axe est porté par l'anneau extérieur et tourne avec lui | tourne sur l'anneau extérieur |
| Disque de matière | `accretion` (rayon 0,31 à 0,57) | rotation autour de sa propre normale, par C | tourne en continu |
| Débris autour du trou noir | `debris` et petites `sphere` à moins de 0,6 de C | tournent autour de C | orbite lente, aspirés au tir |
| Matière dans l'arme | `courant` : x 3,02 à 3,60 (z 0,10), 4,15 à 5,80 et 5,98 à 7,38 (z 0,05) | défile et tourne autour de **X** | coule vers la bouche, plus vite au tir |
| Bagues de cuivre entre les griffes | 2 `jante` à x = 6,55 et 6,92 (rayons 0,40 et 0,30), z = 0,05 | rotation autour de **X** | tournent en sens inverse au tir |
| Ressort sous le tube | ressort de cuivre et tige polie, de (4,10 ; 0 ; -1,13) à (5,42 ; 0 ; -0,60) | glisse le long de cette ligne | s'écrase au recul |
| Détente | `detente` | rotation autour de **Y**, haut en (3,02 ; 0 ; -1,34) | au tir |
| Compteur, un par côté | 3 `rouleau` et leurs chiffres, x = 4,01 / 4,16 / 4,31, y = ±0,28, z = -1,02 | rotation autour de **X** | zombies tués (idée présentée à l'utilisateur) |
| Aiguille du cadran, une par côté | petite `boite` rouge, y = ±0,33 | rotation autour de **Y**, par (1,42 ; -0,98) en x, z | suit les munitions |
| Chaînette du talon | `maillon`, `jeton`, `dent` | pend de (1,20 ; -0,06 ; -2,78) | se balance |

**Griffes : elles ne peuvent pas tourner telles quelles.** Chaque griffe (`ruban`, six en tout) est le prolongement d'une barre qui fait le tour de la roue, d'un seul tenant. C'est une demande de l'utilisateur : l'avant et l'arrière doivent être bien reliés. Les laisser fixes et faire bouger la matière au milieu.

Fixes aussi : la jante bleu canard, l'anneau de laiton gradué, les arceaux arrière, la poignée, la garde et son barbelé.

Prise de main : vers (2,0 ; 0 ; -2,0). Petit anneau de visée au-dessus du tube, vers x = 4,45.

## Verre et lumière

- **Verre** : un seul, `verre`, x 4,14 à 5,74, rayon 0,40 qui descend à 0,20, axe z = 0,05.
- **Trou noir** : sphère de rayon 0,25 en C, noir absolu, sans reflet.
- **Halo** : 2 fins `anneau` lumineux autour de la sphère. Ils sont tournés vers la caméra du côté droit : dans Roblox, les faire toujours face au joueur.
- **Matière violette** : `accretion` et `courant`, couleurs et transparence peintes sur les sommets (attribut `Col`).
- **Bouche** : mini trou noir de rayon 0,06 en (7,40 ; 0 ; 0,05), avec son halo.
- **Voyant rouge**, un par côté : (1,45 ; ±0,30 ; -0,42). Idée présentée : il s'allume quand l'arme est prête.
- **Fissures violettes** (améliorée seulement) : dans les matières, pas dans la géométrie.
- Violet de l'arme : RVB linéaire proche de (0,24 ; 0,05 ; 1), presque blanc au centre.
- Lumières `lueur` et `alerte` : pour le rendu, à refaire dans Roblox.

## Effets de tir

Aucun effet n'est modélisé ni validé. Propositions :

- Départ : (7,40 ; 0 ; 0,05), direction +X.
- Charge : les anneaux accélèrent, le disque se resserre, la matière file dans le tube.
- Tir : une petite bille noire cerclée de violet part de la bouche ; à l'impact, elle attire les zombies puis se referme.
- Après : le disque s'éteint presque, puis se reforme ; le voyant se rallume quand c'est prêt.

## À savoir pour la conversion

- 775 objets dans la scène de rendu, décor et lampes compris. Des courbes et des biseaux non appliqués. Le nombre de triangles n'a pas été mesuré.
- **Exporter sans appeler `studio()`** : cette fonction ajoute le décor et les lampes.
- Les matières dépendent de la position dans la scène : cuire les textures avec l'arme à sa place d'origine. C'est essentiel pour les fissures, réglées sur la distance au centre de la roue.
- Côté gauche : les copies en miroir ont une échelle négative en Y (appliquer l'échelle, recalculer les normales). Le compteur et la plaque sont tournés d'un demi-tour, pas mis en miroir : ils se lisent dans le bon sens.
- Le joueur voit surtout le côté gauche : y garder le plus de détail.
- Textes : police Windows Bahnschrift, à cuire dans les textures.
- L'utilisateur a été prévenu que les fissures de l'améliorée sont discrètes de loin ; il a validé l'arme sans demander de les renforcer.
