# 54B Croc (gel)

Fusil à deux canons au gel : croc de boucher à l'avant, tambour de glace où une main de zombie est prise.

**État :** dessin validé par l'auteur du projet le 26/12/2026. Modèle Roblox, montage et effets : voir `../../ETAT.md`.

## Ouvrir en premier

`FINI.md`. Tout ce qui est décidé pour cette arme y est écrit.

## Fichiers

| Fichier | Rôle |
|---|---|
| `FINI.md` | **la fiche de l'arme** : choix retenus, images validées, pièces mobiles avec leurs axes, verre et lumière, idées de tir, conseils de conversion |
| `arme.py` | le script de l'arme ; construction : `p54B()` |
| `rendre.ps1` | lance Blender sur `arme.py` en prenant le verrou `laststand-rendu` |
| `commun/armes3d.py` | première version des armes ; quelques fonctions servent encore |
| `commun/atelier.py` | formes de base, matières usées, studio photo (décor, lampes, rendu) ; `vide()` remet la scène à zéro |
| `commun/bouches.py` | partie 3 : la bouche |
| `commun/corps.py` | partie 4 : le corps ; `miroir()` et `dos()` copient les pièces à gauche |
| `commun/croc_modele.py` | modèle de base du Croc (pour le 54B, c'est la base réelle de l'arme) ; d'autres armes en reprennent des fonctions |
| `commun/crocs.py` | partie 1 : le crochet (4 propositions) |
| `commun/crosses.py` | partie 5 : crosse et poignée |
| `commun/finitions.py` | partie 6 : la finition (givre) |
| `commun/glaces.py` | partie 2 : la glace et le tambour |
| `commun/pieces.py` | pièces communes aux armes, au-dessus d'`atelier.py` |
| `commun/textures.py` | matières détaillées, calculées (aucune image) |
| `DIFFICULTES.md` | erreurs rencontrées sur cette arme et leurs solutions |

`FINI.md` et `DIFFICULTES.md` ont été écrits au moment où le dessin a été validé, avant le travail dans Roblox :

- pour l'état actuel (Roblox, effets choisis, mesures), `../../ETAT.md` fait foi ;
- « à lire sans modifier ce dossier » s'adressait aux autres équipes de l'époque, pas à qui reprend le travail ;
- ils citent parfois des fichiers qui ne sont pas dans ce dépôt : copies figées (`arme-v...py`), essais, variantes refusées, anciens dossiers de `rendus/`. Ils sont restés sur le PC de l'auteur et ne servent pas à reprendre le travail.

## Images validées et relevés (`rendus/`)

Leur sens est expliqué dans `FINI.md`.

- `rendus/p7-final/cote-gauche/gauche.png`
- `rendus/p7-final/cote-gauche/joueur.png`
- `rendus/p7-final/croc-final.png`
- `rendus/p7-final/d1.png`
- `rendus/p7-final/d2.png`
- `rendus/p7-final/d3.png`
- `rendus/p7-final/d4.png`
- `rendus/p7-final/d5.png`
- `rendus/p7-final/hero.png`

## Rendre l'arme

Depuis le dossier `armes-speciales`, en petite qualité :

```powershell
powershell -ExecutionPolicy Bypass -File .\armes\54B-croc\rendre.ps1 -Sortie rendus\essai -Largeur 640 -Ech 8 -Vues hero
```

L'image arrive dans `rendus\essai\`. Vues : `hero`, `d1` corps, `d2` bouche, `d3` tambour, `d4` face, `d5` crosse, `d6` canons, `gauche` et `joueur` (scène en miroir, dossier à part). Pour plusieurs vues à la fois, voir `../../DEMARRER.md`, partie 2.

Aucun plugin Blender nécessaire.

## À respecter

- Le croc avant est fixe : une branche de chaque côté, **rien devant les canons**.
- Les mains gelées du tambour sont la pièce vedette : lisibles des deux côtés.
- La variable d'environnement `PARTIE` doit être vide.

Règles communes à toutes les armes : `../../REGLES.md`.

## Modifier

1. Changer `arme.py` ou un module, rendre en petit, regarder l'image.
2. Comparer aux images de `rendus/`, des deux côtés et en vue joueur.
3. Mettre `FINI.md` à jour.
4. Si la forme ou l'ordre des pièces a changé, la conversion Roblox est à refaire : `../../roblox/CONVERSION.md`.

## Côté Roblox

| Quoi | Où |
|---|---|
| Recette de conversion | `../../roblox/54B-croc/` |
| Modèle, fiche et images | `../../roblox/import/54B-croc/` |
| Effets de tir | `../../roblox/effets/54B-croc.luau` |
| Écarts connus avec les images validées | `../../roblox/ECARTS-CONNUS.md` |
