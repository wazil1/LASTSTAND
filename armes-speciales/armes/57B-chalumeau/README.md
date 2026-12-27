# 57B Chalumeau (feu)

Lance-flammes en forme de réacteur monobloc. Deux aspects : base (gris) et amélioré (« la trempe », acier bleui).

**État :** dessin validé par l'auteur du projet le 26/12/2026. Modèle Roblox, montage et effets : voir `../../ETAT.md`.

## Ouvrir en premier

`FINI.md`. Tout ce qui est décidé pour cette arme y est écrit.

## Fichiers

| Fichier | Rôle |
|---|---|
| `FINI.md` | **la fiche de l'arme** : choix retenus, images validées, pièces mobiles avec leurs axes, verre et lumière, idées de tir, conseils de conversion |
| `arme.py` | le script de l'arme ; construction : voir `monobloc.py` : `oA` base, `qB` améliorée, `pE` et `pF` en train de tirer |
| `rendre.ps1` | lance Blender sur `arme.py` en prenant le verrou `laststand-rendu` |
| `bouches.py` | pièces de bouche, utilisées par `reacteur.py` |
| `monobloc.py` | **le modèle final** (versions `oA`, `qB`, `pE`, `pF`) |
| `reacteur.py` | base à coque ronde, utilisée par `monobloc.py` |
| `silhouettes.py` | formes de départ, utilisées par `reacteur.py` |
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

- `rendus/v14-finale/oA2.png`
- `rendus/v14-finale/oA5.png`
- `rendus/v14-finale/pE2.png`
- `rendus/v14-finale/pF2.png`
- `rendus/v14-finale/planche.png`
- `rendus/v14-finale/qB2.png`
- `rendus/v14-finale/qB4.png`
- `rendus/v14-finale/qB5.png`

## Rendre l'arme

Depuis le dossier `armes-speciales`, en petite qualité :

```powershell
powershell -ExecutionPolicy Bypass -File .\armes\57B-chalumeau\rendre.ps1 -Sortie rendus\essai -Largeur 640 -Ech 8 -Vues oA2
```

L'image arrive dans `rendus\essai\`. Vues : `oA`, `qB`, `pE`, `pF` suivis de `2` (trois quarts avant), `3` (trois quarts arrière), `4` (côté gauche) ou `5` (côté droit). Pour plusieurs vues à la fois, voir `../../DEMARRER.md`, partie 2.

Aucun plugin Blender nécessaire.

## À respecter

- Une seule forme ronde, tout encastré.
- Version de base : métal gris, **seul le feu est coloré**.
- Les volets de la bouche s'ouvrent au tir : c'est validé. La flamme `pE` est validée en image.

Règles communes à toutes les armes : `../../REGLES.md`.

## Modifier

1. Changer `arme.py` ou un module, rendre en petit, regarder l'image.
2. Comparer aux images de `rendus/`, des deux côtés et en vue joueur.
3. Mettre `FINI.md` à jour.
4. Si la forme ou l'ordre des pièces a changé, la conversion Roblox est à refaire : `../../roblox/CONVERSION.md`.

## Côté Roblox

| Quoi | Où |
|---|---|
| Recette de conversion | `../../roblox/57B-chalumeau/`, `../../roblox/57B-chalumeau-amelioree/` |
| Modèle, fiche et images | `../../roblox/import/57B-chalumeau/`, `../../roblox/import/57B-chalumeau-amelioree/` |
| Effets de tir | `../../roblox/effets/57B-chalumeau.luau` |
| Écarts connus avec les images validées | `../../roblox/ECARTS-CONNUS.md` |
