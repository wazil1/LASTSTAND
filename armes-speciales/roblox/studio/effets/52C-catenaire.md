# 52C Caténaire : effets

Regardé en jeu le 27/12/2026. Images : `images/52C-catenaire-repos`, `-tir-1-sans-idees`, `-tir-2-avec-idees`, `-gauche-repos`.

- **Repos (allumé)** : éclairs dans l'anneau et les fusibles, un arc entre les deux dynamos comme sur l'image validée. Aucun éclair sur les tôles, à droite comme à gauche.
- **Tir sans idées** : trait bleu brisé, anneau plus fort.
- **Proposé, éteint par défaut** : `dynamosEmballees`, `sauts` (l'éclair saute d'un ennemi à l'autre), `fusiblesEteints`, `rechargement`.

| Cas | Images/s | Appels de dessin (pic) | Bandes | Lampes |
|---|---|---|---|---|
| Sans effet | 60 | 37 (37) | 0 | 0 |
| Repos | 60 | 244 (248) | 304 | 3 |
| Tir seul | 60 | 245 (291) | 304 | 3 |
| Tir avec idées | 60 | 241 (285) | 432 | 3 |
| Tir seul, `qualite = "basse"` | 60 | 97 (109) | 84 | 1 |

## Écarts

- Avec `dynamosEmballees`, le trait part environ 0,12 s après le clic.
- C'est l'arme qui demande le plus d'appels de dessin. Aucun effet sur ce PC ; pour un téléphone, prendre la qualité basse. Son aspect n'a pas été regardé.
- Pas regardé : les sauts entre ennemis (ils existent, mais hors du cadre de mes images), le rechargement, la vue joueur.
