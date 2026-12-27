# Brancher les effets de toutes les armes dans EssaiArme

Préparé le 27/12/2026 sans la fenêtre. La table des options est dans `Branchement.luau`, copiée dans `ServerStorage.Effets.Branchement`.

## Pour le chef

1. Recopier `ServerStorage.Effets` dans `ReplicatedStorage.Effets`, avec le nouveau module `Branchement`.
2. Remplacer `EssaiArme` par `EssaiArme-branche.client.luau` : c'est ta version du disque, avec la table remplacée par `Branchement`.
3. Quand une arme a passé son tour : `prete = true` dans `Branchement.luau`, sur le disque et dans la place. Avant, elle s'affiche sans effet.
4. Quand l'utilisateur choisit le tir avec toutes les idées : `choisi = true`. Seul le Gyroscope normal l'a aujourd'hui.

Touches : clic = tirer (tenir pour le Chalumeau), R = recharger, G = idées, E = arme suivante, F = inspecter.
Changement par rapport à ta version : les idées s'allument d'office seulement pour une arme `choisi`. Avec `idees = true` pour toutes, l'utilisateur verrait des idées qu'il n'a pas choisies.

## Options par arme

| Arme | Idées (touche G) | Particularité |
|---|---|---|
| 52A Patin | `bobinesEnChaine`, `hublotsEteints`, `pompe`, `rechargement` | vise un point ; coup de pompe 0,45 s après le tir ; la pièce `Pompe` ne bouge pas |
| 52C Caténaire | `dynamosEmballees`, `sauts`, `fusiblesEteints`, `rechargement` | vise un point ; quatre faux ennemis près du point pour montrer les sauts ; 6 coups ; aucune pièce ne bouge |
| 54B Croc | `vapeur`, `tambour`, `volants`, `chiens`, `detentes` | un canon après l'autre ; les bielles ne suivent pas les volants ; `Aiguille` reste fixe jusqu'à vérification (voir « À mon tour ») |
| 54C Azote | `vapeur`, `munitions`, `mecanique`, `detente` | 12 coups, la lueur du réservoir baisse |
| 55C Bonbonne | `pulsation`, `gouttes`, `souffle`, `fleches`, `chargeur`, `brume`, `vol`, `eclats`, `flaque`, `machoire` | vise un point ; 16 fléchettes ; sans idées, le clic ne fait que briller la gueule |
| 57B Chalumeau, base et améliorée | `tourbillon`, `ouies`, `detente` | flamme tant que le bouton est tenu ; volets et flamme sont déjà validés, visibles sans G |
| 58A Gyroscope, base et améliorée | `anneaux`, `disque`, `courant`, `bagues`, `detente`, `charge`, `bille` | base : prête et choisie |

Un clic avec le chargeur vide recharge. Cadences et nombres de coups sont choisis pour la démonstration, pas pour le jeu.

## Essayé, hors de Workspace et sans image

Les 9 armes, à l'échelle 0,3, avec et sans idées : repos, tirs jusqu'au chargeur vide, recharge, arrêt, retrait. Aucune erreur, rien laissé derrière, pièces et forces lumineuses revenues à leur valeur.
Pour cet essai, la bille du Gyroscope et les fléchettes de la Bonbonne étaient rangées ailleurs que dans `Workspace`.

| Arme | Bandes (sans / avec idées) | Lampes | Émetteurs | Particules au premier tir |
|---|---|---|---|---|
| 52A | 238 / 238 | 3 / 6 | 1 / 3 | non compté |
| 52C | 304 / 432 | 3 / 3 | 1 / 5 | non compté |
| 54B | 0 | 6 | 12 | 26 |
| 54C | 0 | 3 | 8 / 11 | 35 |
| 55C | 0 / 1 | 1 / 4 | 0 / 13 | 0 / 12, éclats en plus à l'impact |
| 57B | 43 | 2 | 17 | environ 124 présentes en continu |
| 58A | 0 | 2 | 5 | 17 / 19 avec la charge |

Le Patin et la Caténaire ont beaucoup de bandes : fluidité à mesurer en premier pendant leur tour. S'il le faut, `B.prendre(m, idees, { qualite = "basse" })` les allège.

Prêtes dans la table : Gyroscope normal, Croc, Azote. Pour le Croc et l'Azote, la lumière de l'arme est réglée, mais leurs effets n'ont pas encore été vus en image.

## Lampes : à dire aux équipes

Croc, Azote et Bonbonne : mon module pose déjà les lampes de l'arme. Ne pas en ajouter dans `Reglages-<code>`, sinon elles comptent deux fois (l'erreur du Gyroscope). Le Patin, la Caténaire, le Croc et l'Azote suivent déjà cette règle.
Ces lampes n'existent qu'avec le module : l'Exposition et la Vitrine n'en ont pas.

## Pas vérifié

- L'aspect de ces effets, sauf le Gyroscope normal : aucune image faite.
- `EssaiArme-branche.client.luau` compile, mais n'a pas tourné en jeu. Les touches, la visée et le relâché du bouton non plus.
- Images par seconde, sauf le Gyroscope normal.

## À mon tour

- Aiguilles : le chef a posé les cadrans corrigés (Croc, deux Chalumeaux, deux Gyroscopes). Il a vérifié `Aiguille_D` du Gyroscope : une seule aiguille visible. Pour le Croc et les Chalumeaux, tourner l'aiguille de 90 degrés et regarder **avant** de l'animer.
- Ensuite, corriger le commentaire du Croc dans `Branchement.luau` (disque et place), qui dit encore de ne pas animer l'aiguille.
- Aucun module n'anime d'aiguille aujourd'hui.
