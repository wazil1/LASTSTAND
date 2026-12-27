# 55C Bonbonne (acide)

Sarbacane de bronze à tête de vipère : 16 fléchettes en couronne autour du canon, bouteille d'acide où se tient une vipère.

**État :** dessin validé par l'auteur du projet le 26/12/2026. Modèle Roblox, montage et effets : voir `../../ETAT.md`.

## Ouvrir en premier

`FINI.md`. Tout ce qui est décidé pour cette arme y est écrit.

## Fichiers

| Fichier | Rôle |
|---|---|
| `FINI.md` | **la fiche de l'arme** : choix retenus, images validées, pièces mobiles avec leurs axes, verre et lumière, idées de tir, conseils de conversion |
| `arme.py` | le script de l'arme ; construction : `p55S()` |
| `rendre.ps1` | lance Blender sur `arme.py` en prenant le verrou `laststand-rendu` |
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

- `rendus/v20-finale/armeD.png`
- `rendus/v20-finale/d1.png`
- `rendus/v20-finale/d2.png`
- `rendus/v20-finale/d3.png`
- `rendus/v20-finale/dosD.png`
- `rendus/v20-finale/joueurD.png`
- `rendus/v20-finale/pieces.txt`
- `rendus/v20-finale/planche-details.png`
- `rendus/v20-finale/planche-deux-cotes.png`

## Rendre l'arme

Depuis le dossier `armes-speciales`, en petite qualité :

```powershell
powershell -ExecutionPolicy Bypass -File .\armes\55C-bonbonne\rendre.ps1 -Sortie rendus\essai -Largeur 640 -Ech 8 -Vues armeD
```

L'image arrive dans `rendus\essai\`. Vues : `armeD` côté droit, `dosD` côté gauche, `joueurD` vue en jeu, `d1` gueule et chargeur, `d2` canon, `d3` bouteille (vraies caméras, sans miroir), `mesure` (liste des pièces, sans image). Pour plusieurs vues à la fois, voir `../../DEMARRER.md`, partie 2.

Aucun plugin Blender nécessaire.

## À respecter

- C'est une sarbacane : **ni poignée, ni détente, ni crosse**.
- La vipère de la bouteille doit rester lisible en vue joueur.
- La gueule de vipère est la vedette : le reste plus sobre et plus petit.

Règles communes à toutes les armes : `../../REGLES.md`.

## Modifier

1. Changer `arme.py` ou un module, rendre en petit, regarder l'image.
2. Comparer aux images de `rendus/`, des deux côtés et en vue joueur.
3. Mettre `FINI.md` à jour.
4. Si la forme ou l'ordre des pièces a changé, la conversion Roblox est à refaire : `../../roblox/CONVERSION.md`.

## Côté Roblox

| Quoi | Où |
|---|---|
| Recette de conversion | `../../roblox/55C-bonbonne/` |
| Modèle, fiche et images | `../../roblox/import/55C-bonbonne/` |
| Effets de tir | `../../roblox/effets/55C-bonbonne.luau` |
| Écarts connus avec les images validées | `../../roblox/ECARTS-CONNUS.md` |
