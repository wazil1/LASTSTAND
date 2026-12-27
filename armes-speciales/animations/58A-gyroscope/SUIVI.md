# 58A Gyroscope (base et améliorée) : suivi des animations

Tenu par la discussion `anim-gyroscope`. Module : `Animations.luau` (un seul pour les deux versions ; les gestes propres à l'améliorée vont dans `amelioree`).

Règles de l'utilisateur pour cette arme : **arme de poing à UNE main** (pas de main gauche au repos, elle peut venir pendant un geste) ; griffes fixes ; la version améliorée doit se distinguer aussi par ses gestes.

Déjà validé avant les animations : la place de l'arme à l'écran, `tenue.p = V(0.3, -0.3, -0.45)`, pour les deux versions.

## Étape 1 : mains et port : VALIDÉE, choix B

Les 4 variantes sont à une main, pose de main du Desert Eagle (`droite = 6`). La version améliorée reprend la même prise (pas de table `amelioree.mains`).

| Variante | Contenu | Par rapport à la tenue validée |
|---|---|---|
| A | État actuel. La main est sous le bord de l'écran. | identique |
| B | Arme remontée, droite : doigts et dessus de la main visibles, avant-bras qui entre par le bas. | 0,40 stud plus haut, 0,08 plus à droite, bouche baissée de 3° : la roue monte jusqu'à la hauteur du viseur, à droite |
| C | Arme penchée de 18° vers l'intérieur, avant-bras en biais depuis le coin droit. | 0,44 plus haut, 0,10 plus à droite, penchée |
| D | Bras tendu : arme plus loin, roue tournée de 9° vers le joueur, long avant-bras. | 0,55 stud plus loin (arme environ un quart plus petite à l'écran), 0,28 plus haut, 0,45 plus à droite |


## Défauts à signaler au chef Studio à l'étape tir

- Un clic part en 2 coups.
- Un anneau blanc reste près du viseur après un tir.
- Gyroscope + : tir dans le vide invisible.
- Recharge : 2 s côté serveur (proposition).

## Étape 1 : état au 27/12, 22 h 30

- Planche en jeu (prise par le chef Studio, version de base) : `planches/mains-jeu.png`, captures dans `planches/mains-jeu/`. Montrée à l'utilisateur dans cette discussion avec mon avis : **B** (main bien visible sans rapetisser la roue ; D si B prend trop de place).
- Vu sur cette planche : A aucune main ; B et D main et poignet visibles ; C main en partie derrière le compteur de munitions. **C corrigée ensuite** (penchée de 18° au lieu de 24°, remontée de 0,10) : pas encore reprise en image en jeu.
- Lettre enlevée du champ `nom` (elle s'affichait deux fois en jeu).
- Doigts contrôlés de près au banc de la fenêtre 2 : la main serre la poignée, l'index tombe sur la détente (`planches/controle/doigts-cote-gauche.jpg`, `doigts-cote-droit.jpg`). 8 poses (base et +) sans erreur.
- Module **repoussé dans la fenêtre 1** à 22 h 23 (1232 caractères), à sauver par le chef Studio.
- **Pas fait** : capture en jeu de la C corrigée ; captures en jeu du Gyroscope + (même prise que la base) ; essai en jeu par moi (la fenêtre 1 était en Play à chacun de mes tours).

## Étape 1 : état au 27/12, 22 h 40

- Captures en jeu refaites par le chef Studio : `planches/mains-jeu.png` (base, C corrigée) et `planches/mains-jeu-plus.png` (Gyroscope +, A à D). Vérifiées par moi : la C corrigée ne passe plus derrière le compteur de munitions ; le + a exactement la même prise.
- Module (1232 caractères) poussé et **sauvé** par le chef Studio.
- Les deux planches sont montrées à l'utilisateur dans cette discussion, avec mon avis : B (D si B prend trop de place).
- Pas fait par moi : un essai en jeu en mouvement (tir, marche) avec la nouvelle tenue ; à regarder aux étapes suivantes.

**Choix de l'utilisateur (27/12, vers 22 h 45) : « La B »**, après avoir vu les deux planches en jeu (base et +). Écrit dans `choix = { mains = "B" }`. Le Gyroscope + garde la même prise (il n'a rien demandé d'autre).

Reste à vérifier pour B : la tenue en mouvement (marche, tir, visée), aux étapes concernées.

## Étape 2 : sortie et rangement : VALIDÉE, choix B

Le geste de base, et ce qui change pour le Gyroscope + : l'arme **flotte au-dessus de la main ouverte**, puis la main la rattrape ; les anneaux tournent à l'envers et plus longtemps. Au rangement, la main s'ouvre, l'arme monte toute seule puis tombe.

| Variante | Gyroscope | Durée (prêt à tirer) |
|---|---|---|
| A | Montée sèche : d'en bas, courte, dépasse un peu et se pose. | 0,50 s (0,38) ; + : 0,84 s |
| B | Dégainé de la hanche : l'arme arrive couchée par la droite, un coup de poignet la redresse. | 0,60 s (0,48) ; + : 0,94 s |
| C | Réveil du gyroscope : montée lente et lourde, les anneaux tournent vite puis se calent d'un coup. | 0,94 s (0,82) ; + : 1,28 s |
| D | Garde haute : bouche au ciel, une pose, puis l'arme s'abat sur la cible. | 0,80 s (0,68) ; + : 1,14 s |

État au 27/12 23h20 : vérifié au banc (16 poses base et +, sans erreur ; arme hors écran au départ et à la fin mesurée pour A et B, C et D abaissées ensuite de 0,15 et 0,3 sans nouvelle mesure), module poussé dans la fenêtre 1 (7587 caractères, à sauver par le chef), 40 captures prises en jeu, console sans erreur. Planches : `planches/sortie-jeu.png` (base) et `planches/sortie-jeu-plus.png` (Gyroscope +), captures brutes dans `planches/sortie-jeu/` et `planches/sortie-jeu-plus/`. Non vérifié : le geste en mouvement (seulement des instants figés), les sons.

Choix de l'utilisateur le 28/12 : « La B » (dégainé de la hanche), après les planches en jeu et les deux vidéos du chef. Vaut pour la base et le Gyroscope +.
