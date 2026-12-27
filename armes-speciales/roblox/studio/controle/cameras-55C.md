# Caméras de la Bonbonne, repère Vitrine (arme en 0, 100, 0)

Centre de l'arme dans Blender : (3,22941 ; -0,31574 ; -0,02252).

| Vue | Référence (`armes/55C-bonbonne/rendus/v20-finale/`) | Caméra | Point visé | Focale | Côté Vitrine |
|---|---|---|---|---|---|
| droite | `armeD.png` | 14.5560, 102.5769, -6.1262 | -0.0875, 99.8825, -0.2688 | 85.975 | droite |
| gauche | `dosD.png` | -13.4761, 105.1776, 6.8821 | 0.0668, 100.0067, 0.1107 | 86.50 | gauche |
| joueur | `joueurD.png` | -1.43574, 101.20252, 1.62941 | -1.17574, 100.02252, -4.77059 | 24 | joueur |

La vue gauche est recalculée depuis le .glb avec la règle `cadrer` de `pieces.py`. Le même calcul redonne la vue droite connue à 0,01 stud près.

Gros plans `d1` (gueule) et `d3` (bouteille) : focale 72, valeurs `DET` de `arme.py`, ligne 821.

## Lumières

Aucune lampe dans `Reglages-55C-bonbonne` (consigne du chef) : le module d'effets les pose au repos. Comparer avec `effet:repos()` allumé, voir `../effets/BRANCHER.md`.
