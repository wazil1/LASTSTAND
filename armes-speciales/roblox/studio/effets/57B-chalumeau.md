# 57B Chalumeau, base et améliorée : effets

Regardé en jeu le 27/12/2026. Même module pour les deux.
Images : `images/57B-chalumeau-repos`, `-tir-1-sans-idees`, `-tir-2-avec-idees`, `-joueur`, `-premier-tir`, `-aiguille-tournee` ; `images/57B-chalumeau-amelioree-repos`, `-tir-1-sans-idees`, `-tir-2-avec-idees`.

- **Repos** : aucun effet du module, seul le foyer orange du modèle luit.
- **Tir (déjà validé)** : dard bleu, spirale de feu, étincelles, volets. Sur la base, seul le feu est coloré.
- **Proposé, éteint par défaut** : `tourbillon` (la spirale tourne), `ouies`, `detente`.
- **Aiguille** : `Aiguille_Gauche` de l'améliorée tournée d'un quart de tour : elle tourne au centre, il n'y en a qu'une. On peut l'animer ; aucun module ne le fait.

| Cas (mêmes chiffres pour les deux) | Images/s | Appels de dessin (pic) | Bandes | Lampes | Émetteurs |
|---|---|---|---|---|---|
| Sans effet | 60 | 24 (24) | 0 | 0 | 0 |
| Repos | 60 | 24 (24) | 43 | 2 | 17 |
| Flamme continue, avec ou sans idées | 60 | 85 (86) | 43 | 2 | 17 |

La flamme finale a été remesurée sur l'améliorée, sans idées : 60 images/s, pic de 86 appels.

## Corrigé

- **Encoches de l'hélice** : disparues, les bandes se recouvrent et se fondent.
- **Premier tir** : une seconde après la création de l'effet, juste après le lancement, aucune plaque unie (`-premier-tir`, prise avant la baisse du feu).
- **Feu trop blanc** : baissé et comparé à `v14-finale/pE2.png`. Dard plus bleu, spirale lisible, moins de fumée.
- `largeurFlamme` 1,3 et 1,6 essayés : plis dans les virages de la spirale. Rester à 1.

## Écarts avec l'image validée

- Le dard reste plus blanc près de la bouche.
- Les langues sont plus fines que sur l'image, et deux points de la spirale sont un peu trop clairs.
- Le premier tir n'a été essayé que sur ce PC, où des images pouvaient déjà être en mémoire.
