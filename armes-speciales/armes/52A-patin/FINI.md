# 52A LE PATIN : arme validée par l'utilisateur le 26/12/2026

Fusil électrique bâti sur un rail de métro volé. Un seul gros tir perçant à la fois.
Dossier à lire sans le modifier. Si l'arme change, cette fiche sera mise à jour.

## Script et repères

- Script final : `arme.py` (copie figée identique : `arme-v2-deux-cotes.py` ; `arme-v2-complete.py` est la version d'avant le côté gauche). Bibliothèques dans `commun/`.
- Construction : `vide()` puis `p52A()`. Ne pas définir la variable `PATIN_ESSAI`, elle sert aux variantes.
- Choix retenus, déjà réglés dans `CHX` : bouche E, moteur E, énergie A, patin E, crosse C, camo E. Les autres fonctions `bouche_A`, `moteur_C`, etc. sont des variantes refusées.
- Repères : bouche vers **+X**, haut **+Z**, côté visible **-Y**. L'arme va d'environ x = 0,3 à 9,2.
- Environ 738 objets, dont beaucoup de courbes (câbles, bobines, arcs) à convertir en maillage.
- **À exclure de l'export : les objets nommés `coupe`** (cachés au rendu). Ils percent les hublots par modificateur booléen : appliquer les modificateurs du rail avant de les retirer.
- Les arcs et les lampes `lueur` servent au rendu : à refaire en effets Roblox, pas à exporter en maillage.

## Images validées

- `rendus/v2-complete/hero.png` : l'arme entière, la référence validée. `rendus/v2-deux-cotes/hero.png` : la même vue avec le côté gauche complété.
- `rendus/v2-complete/d5.png` (crosse) et `d6.png` (rail, levier, hublots).
- `rendus/v2-complete/d1.png` (moteur), `d2.png` (bouche), `d3.png` (pompe), `d4.png` (hublots) : gros plans de la même version, rendus après la validation.

## Côté gauche, celui que le joueur voit

- `rendus/v2-cote-gauche/gauche.png` et `joueur.png`. Scène en miroir pour ces vues : ne pas exporter depuis elles.
- Complété après la validation, à la demande de l'utilisateur (fonction `cote_gauche`) : balais de laiton et étincelles, second câble rouge et cosse, bornes de porcelaine des bobines, tuyau de l'ampoule, boulons et vis. Le côté droit est inchangé. Résultat validé par l'utilisateur le 26/12/2026.

## Pièces qui bougent

| Pièce | Objets | Mouvement |
|---|---|---|
| Pompe | `pompe` et ses 2 `virole` (x 5,56 et 6,48), `chariot`, bras, `traverse`, petit `ressort` et `tige` des ciseaux, 2 `archet` et leurs boules | Glisse sur **X**, axe y = 0, z = -1,22. Au repos elle est en arrière : le geste est une poussée vers l'avant (+X), le ressort la ramène. Course d'environ 0,13 avant que les spires se touchent, jusqu'à 0,25 si on accepte qu'elles se croisent |
| Ressort de la pompe | `ressort` entre x 6,53 et 6,91, z = -1,22 | S'écrase sur X avec la pompe |
| Couteau du disjoncteur | `couteau`, `manche` | Tourne autour de **Y**, pivot (2,62 ; 0 ; 0,79). Modélisé ouvert, à environ 20° au-dessus de l'horizontale ; fermé, il se couche vers l'arrière dans la mâchoire de x = 2,05 |
| Détente | `detente` | Tourne autour de **Y**, vers (2,75 ; 0 ; -0,45) |
| Induit de la dynamo | `arbre`, 44 `lame` (x 3,25 à 3,55), `tete de bobine` | Tourne autour de **X**, axe y = 0, z = -0,90. Attention : les lames de la crosse s'appellent aussi `lame` (x 0,6 à 1,8) |

Fixes : bobines, couronne, longeron, barre de cuivre, paliers, cage de l'ampoule, crosse.

Prises de main : droite vers (2,1 ; 0 ; -1,0), gauche sur la pompe vers (6,0 ; 0 ; -1,22).
Visée : hausse à x = 3,60, guidon à x = 5,60, sur le dessus du rail (z = 0,62).

## Verre et lumière

- **Verre** : ampoule de mercure et ses 6 bras (`ampoule`, `bras de verre`), centre vers (4,56 ; 0 ; -0,90).
- **Bleu continu** : `vapeur` et `coeur` dans l'ampoule, `plasma` au centre des bobines (z = 0,19).
- **Arcs animés** : les 3 hublots (x 4,20 / 4,80 / 5,40 ; z = 0,13), les balais de la dynamo, l'archet contre la barre (z vers -0,64), le bout de la couronne.
- Bleu de l'arme : RVB linéaire proche de (0,06 ; 0,28 ; 1), cœur des arcs presque blanc.
- **Le rail reste en acier noirci, sans aucun éclair dessus** : demande de l'utilisateur.

## Tir

Départ du tir : entre les boules de la couronne, vers (9,1 ; 0 ; 0,19), direction +X.

Idées proposées à l'utilisateur pendant le design. Il a validé l'arme, mais pas encore ces animations en détail :

1. Les trois bobines s'allument l'une après l'autre, puis un seul éclair perçant part de la couronne.
2. Les hublots s'éteignent après le tir.
3. Coup de pompe : l'archet racle la barre de cuivre dans une gerbe d'étincelles, et les hublots se rallument.
4. Rechargement : le couteau du disjoncteur se referme et la dynamo tourne plus vite.
