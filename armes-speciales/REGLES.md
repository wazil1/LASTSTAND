# Règles du projet

Ces règles viennent des décisions de l'auteur du projet et des erreurs déjà faites. Elles valent pour toute personne ou IA qui reprend le travail.

## Direction artistique

- Des armes **méchantes, réalistes et détaillées**, dans l'esprit des armes spéciales de Call of Duty Zombies (armes spéciales, camouflages spéciaux), sans copier un modèle existant.
- Chaque arme est faite de vraies pièces détournées : rail de métro, dynamos, fusibles, groupe froid, bouteille d'acide, réacteur.
- **Une seule grosse pièce vedette par arme.** Le reste reste sobre et petit. Deux grosses pièces côte à côte se font concurrence ; penser à l'option « rien ».
- Pas de pièce qui flotte : chaque détail a un pied ou un support.
- Pas de marquage trop lié à COD : « 115 » a été remplacé par « 750 V ».
- Le joueur voit surtout le **côté gauche** : il doit être aussi détaillé que le droit, et la pièce vedette doit y être lisible.

## Méthode de dessin demandée par l'auteur

1. Découper l'arme partie par partie.
2. Pour chaque partie, chercher des références (armes COD, vraies pièces d'atelier ou de métro) et en tirer un principe, sans copier.
3. Montrer **4 choix vraiment différents en image**, en gros plan et sur l'arme entière, puis poser une seule question.
4. Attendre la réponse avant la partie suivante. L'auteur mélange souvent deux choix (« a et c ») : demander ce qu'il garde de chacun.
5. Montrer les deux côtés et la vue du joueur **avant** de demander la validation finale.
6. Garder une copie de `arme.py` à chaque étape : il peut changer de direction.

## Décisions de l'auteur, arme par arme

| Arme | À respecter |
|---|---|
| 52A Patin | Le rail reste en acier noirci, **sans aucun éclair dessus**. Les éclairs sont seulement derrière les hublots, aux balais, dans l'ampoule, à l'archet et à la couronne |
| 52C Caténaire | **Ni éclairs ni fissures lumineuses sur les tôles.** Le premier fusible de chaque côté est grillé (noir) : c'est voulu |
| 54B Croc | Le croc avant est fixe, une branche de chaque côté, **rien devant les canons**. Les mains gelées du tambour doivent être lisibles des deux côtés |
| 54C Azote | La poignée avant est fixe et penche, le bas vers le tireur. Peu de cristaux |
| 55C Bonbonne | C'est une **sarbacane** : ni poignée, ni détente, ni crosse. La vipère de la bouteille doit rester lisible en vue joueur. La gueule de vipère est la vedette |
| 57B Chalumeau | Une seule forme ronde, tout encastré. Version de base : métal gris, **seul le feu est coloré**. Une trappe vissée remplace le ventilateur refusé |
| 58A Gyroscope | Arme de poing à **une main** : ni crosse, ni prise avant. Les griffes sont d'un seul tenant avec les barres de la roue et **ne tournent pas**. La roue et son trou noir sont la vedette |

Les textes gravés (« 750 V », « 57 », « AZOTE », « HALLES N°3 », « DANGER DE MORT ») se lisent à l'endroit des deux côtés : ne jamais fabriquer un côté par simple miroir.

## Repères et échelle

| | Blender | Roblox |
|---|---|---|
| Bouche de l'arme | vers **+X** | vers **-Z** |
| Haut | **+Z** | **+Y** |
| Côté droit | **-Y** | **+X** |
| Côté gauche (vu par le joueur) | **+Y** | **-X** |
| Échelle | une arme fait environ 6 à 9 unités | 1 unité Blender = 1 stud |

- Passage Blender vers Roblox : X = -y, Y = z, Z = -x, par rapport au centre de l'arme.
- Dans Roblox, une pièce invisible `Racine` est au centre de l'arme. Elle porte les points d'attache (`Bouche`, `MainDroite`, `MainGauche`, etc.).
- Les vues `gauche` et `joueur` de la plupart des armes sont rendues dans une scène en miroir, puis l'image est retournée. Ne jamais y prendre de positions, ne jamais exporter depuis elles. Seule la Bonbonne utilise de vraies caméras.
- Les matières dépendent de la position dans la scène (rouille, givre, fissures) : cuire les textures avec l'arme à sa place d'origine.

## Limites de Roblox (documentation lue le 26/12/2026)

| Sujet | Règle |
|---|---|
| Triangles | 20 000 au plus par maillage ; viser 30 000 pour l'arme en main |
| Géométrie | formes fermées, sans épaisseur nulle |
| Matière | une seule par maillage, un seul jeu d'UV entre 0 et 1 |
| Images | 1024 pixels au plus pour ces matières ; normale OpenGL ; rugosité, métal et lumière en gris |
| Lumière | masque gris + une seule teinte par pièce ; Roblox multiplie la lumière par la couleur en dessous |
| Verre, glace, liquide | pas de réfraction : couleur et transparence sont peintes |
| Envoi par Open Cloud | 20 Mo au plus par fichier : forme et images sont envoyées séparément |
| Image envoyée | ne se remplace jamais ; une image changée est un nouvel envoi |

## Règles de travail

- **Ne plus changer `arme.py` d'une arme finie** sans raison : la conversion numérote les pièces dans l'ordre de création. Si le script change, il faut refaire toute la conversion de cette arme.
- **Un seul Blender lourd à la fois** : `rendre.ps1` et `roblox/outils/lancer.ps1` prennent le verrou `laststand-rendu`. `OCCUPE` veut dire « relancer plus tard », ce n'est pas une erreur.
- **Regarder chaque image** avant de la montrer, de près et de loin.
- **Rien sur Roblox sans l'accord du propriétaire du compte**, en disant quoi et combien. Voir `roblox/ACCES-ROBLOX.md`.
- **Ne jamais déclarer une idée « validée »** si l'auteur ne l'a pas vue en image. Noter les propositions comme telles.
