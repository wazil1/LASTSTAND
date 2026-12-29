> Écrit avant le montage dans Studio. L'état actuel est dans `ETAT.md`, à la racine de `armes-speciales`.

# Effets givre et gravité

Le feu, c'était le Chalumeau : abandonné par l'auteur le 29/12/2026 et retiré du dépôt. Le nom de ce fichier n'a pas changé.

Trois ModuleScripts, côté client seulement : `54B-croc`, `54C-azote`, `58A-gyroscope`. Rien n'est envoyé sur Roblox et rien n'a été essayé dans Studio.

```lua
local effet = require(chemin["58A-gyroscope"]).creer(modele, { echelle = nil, densite = 1 })
effet:repos()     -- état de repos
effet:tirer()     -- un appel par tir
effet:arreter()
effet:detruire()  -- retire tout et remet les pièces en place
```

- **Échelle** : `echelle`, en studs par unité Blender. Sans valeur, elle est mesurée sur une pièce de l'arme.
- **Repère** : la pièce `Racine` de `Montage.luau`. Sans elle, la pièce de référence (Canons, Verre_Canon, Jante) ; il faut alors donner `correction` si l'import l'a tournée.
- **Images** : dans `textures/`, identifiants à mettre dans la table `TEXTURES` en haut de chaque module. Sans identifiant, l'effet marche avec des bandes unies et des particules fournies par Roblox.

## Fidèle ou interprété

| Arme | Repris des images et des recettes | Interprété |
|---|---|---|
| Croc | Place et teinte des lueurs bleues | Tout le tir : flash, souffle, éclats de glace, un canon après l'autre. **À valider** |
| Azote | Place et teinte des 3 lueurs | Tout le tir par les 3 buses. **À valider** |
| Gyroscope | Lueurs violettes, `Halo` et `Bouche_Halo` toujours face à la caméra | Tout le tir : éclair, onde, cœur noir, filets. **À valider** |

## Options proposées, pas validées (éteintes par défaut)

- **Croc** : `vapeur`, `tambour`, `volants`, `chiens`, `detentes`. Les bielles ne suivent pas encore les volants.
- **Azote** : `vapeur`, `munitions` (avec `effet:munitions(0 à 1)`), `mecanique`, `detente`. La course des pistons (0,05) est choisie, pas relevée.
- **Gyroscope** : `anneaux`, `disque`, `courant`, `bagues`, `detente`, `charge`, `bille` (avec `porteeBille`)

## Budget, sans option

| Arme | Émetteurs | Particules | Beams | Lumières |
|---|---|---|---|---|
| Croc | 12 | 26 par tir | 0 | 6 |
| Azote | 8 | 35 par tir | 0 | 3 |
| Gyroscope | 5 | 17 par tir | 0 | 4 |

`densite = 0.5` divise les particules par deux (mobile). Une seule connexion par arme, coupée quand rien ne bouge ; le Gyroscope garde la sienne au repos pour son halo.

## Contrôles faits hors de Studio

- Aucun analyseur Luau sur ce PC : syntaxe, noms inconnus et propriétés (comparées à la doc officielle) vérifiés par un petit contrôleur écrit pour l'occasion. **Les types de `--!strict` ne sont pas vérifiés.**
- Exécution dans un faux moteur, avec des pièces soudées, en Motor6D, ancrées, ou montées sur `Racine` avec des pièces tournées : après `detruire()`, pièces en place, aucun objet ni connexion oublié.
- L'aspect du tir des trois armes n'a pas été dessiné hors de Roblox.

## À vérifier dans Studio

1. Le script s'ouvre sans avertissement de type.
2. `Halo` et `Bouche_Halo` face à la caméra, sans tourner sur eux-mêmes.
