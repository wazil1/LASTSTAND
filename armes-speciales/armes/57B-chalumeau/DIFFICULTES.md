# Chalumeau (57B, feu) : erreurs et difficultés rencontrées

> Écrit quand le dessin a été validé, avant le travail dans Roblox. Ce qui est dit « non mesuré » ou « pas converti » a pu être fait depuis : l'état actuel est dans `../../ETAT.md`.


État au 26/12/2026 : arme validée en entier par l'utilisateur, fiche dans `armes/57B-chalumeau/FINI.md`. Le ventilateur du flanc, refusé, est remplacé par une trappe vissée (choix de l'utilisateur).

## Pour l'agent Roblox

La conversion n'a pas été testée. À surveiller :

- **Coque très lourde** : environ 1,1 million de points pour la coque seule (`fondre` dans `monobloc.py`). Il faudra une version légère et une cuisson du relief.
- **Couleurs liées à la position** : la trempe (dégradé gris, paille, pourpre, bleu), les joints de tôle, la bouche qui rougeoie et le feu intérieur dépendent de la position dans la scène. Cuire avant de déplacer, tourner ou recentrer l'arme.
- **Joints de tôle dessinés dans la matière**, pas creusés dans la forme : ils disparaissent si on exporte la forme seule.
- **Second flanc en miroir** : échelle négative en Y. Appliquer l'échelle et recalculer les normales. Le « 57 » est posé à part de chaque côté pour ne pas être inversé.
- **Flamme** : ce sont des volumes de Blender. Elle sera à refaire avec les effets de Roblox ; les images servent de modèle.
- **Volets de la bouche** : l'ouverture est calculée en reconstruisant la bouche (`oA(ouvert=1)`), il n'y a pas d'animation ni d'axe de rotation prêt.

## Erreurs sur le modèle

| Problème | Cause | Solution |
|---|---|---|
| Bord des trous en escalier | maillage régulier aligné sur les bords droits | second remaillage sur une grille de biais, puis lissage |
| Bord des trous qui ondule encore, vu seulement en grand | maillage trop gros (0,0135) | maillage plus fin (0,0085) et plus de lissage (95 passages au lieu de 30) |
| Manomètre coupé par la coque | posé droit sur une surface courbe | l'orienter selon la surface |
| Intérieur de la bouche caché | `tour()` ferme les deux bouts | utiliser une paroi mince ouverte (`chemise()`) |
| Flamme floue et rose saumon | lumière rouge trop forte, éclaircie par le réglage des couleurs du rendu | moins de force, plus de vert dans l'orange, plus de contraste |
| Camouflage qui mange la forme de l'arme | fissures et veines trop larges et trop nombreuses | les affiner, laisser des zones calmes |
| Acier poli presque noir | métal trop lisse qui reflète un décor sombre | métal un peu moins lisse et plus clair |
| Coin noir sur les vues de tir | décor trop petit | décor agrandi |
| Ventilateur « trop cartoon » (mots de l'utilisateur) | pales épaisses et peu nombreuses, cône pointu, orange vif derrière (mon analyse) | remplacé par une trappe vissée à ras de la coque |
| Pales du nouveau compresseur invisibles (essai non retenu) | métal sombre au fond d'un trou profond | pales plus claires, moins lisses et plus proches du bord |
| Vitre du hublot laiteuse (essai non retenu) | reflets des lampes sur le verre | verre sans vernis et moins réfléchissant |

## Difficultés de travail

- **`OCCUPE` au bout de 8 minutes** : une autre arme rendait. La planche se fabrique quand même, avec des cases vides : vérifier la date des images. Relancer dans une boucle qui s'arrête dès que ce n'est plus `OCCUPE`. Le code 2 du premier essai peut rester affiché même si le suivant a réussi : regarder les lignes `ARME ... ok`.
- **Remplacements de texte** : afficher « PAS TROUVE » quand le texte n'existe pas, sinon l'échec passe inaperçu.
- **PowerShell 5.1** : dans un tableau `@(…)`, la virgule passe avant le `+` ; mettre chaque assemblage de texte entre parenthèses.
- **Python** : `import *` ne prend pas les noms qui commencent par `_` ; les importer un par un.
- **Une erreur dans une variante arrêtait les 4** : `arme.py` attrape maintenant l'erreur de chaque variante.
- **Recherche d'images** : sur Wikimedia Commons, des mots simples marchent mieux que des phrases.

## Avec l'utilisateur

- Les premiers réacteurs assemblés et colorés ont été refusés : il voulait une seule forme ronde, tout encastré, en métal gris lisse.
- Les premières bouches (pétales, brûleur, mâchoire, fleur) n'ont pas été choisies : il a demandé de partir d'un vrai moteur de fusée ou d'avion de chasse.
- Un détail accepté en petit peut être refusé en grand : le ventilateur n'a gêné qu'au moment de juger l'arme entière. Montrer les pièces importantes de près assez tôt.
- Il mélange volontiers deux choix (B + D, A + C, C + D).
