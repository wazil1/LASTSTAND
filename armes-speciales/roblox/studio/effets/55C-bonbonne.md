# 55C Bonbonne : effets

Regardé en jeu le 27/12/2026. Images : `images/55C-bonbonne-repos`, `-tir-1-sans-idees`, `-tir-2-avec-idees`, `-impact`, `-flaque`.

- **Repos (allumé)** : lueur verte dans la gueule.
- **Tir sans idées** : la gueule brille un peu, rien d'autre. **On ne voit pas que l'arme tire.**
- **Proposé, éteint par défaut** : `pulsation`, `gouttes`, `souffle`, `fleches`, `chargeur`, `brume`, `vol` (la fléchette), `eclats`, `flaque`, `machoire`.
- **Mon avis** : au moins `brume`, `vol` et `eclats`, sinon le tir est invisible. À l'utilisateur de choisir.

| Cas | Images/s | Appels de dessin (pic) | Lampes | Émetteurs |
|---|---|---|---|---|
| Sans effet | 60 | 30 (30) | 0 | 0 |
| Repos | 60 | 30 (30) | 1 | 0 |
| Tir seul, toutes les 0,5 s | 60 | 30 (30) | 1 | 0 |
| Tir avec idées | 60 | 29 (33) | 4 | 13 |

## Corrigé

- **Ombre de `Lueur_Gueule`** : allumée. Coût mesuré deux fois avec et sans : 60 images/s dans les deux cas, carte graphique 3,03 et 2,87 ms avec, 2,92 et 3,01 ms sans. Aucune différence mesurable.
- **Gouttes** : leur image est une bille. Elles sont maintenant étirées dans le sens du vol.

## Écarts

- Dans mes vues, le tube derrière le chargeur n'était vert vif ni avec ni sans l'ombre : je n'ai pas reproduit le défaut vu en mode édition. L'ombre reste allumée, elle ne coûte rien.
- La flaque est faite de cinq disques plats : elle ressemble à une découpe, pas à un liquide. Il faudrait une image de flaque, non envoyée (hors de ma liste).
- Avec `souffle`, la fléchette part 0,1 s après le clic.
- Pas regardé : la mâchoire et le chargeur image par image, la recharge.
