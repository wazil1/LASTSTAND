> Écrit avant le montage dans Studio. L'état actuel est dans `ETAT.md`, à la racine de `armes-speciales`.

# Effets givre, feu et gravité

Quatre ModuleScripts, côté client seulement : `54B-croc`, `54C-azote`, `57B-chalumeau`, `58A-gyroscope`. Rien n'est envoyé sur Roblox et rien n'a été essayé dans Studio.

```lua
local effet = require(chemin["57B-chalumeau"]).creer(modele, { echelle = nil, densite = 1 })
effet:repos()     -- état de repos
effet:tirer()     -- Chalumeau : continu ; les trois autres : un appel par tir
effet:arreter()
effet:detruire()  -- retire tout et remet les pièces en place
```

- **Échelle** : `echelle`, en studs par unité Blender. Sans valeur, elle est mesurée sur une pièce de l'arme.
- **Repère** : la pièce `Racine` de `Montage.luau`. Sans elle, la pièce de référence (Canons, Verre_Canon, Coque, Jante) ; il faut alors donner `correction` si l'import l'a tournée.
- **Images** : dans `textures/`, identifiants à mettre dans la table `TEXTURES` en haut de chaque module. Sans identifiant, l'effet marche avec des bandes unies et des particules fournies par Roblox.

## Fidèle ou interprété

| Arme | Repris des images et des recettes | Interprété |
|---|---|---|
| Chalumeau | Dard blanc bleuté, halo bleu, 3 langues (1,3 tour sur 4,9 unités), bleu puis orange, étincelles, 2 lumières ; 15 volets ouverts de 7,5°, soit 0,106 d'écart (0,105 dans le modèle) | Mouvement : défilement, léger tremblement (`vacillement`), ouverture en 0,12 s, fermeture en 0,35 s |
| Croc | Place et teinte des lueurs bleues | Tout le tir : flash, souffle, éclats de glace, un canon après l'autre. **À valider** |
| Azote | Place et teinte des 3 lueurs | Tout le tir par les 3 buses. **À valider** |
| Gyroscope | Lueurs violettes, `Halo` et `Bouche_Halo` toujours face à la caméra | Tout le tir : éclair, onde, cœur noir, filets. **À valider** |

## Options proposées, pas validées (éteintes par défaut)

- **Chalumeau** : `tourbillon` (les langues tournent), `ouies` (elles brillent plus), `detente`
- **Croc** : `vapeur`, `tambour`, `volants`, `chiens`, `detentes`. Les bielles ne suivent pas encore les volants.
- **Azote** : `vapeur`, `munitions` (avec `effet:munitions(0 à 1)`), `mecanique`, `detente`. La course des pistons (0,05) est choisie, pas relevée.
- **Gyroscope** : `anneaux`, `disque`, `courant`, `bagues`, `detente`, `charge`, `bille` (avec `porteeBille`)

`leger = true` (Chalumeau) est une version réduite pour les armes des autres joueurs. Ce n'est pas une idée à valider.

## Budget, sans option

| Arme | Émetteurs | Particules | Beams | Lumières |
|---|---|---|---|---|
| Chalumeau | 17 | 408/s, environ 124 à la fois | 43 | 2 |
| Chalumeau `leger` | 5 | 156/s, environ 47 à la fois | 16 | 2 |
| Croc | 12 | 26 par tir | 0 | 6 |
| Azote | 8 | 35 par tir | 0 | 3 |
| Gyroscope | 5 | 17 par tir | 0 | 4 |

`densite = 0.5` divise les particules par deux (mobile). Une seule connexion par arme, coupée quand rien ne bouge ; le Gyroscope garde la sienne au repos pour son halo.

## Contrôles faits hors de Studio

- Aucun analyseur Luau sur ce PC : syntaxe, noms inconnus et propriétés (comparées à la doc officielle) vérifiés par un petit contrôleur écrit pour l'occasion. **Les types de `--!strict` ne sont pas vérifiés.**
- Exécution dans un faux moteur, avec des pièces soudées, en Motor6D, ancrées, ou montées sur `Racine` avec des pièces tournées : après `detruire()`, pièces en place, aucun objet ni connexion oublié.
- Flamme comparée à `pE2` sur un aperçu dessiné hors de Roblox : forme, place et teintes proches. L'aspect du tir des trois autres armes n'a pas été dessiné.

## À vérifier dans Studio

1. Le script s'ouvre sans avertissement de type.
2. Intensité de la flamme avec l'éclairage du jeu : trop blanche, baisser `Brightness` des bandes.
3. Flamme vue par le joueur : dans l'axe, les bandes se voient par le bout ; `Grains_Dard` doit remplir le centre.
4. Raccords entre les bandes d'une langue, et volets dans le bon sens.
5. `Halo` et `Bouche_Halo` face à la caméra, sans tourner sur eux-mêmes.
6. Images par seconde avec plusieurs Chalumeaux, sur mobile aussi.
