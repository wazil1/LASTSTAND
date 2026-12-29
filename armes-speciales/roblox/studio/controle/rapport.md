# Contrôle des armes dans Studio

> **Note du 29/12/2026.** Le Chalumeau (57B, base et amélioré) a été abandonné par l'auteur et retiré du dépôt. Ce texte le cite encore, tel qu'il a été écrit : les fichiers `57B-…` dont il parle n'existent plus ici. Il reste six armes et sept modèles.

Tenu par `studio-controle`, au 27/12/2026, troisième passage (fluidité et mémoire en jeu du Croc, de l'Azote et du Patin).

Structure : `Montage.verifier` relancé après les essais en jeu sur les neuf armes, 0 écart partout, aucun script. « Équipe » : chiffres de leur fiche, pas refaits par moi. Appels de dessin et images par seconde : effets au repos, sauf mention.

| Arme | Pièces / attaches | Triangles | Textures, plafond calculé | Maillages, estimés | Appels de dessin, images par seconde | Aspect |
|---|---|---|---|---|---|---|
| 58A Gyroscope | 39 / 6 | 34 904 | 159,6 Mo, 36 images | 2,2 Mo | chef, sans effet : 38, 60 | très proche ; manque une petite lampe rouge |
| 58A Gyroscope amélioré | 39 / 6 | 34 904 | 186,2 Mo, 41 images | 2,2 Mo | équipe : 41, 60 | proche ; même lampe rouge absente, tube rose vif en vue joueur |
| 57B Chalumeau | 22 / 4, plus 2 pour les lueurs | 23 544 | 75,8 Mo, 18 images | 1,2 Mo | équipe : 24, 59 | proche ; métal corrigé depuis par l'équipe |
| 57B Chalumeau amélioré | 22 / 4, plus 2 pour les lueurs | 23 544 | 75,8 Mo, 18 images | 1,2 Mo | équipe : 24, 60 | proche ; métal corrigé depuis par l'équipe |
| 52C Caténaire | 36 / 11 | 40 622 | 170,2 Mo, 32 images | 2,6 Mo | équipe : 212, 59 | proche ; éclairs fins |
| 52A Patin | 17 / 5 | 57 272 | 176,9 Mo, 40 images | 3,5 Mo | équipe : 183, 60 ; en jeu, tir : 217, 60 | proche ; ampoule moins pleine, éclairs fins |
| 54B Croc | 26 / 5 | 42 432 | 190,2 Mo, 50 images | 2,5 Mo | équipe, sans effet : 26, 60 ; en jeu, tir : 42, 59 | proche ; métal clair, main presque invisible en vue joueur |
| 54C Azote | 17 / 7 | 35 102 | 164,9 Mo, 37 images | 2,2 Mo | équipe, sans effet : 17, 60 ; en jeu, tir : 37, 60 | droite et gauche proches ; vue joueur trop blanche |
| 55C Bonbonne | 28 / 6 | 44 266 | 159,6 Mo, 42 images | 2,5 Mo | mesuré par moi : 30, 60 | proche ; fuite de lumière verte (module d'effets) |

Les neuf armes ensemble : 296 images distinctes, **1 299 Mo** en plafond calculé. Seuls les deux Chalumeaux tiennent dans le budget de 30 000 triangles. 60 images par seconde est le plafond de l'écran de ce PC.

## Mémoire : comment, et ce que ça vaut

- **Mesuré** : la taille en pixels de chaque image, lue une par une dans Studio (`CreateEditableImageAsync`), et le nombre de sommets et de triangles de chaque maillage (`CreateEditableMeshAsync`). Aucune lecture en erreur.
- **Calculé** : textures = largeur x hauteur x 4 octets x 1,33. Une image présente sur plusieurs pièces compte une fois. Mo = 1 024 x 1 024 octets, comme les compteurs de Roblox. Images des effets non comptées.
- **Estimé** : maillages = 48 octets par sommet et 12 par triangle. C'est mon hypothèse, pas une valeur de Roblox. Même fausse du double, elle reste petite à côté des textures.
- **Le calcul des textures surestime la réalité.** `PLAN.md` note 52,5 Mo de textures pour toute la place pendant l'essai du Gyroscope, alors que le calcul donne 159,6 Mo pour cette arme seule. Roblox commence par des versions réduites des images et monte selon l'appareil. Garder ces chiffres pour comparer les armes entre elles, pas comme mémoire réelle.
- **Pas réussi** : la mémoire réelle arme par arme. Seul le total de la place est connu, voir « Fluidité et mémoire réelle en jeu ».
- Images communes : 8 entre les deux Gyroscopes, 10 entre les deux Chalumeaux.
- Levier si la mémoire gêne : passer une image de 1024 à 512 divise son coût par quatre. La documentation de Roblox conseille 512 pour un objet de 10 x 10 studs, et les armes en font moins de 10 de long. Il faudrait de nouveaux envois, donc l'accord de l'utilisateur.

## Vue 3D de Studio blanche

Cause trouvée par le chef : la fenêtre de Studio était réduite dans la barre des tâches. Vérifié ensuite pendant un essai : fenêtre réduite, la capture est blanche et `Stats` garde les derniers chiffres (appels de dessin, triangles), alors que le compteur affiche encore 60 images par seconde. La fenêtre doit rester ouverte, et ne pas changer de taille, pendant toute la mesure.

## Fluidité et mémoire réelle en jeu

Méthode : un essai en jeu par arme, arme en main (échelle 0,3), idées allumées, sur le terrain d'essai, vue 1066 x 588, aucun Blender en marche. 45 s d'attente, 8 s de repos, puis 12 s de tir en continu par l'action `Tirer` d'`EssaiArme`. Vue contrôlée par une capture au début de chaque essai, taille de fenêtre stable, compteurs non figés.

| Cas | Images par seconde | 1 % les plus lentes | Appels de dessin (pic) | Appels pour les ombres | Processeur | Carte graphique |
|---|---|---|---|---|---|---|
| Terrain seul, sans arme (trois essais) | 60 | 49 à 56 | 9 (9) | 0 | 11,4 à 11,9 ms | 3,8 ms |
| 54B Croc, repos | 60 | 53 | 35 (35) | 258 | 10,8 ms | 4,6 ms |
| **54B Croc, tir, 28 tirs** | **59** | **43** | **42 (46)** | 258 | 11,4 ms | 3,7 ms |
| 54C Azote, repos | 60 | 55 | 26 (26) | 240 | 10,7 ms | 3,5 ms |
| **54C Azote, tir, 36 appuis** | **60** | **55** | **37 (38)** | 241 | 10,8 ms | 4,6 ms |
| 52A Patin, repos | 60 | 55 | 220 (236) | 260 | 10,7 ms | 3,8 ms |
| **52A Patin, tir, 12 tirs** | **60** | **55** | **217 (237)** | 260 | 11,4 ms | 4,7 ms |

- 60 est le plafond de l'écran. Les temps varient d'environ 1 ms d'un essai à l'autre, même sans arme : ils ne séparent pas les armes entre elles. Les appels de dessin, eux, sont stables.
- Le tir du Croc est le seul cas sous 60 : quelques images lentes, la pire à 29 ms. Une seule série propre. Une première série, écartée car la fenêtre avait changé de taille, donnait 60 et 53 : à-coup isolé possible.
- **Ombres** : les trois armes mesurées ajoutent chacune environ 250 appels de dessin pour les ombres, plus que l'arme elle-même. Constaté sur les trois armes, pas sur les six autres. C'est le chiffre à surveiller sur téléphone.
- Les 36 appuis de l'Azote comprennent les rechargements (chargeur de 12).

Mémoire réelle, compteurs de Studio pour toute la place, les 9 armes de l'Exposition comprises :

| Essai | Textures au début | Au plus haut | À la fin | Maillages |
|---|---|---|---|---|
| Croc | 92 Mo | 93 Mo | 93 Mo | 19 Mo |
| Azote | 92 Mo | 105 Mo | 87 Mo | 20 Mo |
| Patin | 87 Mo | 108 Mo | 88 Mo | 20 Mo |

- **Pas séparable par arme** : les mêmes images servent aux armes de l'Exposition, et Studio les garde en réserve. Retirer l'arme de la main ne fait pas baisser le compteur de son coût. La montée la plus forte, 21 Mo pour le Patin, est retombée ensuite, arme toujours affichée.
- Ce qu'on peut en dire : sur ce PC, **toute la place est restée sous 110 Mo de textures**, loin des 1 299 Mo du plafond calculé. Pas mesuré sur téléphone.
- Pour un vrai chiffre par arme, il faudrait une place vide, sans Exposition, et relancer Studio entre deux armes.

## Les cinq fiches relues

Pièces, pièces mobiles, attaches, triangles et nombre d'images : tout correspond à la place. Les réglages de lumière de la place sont ceux des fichiers cités (au plus un retour à la ligne final de différence). Les écarts sont dits honnêtement, sauf ces points :

1. **54C Azote** : « trois vues très proches » est trop flatteur pour la vue joueur. 29 % de la partie claire de l'arme y est brûlée, contre 1 % sur l'image. La fiche signale bien le blanc, mais plus bas. Non dits : la lame du haut, à droite, est plus grise, sans bord bleuté ; les bords givrés de la plaque de couche sont ternes en vue joueur.
2. **58A Gyroscope amélioré** : la lueur rouge du voyant, visible sur l'image en vue joueur, manque comme sur le Gyroscope normal. La fiche ne le dit pas.
3. **54B Croc** : « HALLES N°3 » est lisible sur l'image à gauche, pas sur la planche Studio. La fiche dit seulement « lisible de près ».
4. **52A Patin** : la vue joueur avec effets est dite regardée, mais il n'y a pas de capture `effets-joueur.jpg`.
5. **54B Croc et 54C Azote** : fluidité avec effets : mesurée depuis, voir plus haut.
6. **Lignes à rafraîchir** : les fiches disent « vrai jeu pas vérifié », alors que `rendus/en-jeu/` contient maintenant des captures en jeu, sauf pour les deux versions améliorées.

Le Gyroscope normal n'avait pas de fiche : j'en ai créé une courte.

## Gyroscope (58A) : les trois défauts revus de près

1. **Plaques pâles et floues : fausse alerte.** De près (`58A-plaques-de-pres.jpg`), « DANGER DE MORT » et « 058 » sont nets et lisibles. Le flou venait de la taille de la capture. Elles restent un peu plus claires que l'image.
2. **Embout gris clair : fausse alerte.** C'est le bout coupé d'une griffe, du même métal que le reste. Sur l'image, il est dans l'ombre (`zoom-58A-embout.png`). Rien à corriger.
3. **Lueur rouge du voyant : vrai manque.** Le modèle d'origine a une petite lampe rouge près du voyant (`armes/58A-gyroscope/details.py`, ligne 52) ; je n'en ai trouvé aucune dans les réglages ni dans le module d'effets. Essai sur une copie : deux lampes sans ombre, couleur 255, 60, 35, force 0,9, portée 1,1, à X = ±0,52, Y = 0,53, Z = 2,95 du centre. La lueur revient (`58A-voyant-sans-lampe.jpg`, `58A-voyant-avec-lampe.jpg`), mais elle colore un peu trop le bloc du manomètre : partir plutôt de 0,5, valeur pas essayée. Rien n'est modifié dans l'arme.

## Chalumeaux : métal

Mon essai (`57B-metal.png`) conseillait `SurfaceAppearance.Color` à 0,72 sur `coque` et `volets`. `studio-gravite-feu` l'a posé depuis, à 0,67 / 0,69 / 0,71 sur le Chalumeau normal d'après sa fiche. Je n'ai pas revérifié l'aspect après ce réglage.

## Envois

`audit-envois.ps1`, lancé au passage précédent et pas refait depuis (rien de nouveau dans `envoyes*.csv`) : 336 fichiers notés, aucun envoyé deux fois, 336 refus 403 sans compte. 320 sont dans `ENVOI.md` ou `ENVOI-55C.md`, les 16 autres dans `roblox/REMPLACEMENTS.md`, avec l'accord de l'utilisateur noté dans `ENVOI.md` (ligne 329). Limite : un envoi non noté dans `envoyes*.csv` ne se verrait pas.

## À savoir pour la suite

- Sous `Racine`, une liaison porte parfois le même nom qu'un point d'attache : `Visee` (Gyroscopes), `Electrode` (Caténaire), `Bouteille` (Bonbonne), `Bouche` (Chalumeaux). Chercher avec `IsA("Attachment")`.
- La caméra de Studio repasse en mode `Fixed` après une capture ou un script. La remettre juste avant chaque capture.
- Avant toute mesure en mode édition, vérifier que `Stats.SceneDrawcallCount` monte quand l'arme est devant la caméra. S'il reste à 3, la vue n'est pas dessinée et les chiffres ne valent rien.
