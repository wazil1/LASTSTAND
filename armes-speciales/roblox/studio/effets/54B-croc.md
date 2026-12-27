# 54B Croc : effets

Regardé en jeu le 27/12/2026. Images : `images/54B-croc-repos`, `-tir-1-sans-idees`, `-tir-2-avec-idees`, `-aiguille-tournee`.

- **Repos (allumé)** : lampes froides du tambour et des canons. Le croc avant est fixe, rien devant les canons.
- **Tir sans idées** : nuage de givre et éclats de glace.
- **Proposé, éteint par défaut** : `vapeur`, `tambour`, `volants`, `chiens`, `detentes`.
- **Aiguille du manomètre** : tournée d'un quart de tour, elle tourne au centre et il n'y en a qu'une. On peut l'animer ; aucun module ne le fait aujourd'hui.

| Cas | Images/s | Appels de dessin (pic) | Lampes | Émetteurs |
|---|---|---|---|---|
| Sans effet | 60 | 28 (28) | 0 | 0 |
| Repos | 60 | 28 (28) | 6 | 12 |
| Tir seul, toutes les 0,4 s | 60 | 34 (37) | 6 | 12 |
| Tir avec idées | 60 | 36 (39) | 6 | 12 |

26 particules par tir.

## Écarts

- En vue joueur, le nuage est presque blanc pendant un instant.
- Sous la lumière de la vitrine, le cadran est très clair, presque brûlé.
- Les bielles ne suivent pas les volants.
- Avec les idées, un chien levé et un chien baissé se voient. Le tambour et les volants n'ont pas été suivis image par image.
