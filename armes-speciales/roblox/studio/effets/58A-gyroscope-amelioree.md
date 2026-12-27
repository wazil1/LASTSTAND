# 58A Gyroscope amélioré : effets

Regardé en jeu le 27/12/2026. Même module que la base, réglages propres dans `Branchement.luau`.
Images : `images/58A-gyroscope-amelioree-repos`, `-tir-1-sans-idees`, `-tir-2-avec-idees`, `-joueur`.

- **Repos (allumé)** : trou noir, tube, deux voyants rouges.
- **Tir sans idées** : anneau violet et filets de lumière.
- **Proposé, éteint par défaut** : les sept idées de la base (`anneaux`, `disque`, `courant`, `bagues`, `detente`, `charge`, `bille`). L'utilisateur les a choisies pour la base seulement.

| Cas | Images/s | Appels de dessin (pic) | Lampes | Émetteurs |
|---|---|---|---|---|
| Sans effet | 60 | 41 (41) | 0 | 0 |
| Repos | 60 | 41 (41) | 6 | 5 |
| Tir seul, toutes les 0,4 s | 60 | 45 (46) | 6 | 5 |
| Tir avec idées | 60 | 45 (48) | 6 | 5 |

17 particules par tir, 19 avec la charge.

## Corrigé : le rose en vue joueur

Il ne venait presque pas de `Lueur_Tube` : la régler à 0, 0,4 ou 1,2 ne change rien de visible. Il vient des deux lampes `Lueur_Trou_D` et `_G`, violettes sur du laiton. Nouveau réglage `forceLampesTrou`, à 0,6 pour cette arme au lieu de 1,6.

## Écarts

- Il reste un peu de rose sur la bague et le tube : le couper tout à fait éteint aussi les reflets violets des anneaux.
- Avec `charge`, la bille part environ 0,35 s après le clic.
- Avec les idées, l'éclair du départ est presque blanc pendant un instant.
