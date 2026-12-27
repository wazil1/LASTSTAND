# Patin (52A) : erreurs et difficultés rencontrées

> Écrit quand le dessin a été validé, avant le travail dans Roblox. Ce qui est dit « non mesuré » ou « pas converti » a pu être fait depuis : l'état actuel est dans `../../ETAT.md`.

La conversion Roblox n'a pas été testée ici : la première partie liste des risques vus dans le script, pas des essais.

## Pour l'agent Roblox

- **Côté gauche** : c'est celui que le joueur voit (+Y). Il manquait les balais de laiton, le câble rouge, les bornes des bobines et le tuyau de l'ampoule. Ajoutés après la validation, à la demande de l'utilisateur, par la fonction `cote_gauche` : pièces refaites à +Y, sans échelle négative.
- **Objets `coupe`** : cachés au rendu, ils percent les hublots par booléen. Appliquer les modificateurs du rail, puis les retirer.
- **Noms en double** : `lame` désigne les lames de la dynamo et celles de la crosse ; `ressort`, `virole` et `tige` servent à plusieurs pièces. Trier par position (voir `FINI.md`).
- **Couleurs liées à la position** : bras de la couronne bleuis selon X, rouille et usure. Cuire les textures avant de déplacer ou recentrer l'arme.
- **Lumière** : arcs, halos, vapeur et verre viennent du moteur de rendu de Blender, à refaire en effets.
- **Poids** : environ 738 objets, beaucoup de courbes. Nombre de triangles non mesuré.
- **Vues `gauche` et `joueur`** : scène en miroir, ne jamais exporter depuis ces vues.

## Erreurs sur le modèle

| Problème | Cause | Solution |
|---|---|---|
| Côté gauche jamais regardé avant la validation | toutes les vues montraient le côté droit | vues `gauche` et `joueur` reprises du Croc ; à faire dès la première partie |
| Rail d'acier qui ressemble à du bois | matière brossée à longues stries | matière `fonte` |
| Éclats blancs dans l'ampoule | les lampes se reflétaient dans le verre | rendre les lampes invisibles aux reflets et à la transmission |
| Tuyau qui traverse l'ampoule | tracé gardé après un changement de moteur | redessiner le tracé avec la pièce voisine |
| Poignée avant devenue trop courte | l'ampoule a pris sa place | nouvelle poignée sous les bobines : vérifier la place des mains à chaque changement |
| Lueurs bleues devenues blanches | émission trop forte | baisser la force (de 5 à environ 3) |
| Éclairs gravés en pointillés, cachés par du noir | la trace de brûlure dépassait plus que l'éclair ; trop de branches | trace presque à fleur, éclair au-dessus, moins de branches |
| Carrelage troué | trop de carreaux sautés au hasard et rangées non coupées aux bords | moins de trous, carreaux coupés aux limites |
| Câble rouge à gros pois | motif de tresse trop grand | fréquence de 7 à 17 |
| Lames de la crosse illisibles de loin | acier brossé qui reflète le fond sombre ; changer seulement sa teinte n'a pas suffi | matière claire et plus mate (`fonte`) |
| Pièce vedette cachée (aimant de la magnéto) | un gros pignon passait devant | pignon réduit et recentré |

## Difficultés de travail

- **Attente** : le rendu prenait 13 à 70 s, mais la commande 3 à 6 minutes à cause du verrou partagé. Grouper les variantes et les vues dans un seul lancement (`PATIN_ESSAI='camo:ABCD'`), puis vider la variable.
- **`OCCUPE` trois fois de suite** : jusqu'à 8 minutes d'attente à chaque fois. Relancer en arrière-plan avec quelques nouveaux essais.
- **Ne pas mélanger `hero` avec `gauche` ou `joueur`** : ces vues retournent toute la scène, il faut deux lancements.
- **Refaire seulement les lettres fautives** (`camo:AD`) et garder les autres images pour la planche.
- **« PAS A JOUR » avec des variantes** : normal, les fichiers portent une lettre en plus.
- **Dossier « finale » trop tôt** : une demande mal comprise a produit une fausse version finale. Renommée `v2-avant-crosse`.

## Avec l'utilisateur

- Réponses courtes, à lire de près : « valider larme » voulait dire valider la pompe et continuer. En cas de doute, ne pas déclarer l'arme finie.
- Il mélange souvent deux choix (bouche, moteur, pompe) : prévoir des parties faciles à combiner.
- « La foudre sans les éclairs » : il peut garder la matière et refuser l'effet. Séparer les deux dans le script.
