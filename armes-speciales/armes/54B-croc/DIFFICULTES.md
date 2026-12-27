# Croc : erreurs et difficultés rencontrées

> Écrit quand le dessin a été validé, avant le travail dans Roblox. Ce qui est dit « non mesuré » ou « pas converti » a pu être fait depuis : l'état actuel est dans `../../ETAT.md`.


## Pour l'agent Roblox

À surveiller, car je n'ai pas testé la conversion :

- **Copies du côté gauche** : elles ont une échelle négative en Y. Appliquer l'échelle et recalculer les normales, sinon des faces peuvent apparaître à l'envers.
- **Textures liées à la position** : givre, rouille et usure dépendent de la position des pièces dans la scène. Cuire les textures avant de déplacer, tourner ou recentrer l'arme.
- **Glace** : transparence, nuage et lumière intérieure sont calculés par le moteur de rendu de Blender. Il faudra les refaire autrement dans Roblox, en gardant la main lisible des deux côtés.
- **Plaques gravées** : ne pas fabriquer un côté par simple miroir, le texte serait inversé.
- **Géométrie** : environ 690 objets, avec biseaux, courbes, remaillages et un perçage booléen. Nombre de triangles non mesuré.
- **Vues `gauche` et `joueur`** : la scène y est en miroir. Ne pas exporter le modèle depuis ces vues.
- **Mouvements et effets de tir** : seulement proposés dans `armes/54B-croc/FINI.md`, pas validés par l'utilisateur.

## Erreurs sur le modèle

| Problème | Cause | Solution |
|---|---|---|
| Côté gauche presque vide, vu seulement à la fin | toutes les vues montraient le côté droit | rendre aussi la gauche et la vue du joueur dès le début  |
| Pièce vedette (la main) invisible pour le joueur | elle ne regardait que vers la droite | une main contre chaque vitre |
| Tirets clairs dans les canons | deux surfaces exactement au même rayon (0,150) | les écarter (perçage à 0,166) |
| Croc placé devant les canons | choix de forme, refusé par l'utilisateur | croc fendu en deux branches ; vérifier la vue de face |
| Pièces qui flottent (hausse, anneau, lanière) | détails posés sans support | leur donner un pied, ou les enlever |
| Glace qui ressemble à un aquarium | trop lisse et trop transparente | bords givrés, relief plus fort, fêlures qui s'estompent |
| Fêlures bleues qui ressemblent à des éclairs | veines trop épaisses, trop lumineuses et trop tordues | plus fines, plus droites, moins fortes ; l'effet restait un peu électrique |
| Métal martelé qui ressemble à du camouflage | facettes trop grandes, relief trop fort | facettes plus petites, relief plus doux |
| Bois rayé comme un zèbre | trop d'écart entre veines claires et sombres | contraste réduit dans `noyer` |
| Os et formes rondes trop « dessin animé » | sphères trop régulières | formes irrégulières, couleur plus sale |

## Difficultés de travail

- **Attente du verrou** : le rendu prend 10 à 90 s, mais l'attente a souvent duré plusieurs minutes. `OCCUPE`, code 2, veut dire « relancer plus tard » : ce n'est pas une erreur du modèle.
- **Une seule attente pour 4 variantes** : variables `PARTIE` et `VARIANTES` (fin de `arme.py` et de `rendre.ps1`). Les vider ensuite.
- **Lancer les rendus en arrière-plan**, et essayer d'abord en petit format.
- **Remplacements de texte dans les scripts** : un texte introuvable ne change rien et ne prévient pas. Faire afficher un message « ABSENT », et le lire avant de regarder l'image.
- **`-Vues`** : écrire `d2,d3` sans guillemets. Avec des guillemets, un faux « PAS A JOUR » apparaît.
- **Avertissement `HIPEW initialization failed`** : sans effet, le rendu est bon si la ligne `ARME ... ok` suit.
- **Regarder chaque image avant de la montrer** : la plupart des défauts ci-dessus ne donnaient aucun message d'erreur.

## Avec l'utilisateur

- 4 choix en image par partie, avec l'arme complète en petit dans le coin, puis une seule question.
- Il mélange volontiers deux choix (« c et b ») : prévoir des parties faciles à combiner.
