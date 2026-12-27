> Écrit avant le montage dans Studio. L'état actuel est dans `ETAT.md`, à la racine de `armes-speciales`.

# Effets électriques : 52A Patin et 52C Caténaire

État au 26/12/2026 : écrit et essayé en local, **jamais vu dans Studio**. Rien n'a été envoyé sur Roblox.

## Utilisation (LocalScript)

`Arc`, `52A-patin` et `52C-catenaire` sont trois ModuleScripts rangés dans le même dossier.

```lua
local Patin = require(dossier["52A-patin"])
local effet = Patin.creer(modele, { cotes = "gauche" }) -- arme au repos, pièces nommées comme dans recette.py
effet:tirer(pointTouche) -- sans point : tout droit
effet:repos()            -- état des images validées
effet:eteindre()         -- arme rangée
effet:detruire()         -- se fait aussi seul si le modèle est détruit
```

| Option | Rôle |
|---|---|
| `echelle` | studs par unité Blender ; mesurée seule sur le modèle si absente |
| `repere` | centre de l'arme ; sinon la pièce `Racine` de `Montage.luau`, sinon la grande pièce fixe |
| `cotes` | `"deux"`, `"gauche"` (suffit en première personne), `"droite"` |
| `qualite` | `"haute"`, ou `"basse"` pour les armes des autres joueurs et les téléphones |
| `portee`, `largeurTir`, `parentTir` | réglages du tir |
| `manuel` | pas de connexion : appeler soi-même `effet:avancer(dt)` |
| `animations` | idées pas validées, voir plus bas |

## Fidèle aux armes validées

- Départs et arrivées de chaque arc : repris de `arme.py`, contrôlés en les posant sur les images validées.
- Méthode de tracé, grosseur des traits et bleus : ceux de `arme.py`, convertis en couleurs d'écran.
- Patin : 3 hublots, balais, ampoule, archet, couronne. **Aucun éclair sur le rail**, seulement derrière les hublots.
- Caténaire : fusibles, dynamos, bouche, rien d'autre. **Rien sur les tôles** ; le premier fusible de chaque côté reste grillé.
- Au repos : aucune particule.

## Interprété

- Le mouvement : les images sont fixes, ici chaque arc se redessine 6 à 25 fois par seconde. Les petits arcs du Patin et des dynamos sautent parfois un dessin.
- Moins de cassures et de petites branches que dans Blender ; les branches du Patin n'ont pas de gaine.
- 3 lampes par arme au lieu d'une vingtaine ou trentaine ; leur force est à régler à l'œil.
- Le tir : un trait de 0,2 s avec un flash bleu. Patin presque droit ; Caténaire plus brisé, l'électrode touche aussi les griffes de gauche.
- Les plasmas, la vapeur et les fonds bleus sont des pièces de l'arme : ces modules n'y touchent pas.

## Idées pas encore validées (toutes éteintes)

| Arme | Option | Effet |
|---|---|---|
| Patin | `bobinesEnChaine` | les 3 bobines s'allument avant le tir, qui part 0,21 s plus tard |
| Patin | `hublotsEteints` | hublots éteints après le tir, rallumés par `effet:pomper()` |
| Patin | `pompe` | `effet:pomper()` : gerbe d'étincelles de l'archet |
| Patin | `rechargement` | `effet:recharger()` : la dynamo crache plus fort |
| Caténaire | `dynamosEmballees` | l'arc des dynamos s'épaissit, tir 0,12 s plus tard |
| Caténaire | `sauts` | `effet:tirer(cible, suivants)` : jusqu'à 4 sauts entre ennemis |
| Caténaire | `fusiblesEteints` | `effet:munitions(fraction)` éteint les fusibles un à un |
| Caténaire | `rechargement` | `effet:recharger()` : étincelles, fusibles rallumés |

`tirer` rend le délai avant le départ. Aucun module ne bouge les pièces : c'est le rôle des Motor6D de `Montage.luau`.

## Budget mesuré

| | Beams créés | au plus au repos | lumières | particules |
|---|---|---|---|---|
| Patin haute, deux côtés / gauche | 238 / 193 | 218 / 173 | 3 | 1 par tir |
| Patin basse, deux côtés / gauche | 96 / 75 | 90 / 69 | 1 | 1 par tir |
| Caténaire haute, deux côtés / gauche | 304 / 230 | 240 / 166 | 3 / 2 | 1 par tir |
| Caténaire basse, deux côtés / gauche | 84 / 62 | 68 / 46 | 1 | 1 par tir |

Une seule connexion par arme. Environ 5 000 écritures de propriétés par seconde en haute qualité, deux côtés.

## Images (facultatives, pas envoyées)

- `textures/elec_gaine.png` : bord doux et halo autour des arcs. Sans elle, la gaine est une bande bleue transparente à bord net.
- `textures/elec_etincelle.png` : étincelles des idées non validées. Sans elle, l'étoile livrée avec Roblox.

Les identifiants se remplissent dans la table `TEXTURES`, en tête de chaque module.

## À vérifier dans Studio

1. Analyse stricte des types : seule la syntaxe a été contrôlée ici.
2. Arcs dans le verre des fusibles et dans la vapeur de l'ampoule : visibles, sans passer devant les brides ni la cage (`avance`).
3. Hublots du Patin : rien ne dépasse sur le rail.
4. Force des lampes et de la lueur selon l'éclairage et le Bloom du jeu.
5. Coût réel sur téléphone ; passer en `"basse"` si besoin.
6. Si l'arme est tenue par l'avatar en première personne : la caméra ne doit pas cacher les Beams.

## Contrôles faits

Pas d'analyseur Luau sur ce PC. Un petit lecteur-exécuteur maison lit la grammaire, refuse les variables inconnues et les propriétés absentes de la doc, puis fait tourner les vrais modules dans un faux Roblox : création, tir, extinction, destruction, options, pièces tournées à l'import. Ce n'est ni le moteur de Roblox ni son analyse de types.
