# Effets de tir et lueurs

Un ModuleScript Luau par arme, côté client. La flamme du Chalumeau et l'ouverture de ses volets ont été validées en image. Pour le reste, l'auteur a choisi le 27/12/2026 de garder **le tir avec toutes les idées, sur les neuf modèles**, après les avoir vus dans la place de test (noté dans `../studio/PLAN.md`). Ce choix porte sur l'aspect du tir, pas sur les chiffres de jeu (cadence, munitions), qui restent ceux de la démonstration.

## Fichiers

| Fichier | Rôle |
|---|---|
| `52A-patin.luau`, `52C-catenaire.luau` | arcs électriques ; ont besoin de `Arc.luau` dans le même dossier |
| `Arc.luau` | tracé d'un arc électrique, commun aux deux armes électriques |
| `54B-croc.luau`, `54C-azote.luau` | givre et vapeur |
| `55C-bonbonne.luau` | souffle, fléchette, flaque d'acide |
| `57B-chalumeau.luau` | flamme et volets (sert aux deux aspects) |
| `58A-gyroscope.luau` | trou noir, halo, courants (sert aux deux aspects) |
| `electriques.md`, `givre-feu-gravite.md`, `venin.md` | mode d'emploi, options, budget, ce qui est fidèle ou interprété. Écrits avant les essais dans Studio |
| `textures/` | images des effets, dessinées pour le projet |

## Utilisation

```lua
local effet = require(dossier["57B-chalumeau"]).creer(modele, {})
effet:repos()     -- rien ne s'allume avant cet appel
effet:tirer()
effet:arreter()
effet:eteindre()
effet:detruire()
```

Tous les modules ont les mêmes appels : `repos`, `tirer`, `arreter`, `eteindre`, `avancer(dt)` (avec l'option `manuel = true`), `compter`, `detruire`. Le second argument de `creer` est la table des options (les « idées » de tir, éteintes par défaut) : la liste par arme est dans `../studio/effets/BRANCHER.md`, et `../studio/effets/Branchement.luau` les branche pour toutes les armes. Le modèle doit avoir été monté par `../import/Montage.luau` (pièce `Racine`, pièces mobiles en Motor6D).

## Images

Dans chaque module, la table `TEXTURES` attend le numéro Roblox de chaque image. **Ici ils sont vides** (`""`) : l'effet marche avec des bandes unies et les particules fournies par Roblox. Après avoir envoyé les images de `textures/` sur ton compte, écris `"rbxassetid://<numéro>"`.

Images : `anneau.png`, `dard.png`, `eclat_1.png`, `eclat_2.png`, `elec_etincelle.png`, `elec_gaine.png`, `etincelle.png`, `flamme_langue.png`, `flammeche.flipbook.json`, `flammeche.flipbook.png`, `flash_givre.png`, `halo_bande.png`, `lueur.png`, `spirale.png`, `vapeur.flipbook.json`, `vapeur.flipbook.png`, `venin_goutte.png`.

## État

- Ces fichiers sont les versions finales des essais dans Studio du 27/12/2026 : ce sont eux qui tournent dans la place de test, numéros d'images en moins.
- Dans les modules, les idées restent éteintes par défaut : c'est `../studio/effets/Branchement.luau` qui les allume (`choisi = true` sur les neuf).
- Une fiche par arme, écrite après les essais : `../studio/effets/<code>.md`.
- Les notes `.md` décrivent les contrôles faits avant Studio, dans un faux moteur.
- Les types stricts (`--!strict`) n'ont pas été contrôlés par l'analyseur de Roblox pour tous les modules.
