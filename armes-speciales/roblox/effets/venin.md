> Écrit avant le montage dans Studio. L'état actuel est dans `ETAT.md`, à la racine de `armes-speciales`.

# Effets de la Bonbonne (55C, sarbacane à la vipère)

Un ModuleScript, côté client seulement : `55C-bonbonne.luau`. Rien n'est envoyé sur Roblox et rien n'a été essayé dans Studio.

```lua
local effet = require(chemin["55C-bonbonne"]).creer(modele, { ignorer = { dossierDesZombies } })
effet:repos()
effet:tirer()                     -- un souffle, sans projectile
effet:tirer(cible, normale)       -- la fléchette vole jusqu'à la cible, puis éclate toute seule
effet:impact(position, normale)   -- éclat et flaque seuls, si le jeu gère son propre projectile
effet:recharger()                 -- les 16 reviennent ; recharger(5) : cinq
effet:arreter()                   -- coupe le tir, retire flaques et fléchettes en vol, garde les lueurs
effet:detruire()                  -- retire tout et remet les pièces en place
```

- Utiliser `tirer(cible)` **ou** `impact()`, pas les deux : sinon deux éclats.
- Le module ne compte pas les munitions. Chargeur vide, `tirer()` marche encore : c'est au jeu d'appeler `recharger()`.
- `ignorer` : ce que la recherche du sol traverse. Sans lui, une flaque peut se poser sur un zombie.
- Échelle et repère : comme les autres modules (`Racine` de `Montage.luau`, sinon la pièce `Tube`).

## Tout est À VALIDER, sauf la lampe de la gueule

Chaque effet s'éteint par son nom : pour toutes les armes dans la table `ACTIF` en haut du fichier, ou pour une seule avec `creer(modele, { brume = false })`.

| Nom | Ce qu'on voit | Départ |
|---|---|---|
| `pulsation` | écailles et gueule respirent (force x0,8 à x1,2 en 3,2 s) | allumé |
| `gouttes` | une goutte tombe d'un croc toutes les 2,5 à 6 s | allumé |
| `souffle` | lumière verte de l'embouchure à la gueule, en 0,10 s | allumé |
| `fleches` | la fléchette du haut du chargeur disparaît | allumé |
| `chargeur` | un cran de 22,5° en 0,15 s, la suivante prend sa place en haut | allumé |
| `brume` | petite brume et quelques gouttelettes | allumé |
| `vol` | la vraie fléchette vole à 90 studs/s (image seulement) | allumé |
| `eclats` | verre, venin, brume et courte lueur | allumé |
| `flaque` | 2 studs de large, 4 s, 5 au plus ; mur ou zombie : posée au sol dessous, jusqu'à 10 studs | allumé |
| `machoire` | sursaut de 7° au tir | **éteint** |

La fléchette part 0,10 s après l'appel, le temps du souffle (`DUREE_SOUFFLE`). Avec `souffle = false`, elle part tout de suite.

Pas fait : le venin qui baisse dans la bouteille (le liquide est peint dans l'image) et le remplacement de l'anneau entier (le canon le traverse).

## Images

`venin_goutte.png` est nouvelle ; `vapeur`, `eclat_1` et `eclat_2` sont celles des autres armes. Identifiants à mettre dans `TEXTURES`. Sans eux, des particules fournies par Roblox prennent la place. La flaque et la lumière qui court n'ont pas besoin d'image.

## Budget

12 particules par tir, 21 par impact, 3 par seconde et par flaque. 13 émetteurs et 4 lumières, plus 1 et 1 par flaque. 1 Beam. Une seule connexion, gardée au repos pour la pulsation et les gouttes.

## Contrôles faits hors de Studio

- Outils Roblox sans réponse (aucun Studio ouvert) : propriétés, méthodes et types comparés aux pages de la doc officielle. Le guide des bonnes pratiques n'a pas pu être lu. **Les types de `--!strict` ne sont pas vérifiés.**
- Faux moteur, arme en Motor6D (`Racine` ancrée ou non), soudée, ou ancrée : 20 tirs, extinction, destruction ; aucune connexion ni objet oublié, arme remise en place.
- 20 tirs dans la même image, tir pendant le rechargement, arme détruite en plein effet, pièces absentes, chaque effet allumé seul : bon.
- L'arme de l'essai est faite de boîtes aux bonnes places : le vrai modèle converti n'était pas prêt.

## À vérifier dans Studio

1. Le script s'ouvre sans avertissement de type.
2. La bande du souffle : posée sur le tube, cachée derrière le serpent, pas trop large.
3. Les écailles ne deviennent pas blanches au tir (force x1,6).
4. La brume ne gêne pas la visée ; la fléchette se voit en vol.
5. La flaque sur un sol en pente ou en marches, et la couleur avec l'éclairage du jeu.
