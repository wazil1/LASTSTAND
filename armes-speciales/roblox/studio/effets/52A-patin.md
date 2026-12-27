# 52A Patin : effets

Regardé en jeu le 27/12/2026. Images : `images/52A-patin-repos`, `-tir-1-sans-idees`, `-tir-2-avec-idees`, `-gauche-repos`.

- **Repos (allumé)** : éclairs dans les trois hublots, l'ampoule et la couronne. Aucun éclair sur le rail, à droite comme à gauche.
- **Tir sans idées** : trait bleu et lueur au bout.
- **Proposé, éteint par défaut** : `bobinesEnChaine` (les bobines s'allument l'une après l'autre), `hublotsEteints`, `pompe` (étincelle sur la pompe), `rechargement`.

| Cas | Images/s | Appels de dessin (pic) | Bandes | Lampes |
|---|---|---|---|---|
| Sans effet | 60 | 19 (19) | 0 | 0 |
| Repos | 60 | 227 (237) | 238 | 3 |
| Tir seul | 60 | 227 (245) | 238 | 3 |
| Tir avec idées | 60 | 220 (240) | 238 | 6 |
| Tir seul, `qualite = "basse"` | 60 | 104 (111) | 96 | 1 |

## Écarts

- Avec `bobinesEnChaine`, le trait part environ 0,2 s après le clic. C'est à sentir en jouant avant de choisir.
- Les bandes multiplient les appels de dessin par 12. Aucun effet sur ce PC ; pour un téléphone, prendre la qualité basse. Son aspect n'a pas été regardé.
- La pièce `Pompe` ne bouge pas : seule l'étincelle est faite.
- Pas regardé : le rechargement, la vue joueur, le tir vu de gauche.
