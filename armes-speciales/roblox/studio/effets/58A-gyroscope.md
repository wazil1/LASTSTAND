# 58A Gyroscope : effets et pièces mobiles

Essayé dans Studio le 27 décembre 2026, version normale ; l'améliorée a sa fiche. Module : `ServerStorage.Effets["58A-gyroscope"]`, identique à `modules/58A-gyroscope.luau` (27061 octets, somme <numero>).

## Pièces mobiles

Chaque liaison essayée a été tournée d'un quart de tour (la détente de 45°), en jeu. Aucun pivot faux, rien ne se détache.

| Pièce | Résultat |
|---|---|
| Anneau extérieur, anneau intérieur | tournent autour du trou noir ; l'intérieur tourne bien dans l'extérieur |
| Disque, débris, braises | restent dans leur plan |
| Matière du tube et de la bouche | reste dans le tube |
| Bagues de cuivre | tournent sur place |
| Détente | tenue par le haut ; un angle négatif autour de X la ramène vers la poignée |
| Aiguille droite, chaînette | tournent sur leur attache |
| Halo du trou noir et de la bouche | font face à la caméra, vus de droite, de gauche et du joueur |

Les griffes sont fixes, comme demandé.

## Repos

Prêt à rester allumé : lueur violette du trou noir et du tube, halo face au joueur. La fiche `FINI.md` demande ces lueurs et ce halo.
Corrigé : la lampe du trou noir était comptée deux fois (celle de l'import et la mienne), d'où des reflets violets trop forts. Le module se sert maintenant de celle de l'import et la rend comme avant à la fin.

## Tir : choisi avec toutes les idées

Selon `PLAN.md` (chef, 27/12/2026), l'utilisateur a choisi le tir **avec les sept idées**. Les options du module restent éteintes par défaut : c'est `Branchement.luau` qui les allume.

Rien ne part sans `effet:tirer()`. Anneau violet qui s'ouvre à la bouche, petit coeur noir, filets de lumière vers l'avant, lueurs plus fortes pendant 0,45 s.
Corrigé : l'éclair de départ était tout blanc et cachait la bouche. Il est plus petit et violet.

Idées en plus : `anneaux`, `disque`, `courant`, `bagues`, `detente`, `charge` (0,35 s de matière aspirée), `bille` (bille noire cerclée de violet). Les sept ont tourné ensemble sans erreur.

## Images pour l'utilisateur (`images/`)

1. `58A-tir-1-depart.jpg` : le départ.
2. `58A-tir-vue-joueur.jpg` : l'anneau, vu du joueur.
3. `58A-idee-bille-anneaux.jpg` : avec toutes les idées, bille comprise.

Autres : `58A-repos`, `58A-gauche-repos`, `58A-tir-2-onde`, `58A-idee-charge`, `58A-tenue-echelle-03`.

## Voyants rouges

Deux petites lampes rouges (`Lueur_Voyant_D` et `_G`, force 0,5, portée 1,1). Vues de près (`58A-voyant.jpg`) : les voyants luisent, le manomètre ne rougit que sur le bord. L'autre place prévue n'a pas été essayée, celle-ci tombe sur le voyant.

## Chiffres (refaits en jeu, sans Blender en marche)

| Cas | Images/s | Appels de dessin (pic) | Lampes | Émetteurs |
|---|---|---|---|---|
| Sans effet | 60 | 41 (41) | 1 | 0 |
| Repos | 60 | 41 (41) | 4 | 5 |
| Tir seul, toutes les 0,4 s | 60 | 44 (46) | 4 | 5 |
| Tir avec toutes les idées | 60 | 45 (48) | 4 | 5 |

Le compteur plafonne à 60. 17 particules par tir, 19 avec la charge. Chaque bille en vol ajoute 1 émetteur et 1 lampe.
## Non vérifié

- Quart de tour du ressort (il glisse) et des deux sphères noires. L'aiguille gauche a été tournée, mais elle est trop petite sur l'image pour juger.
- Téléphone, manette, plusieurs joueurs, zombies et terrain chargé.
- Le branchement dans `EssaiArme` : essayé en jeu par le chef, pas par moi.

## Brancher

Voir `BRANCHER.md` : le code est maintenant commun à toutes les armes. L'ordre compte : `ScaleTo`, réduction des lampes, `Parent`, puis création de l'effet.
