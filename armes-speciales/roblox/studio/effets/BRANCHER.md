# Brancher les effets de toutes les armes dans EssaiArme

> **Note du 29/12/2026.** Le Chalumeau (57B, base et amélioré) a été abandonné par l'auteur et retiré du dépôt. Ce texte le cite encore, tel qu'il a été écrit : les fichiers `57B-…` dont il parle n'existent plus ici. Il reste six armes et sept modèles.

Préparé puis essayé en jeu le 27/12/2026 : les 9 armes sont `prete = true`, une fiche par arme dans ce dossier. La table des options est dans `Branchement.luau`, copiée dans `ServerStorage.Effets.Branchement`.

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
| 54B Croc | `vapeur`, `tambour`, `volants`, `chiens`, `detentes` | un canon après l'autre ; les bielles ne suivent pas les volants ; `Aiguille` vérifiée tournée, mais aucun module ne l'anime |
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
| 58A | 0 | 4 (améliorée : 6) | 5 | 17 / 19 avec la charge |

Le Patin et la Caténaire ont beaucoup de bandes : 60 images par seconde en tir sur ce PC, mais jusqu'à 291 appels de dessin. S'il le faut, `B.prendre(m, idees, { qualite = "basse" })` les allège.

Prêtes dans la table : les neuf. Seul le Gyroscope normal est `choisi` : les idées des huit autres restent éteintes.

## Lampes : à dire aux équipes

Croc, Azote et Bonbonne : mon module pose déjà les lampes de l'arme. Ne pas en ajouter dans `Reglages-<code>`, sinon elles comptent deux fois (l'erreur du Gyroscope). Le Patin, la Caténaire, le Croc et l'Azote suivent déjà cette règle.
Ces lampes n'existent qu'avec le module : l'Exposition et la Vitrine n'en ont pas.

## Sommes à retrouver après la copie

| Module | Octets | Somme |
|---|---|---|
| 52A-patin | 10408 | <numero> |
| 52C-catenaire | 11690 | <numero> |
| Arc | 20292 | <numero> |
| 54B-croc | 22608 | <numero> |
| 54C-azote | 21811 | <numero> |
| 55C-bonbonne | 37425 | <numero> |
| 57B-chalumeau | 30105 | <numero> |
| 58A-gyroscope | 27061 | <numero> |
| Branchement | 5906 | <numero> |

`ReplicatedStorage.Effets` a encore les anciennes versions de six modules : 54B, 54C, 55C, 57B, 58A et Branchement. Je n'y ai pas touché.

## Corrections essayées

| Arme | Résultat |
|---|---|
| 55C, ombre de `Lueur_Gueule` | gardée, coût non mesurable ; défaut d'origine non reproduit en jeu |
| 55C, gouttes | étirées dans le sens du vol, elles ressemblaient à des billes |
| 58A, voyants rouges | gardés, force 0,5 |
| 58A améliorée, rose | venait des lampes du trou noir : `forceLampesTrou` 0,6, en plus de `forceTube` 0,4 |
| 57B, encoches | disparues |
| 57B, feu | baissé, plus proche de l'image validée ; `largeurFlamme` reste à 1 |
| Premier tir | essayé sur le Chalumeau seulement : pas de plaque unie |

## Pas vérifié

- `EssaiArme-branche.client.luau` compile, mais n'a pas tourné en jeu : touches, visée, relâché du bouton.
- L'aspect en qualité basse, un téléphone, plusieurs joueurs.
- Les recharges (`rechargement`, R) en image.