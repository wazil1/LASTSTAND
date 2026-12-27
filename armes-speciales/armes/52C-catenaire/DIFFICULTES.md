# Caténaire (52C) : erreurs et difficultés rencontrées

> Écrit quand le dessin a été validé, avant le travail dans Roblox. Ce qui est dit « non mesuré » ou « pas converti » a pu être fait depuis : l'état actuel est dans `../../ETAT.md`.


## Pour l'agent Roblox

La conversion n'a pas été testée. À surveiller :

- **Copies du côté gauche** : 285 objets ont une échelle négative en Y (fonction `deux_cotes()`). Appliquer l'échelle et recalculer les normales.
- **Poids** : 694 objets, environ 420 000 triangles (mesurés). À simplifier fortement.
- **Textes** : ils font demi-tour à gauche au lieu d'être en miroir, donc ils se lisent des deux côtés. Ne pas refaire un côté par simple miroir.
- **Textures liées à la position** : cuire les matières avec l'arme à sa place d'origine.
- **Éclairs** : ce sont des courbes et des lampes, plus un halo bleu ajouté sur l'image après le rendu (`eclat()`). Ce halo n'existe pas dans le modèle : à refaire en effets Roblox.
- **Fusible arrière noir, de chaque côté** : il est grillé, c'est voulu.
- **Vues `gauche` et `joueur`** : la scène y est en miroir. Ne pas exporter depuis ces vues.
- **Mouvements et effets de tir** : proposés dans `armes/52C-catenaire/FINI.md`, pas validés par l'utilisateur.

## Erreurs sur le modèle

| Problème | Cause | Solution |
|---|---|---|
| Côté gauche presque vide (ni dynamos, ni fusibles, ni textes), vu seulement à la fin | toutes les vues montraient le côté droit | copie automatique de ce qui n'existe qu'à droite, et vues `gauche` et `joueur` |
| Halo de l'éclair de la bouche en double après cette copie | l'exclusion se faisait par nom et oubliait la gaine bleue | exclure par matière, pas par nom |
| Deux rangées de fusibles visibles sur le dessus au lieu d'une | effet de la copie des deux côtés | signalé à l'utilisateur, qui a validé l'arme ainsi |
| Vue du dos toute noire | la caméra passait derrière le mur du décor | retourner la scène devant le même éclairage, puis retourner l'image |
| Boule blanche dans un tube de verre | la lampe placée dedans se voit à travers le verre | sortir la lampe du verre |
| Tube lumineux plat et trop clair | lumière uniforme et trop forte | intensité baissée et irrégulière |
| Halo qui réapparaît sur le bord opposé de l'image | le calcul du flou fait le tour de l'image | ajouter une marge autour avant le calcul |
| Fissures lumineuses qui mangeaient toute l'arme | présentes partout, bois compris | les limiter à une zone ; l'utilisateur les a finalement refusées sur les tôles |
| Hausse qui flottait | pieds trop courts | pieds allongés |
| Cuir qui ressemble à de la terre craquelée, bois rayé | motifs trop grands, veines trop marquées | grain plus fin, veines moins fortes |
| Bleu émaillé qui tirait sur le violet | rouge trop haut dans la couleur, vernis trop fort | moins de rouge, moins de vernis |
| Marquage « 115 » | trop lié à COD | remplacé par « 750 V » |

## Difficultés de travail

- **Valeurs plafonnées à 1** : dans `atelier.py`, `g.op()` limite tous ses résultats entre 0 et 1. Pour une lumière plus forte, finir par `g.rampe(x, 0, 1, 0, force)`.
- **Noms de fichiers** : Windows ne distingue pas `bA.png` et `BA.png`, l'un écrasait l'autre. La vue de l'arme entière s'appelle maintenant `bAe`.
- **Noms de vues** : ici, une vue finie par `e` veut dire « arme entière ». `gauche` finit aussi par `e` : la tester en premier.
- **Attente du verrou** : souvent plusieurs minutes pour quelques secondes de rendu. `OCCUPE` n'est pas une erreur du modèle : relancer en boucle, en arrière-plan. Une tâche marquée « échouée » avait en fait tout rendu : lire le journal avant de conclure.
- **Plusieurs variantes en une seule attente** : `arme.py` accepte des vues comme `tA,tB,tC,tD` et refait la scène pour chaque version.
- **Remplacements de texte dans le script** : afficher « ABSENT » si le texte cherché n'existe pas.
- **Python** n'est pas installé sur ce PC en dehors de Blender : impossible de vérifier un script à part.
- **Mesurer les pièces** : la vue `releve` écrit la position de chaque pièce et le nombre de triangles, sans rendu, en 4 s. Utile pour écrire `FINI.md`.

## Avec l'utilisateur

- La première version a été refusée comme design, pas pour un détail : il voulait des références COD et un travail partie par partie.
- 4 choix en image par partie, en gros plan et sur l'arme entière, puis une seule question.
- Il combine souvent deux choix (« c et d ») : prévoir des parties faciles à mélanger.
- « C et D » peut vouloir dire la forme de l'un avec les couleurs de l'autre. Je l'ai mal compris pour l'habillage : j'avais fusionné les deux effets. Demander ce qu'il garde de chacun.
- Une fois la bouche choisie, il a pris le canon le plus sobre : garder une seule pièce vedette.
