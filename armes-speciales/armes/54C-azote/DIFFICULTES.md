# Azote (54C) : erreurs et difficultés rencontrées

> Écrit quand le dessin a été validé, avant le travail dans Roblox. Ce qui est dit « non mesuré » ou « pas converti » a pu être fait depuis : l'état actuel est dans `../../ETAT.md`.

État au 2026-12-26 : arme validée, voir `armes/54C-azote/FINI.md`. Le côté gauche du corps a été complété ensuite (corps `F`), au choix de l'utilisateur.

## Pour l'agent Roblox

Lu dans `armes/54C-azote/arme.py` ; la conversion n'a pas été testée.

- **Neige et givre liés à la scène** : le camo Blizzard dépend de la position des pièces et de leur face tournée vers le haut. Cuire les textures avant de déplacer, tourner ou recentrer l'arme.
- **Camo ajouté à la fin** : `camo()` pose une couche par-dessus les matières finies. Cuire le résultat complet, pas seulement la couleur de base, sinon la neige disparaît.
- **Verre, glace et azote liquide** : transparence et lumière viennent du moteur de rendu de Blender. À refaire autrement dans Roblox.
- **Corde** : trois torons enroulés, en courbes. À simplifier avec une texture.
- **Géométrie** : 355 objets (les copies à gauche du corps ont une échelle négative en Y, donc appliquer l'échelle et recalculer les normales). Nombre de triangles non mesuré.
- **Plaque « AZOTE »** : ne pas la copier par simple miroir, le texte serait inversé.
- **Vues `gauche` et `joueur`** : la scène y est en miroir. Exporter depuis `hero`.
- **Mouvements et effets de tir** : rien n'a été décidé avec l'utilisateur.

## Erreurs sur le modèle

| Problème | Cause | Solution |
|---|---|---|
| Côté gauche du corps vide (plaque noire), vu seulement après la validation | toutes les vues montraient le côté droit | rendre `gauche` et `joueur` dès le choix du corps ; corps `F`, avec les pièces des deux côtés et les plaques tournées, pas en miroir |
| Bois de la crosse et de la poignée rayé, surtout à gauche | veines trop contrastées dans le noyer d'origine | pas corrigé ; `bois_doux` conviendrait |
| Neige qui ressemble à de la cire | manchon trop lisse | relief en aiguilles, fait avec du bruit |
| Cristaux qui semblent collés | posés un par un, sans base commune | grappes qui sortent de la neige, et beaucoup moins de cristaux (demande de l'utilisateur) |
| Gros cristal qui flotte sur les spires | base hors de la neige, trop penché | base enfoncée dans la neige, moins penché |
| Corde qui ressemble à du léopard | simple texture sur un tube | vrais torons (`cordage`) et matière `chanvre` |
| Bois rayé sur un essai de poignée | veines trop contrastées | matière `bois_doux` |
| Camos trop blancs sur le corps | bords givrés trop larges, seuil de neige trop bas | bords plus fins, seuil plus haut |
| Fissures bleues devenues blanches | lumière trop claire | lumière plus bleue |
| Corde cachée par la neige | même réglage de neige que le métal | réglage à part pour le chanvre |

## Difficultés de travail

- **Remplacements de texte dans le script** : un texte introuvable ne change rien. Afficher « ABSENT » et le lire avant de regarder l'image.
- **Import perdu** en réécrivant l'en-tête de `arme.py` : relire les imports après ce genre de changement.
- **Temps de rendu** : 12 à 33 s par vue, plus l'attente du verrou. `OCCUPE` est arrivé deux fois de suite, après 8 minutes d'attente chacune : lancer en arrière-plan, avec reprise automatique.
- **Avertissement `HIPEW`** : sans effet si la ligne `ARME 54C ... ok` suit.

## Avec l'utilisateur

- **Sens de la poignée avant** : refaite trois fois (horizontale, penchée vers la bouche, puis vers le tireur). « Inclinée » ne dit pas de quel côté : montrer les deux sens dès le début.
- **Changement d'avis sur les réservoirs** (Ampoule, puis Crosse) : garder toutes les variantes dans le script permet de changer une lettre au lieu de refaire la pièce.
- **Mélanges** (« A et B », « 1 et 3 ») : prévoir des pièces faciles à combiner.
