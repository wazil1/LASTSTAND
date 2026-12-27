# 58A Gyroscope (gravité)

Arme de poing à une main : une roue de gyroscope avec un trou noir au centre. Deux aspects : normal (« l'atelier ») et amélioré (« les fissures »).

**État :** dessin validé par l'auteur du projet le 26/12/2026. Modèle Roblox, montage et effets : voir `../../ETAT.md`.

## Ouvrir en premier

`FINI.md`. Tout ce qui est décidé pour cette arme y est écrit.

## Fichiers

| Fichier | Rôle |
|---|---|
| `FINI.md` | **la fiche de l'arme** : choix retenus, images validées, pièces mobiles avec leurs axes, verre et lumière, idées de tir, conseils de conversion |
| `arme.py` | le script de l'arme ; construction : `random.seed(581); vide(); normale()` ou `amelioree()` |
| `rendre.ps1` | lance Blender sur `arme.py` en prenant le verrou `laststand-rendu` |
| `bouches.py` | griffes ; fonctions reprises par les autres modules |
| `coeurs.py` | le trou noir (`trou_noir`) |
| `corps.py` | fonctions reprises par les autres modules |
| `crosses.py` | fonctions reprises par `pistolets.py` |
| `details.py` | marques, trophées, compteur |
| `gauche.py` | recopie à gauche les pièces posées à droite |
| `gyro.py` | pièces propres au Gyroscope (bras, anneaux, noyau) |
| `habits.py` | les deux habillages (`atelier`, `fissures`) |
| `interieurs.py` | le tube de verre et sa matière violette (`tube`) |
| `liaisons.py` | la liaison roue-canon (`coulee`) |
| `pistolets.py` | la poignée (`tambour_poignee`) |
| `commun/armes3d.py` | première version des armes ; quelques fonctions servent encore |
| `commun/atelier.py` | formes de base, matières usées, studio photo (décor, lampes, rendu) ; `vide()` remet la scène à zéro |
| `commun/croc_modele.py` | modèle de base du Croc (pour le 54B, c'est la base réelle de l'arme) ; d'autres armes en reprennent des fonctions |
| `commun/pieces.py` | pièces communes aux armes, au-dessus d'`atelier.py` |
| `commun/textures.py` | matières détaillées, calculées (aucune image) |
| `DIFFICULTES.md` | erreurs rencontrées sur cette arme et leurs solutions |

`FINI.md` et `DIFFICULTES.md` ont été écrits au moment où le dessin a été validé, avant le travail dans Roblox :

- pour l'état actuel (Roblox, effets choisis, mesures), `../../ETAT.md` fait foi ;
- « à lire sans modifier ce dossier » s'adressait aux autres équipes de l'époque, pas à qui reprend le travail ;
- ils citent parfois des fichiers qui ne sont pas dans ce dépôt : copies figées (`arme-v...py`), essais, variantes refusées, anciens dossiers de `rendus/`. Ils sont restés sur le PC de l'auteur et ne servent pas à reprendre le travail.

## Images validées et relevés (`rendus/`)

Leur sens est expliqué dans `FINI.md`.

- `rendus/final-gauche/agauche.png`
- `rendus/final-gauche/ajoueur.png`
- `rendus/final-gauche/g1.png`
- `rendus/final-gauche/gauche.png`
- `rendus/final-gauche/hero.png`
- `rendus/final-gauche/joueur.png`
- `rendus/final-gauche/planche-gauche.png`
- `rendus/final/ad1.png`
- `rendus/final/ad2.png`
- `rendus/final/ad3.png`
- `rendus/final/ad4.png`
- `rendus/final/ahero.png`
- `rendus/final/avant-apres.png`
- `rendus/final/d1.png`
- `rendus/final/d2.png`
- `rendus/final/d3.png`
- `rendus/final/d4.png`
- `rendus/final/hero.png`
- `rendus/final/planche-amelioree.png`
- `rendus/final/planche-normale.png`

## Rendre l'arme

Depuis le dossier `armes-speciales`, en petite qualité :

```powershell
powershell -ExecutionPolicy Bypass -File .\armes\58A-gyroscope\rendre.ps1 -Sortie rendus\essai -Largeur 640 -Ech 8 -Vues hero
```

L'image arrive dans `rendus\essai\`. Vues : `hero`, `d1` roue, `d2` tube, `d3` griffes, `d4` poignée, `gauche`, `joueur`, `g1`, `g4` (scène en miroir) ; préfixe `a` pour l'améliorée (`ahero`, `ajoueur`...). Pour plusieurs vues à la fois, voir `../../DEMARRER.md`, partie 2.

Plugins Blender nécessaires : Extra Mesh Objects, Extra Curve Objects, Cell Fracture, Mecanica (voir `../../DEMARRER.md`).

## À respecter

- Arme de poing à **une main** : ni crosse, ni prise avant.
- Les griffes sont d'un seul tenant avec les barres de la roue : **elles ne tournent pas**.
- La roue et son trou noir sont la vedette.

Règles communes à toutes les armes : `../../REGLES.md`.

## Modifier

1. Changer `arme.py` ou un module, rendre en petit, regarder l'image.
2. Comparer aux images de `rendus/`, des deux côtés et en vue joueur.
3. Mettre `FINI.md` à jour.
4. Si la forme ou l'ordre des pièces a changé, la conversion Roblox est à refaire : `../../roblox/CONVERSION.md`.

## Côté Roblox

| Quoi | Où |
|---|---|
| Recette de conversion | `../../roblox/58A-gyroscope/`, `../../roblox/58A-gyroscope-amelioree/` |
| Modèle, fiche et images | `../../roblox/import/58A-gyroscope/`, `../../roblox/import/58A-gyroscope-amelioree/` |
| Effets de tir | `../../roblox/effets/58A-gyroscope.luau` |
| Écarts connus avec les images validées | `../../roblox/ECARTS-CONNUS.md` |
