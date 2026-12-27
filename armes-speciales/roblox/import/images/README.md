# Images des modèles Roblox

299 images PNG, au plus 1024 pixels de côté. Elles sont nommées par les fiches `../<code>/manifeste.json` : **ne pas les renommer**.

Nom : `<code>_<atlas>_<carte>_<empreinte>.png`

| Partie | Sens |
|---|---|
| `<code>` | l'arme : `52A`, `58A`, ou `58Aplus` et `57Bplus` pour les aspects améliorés |
| `<atlas>` | le groupe de pièces qui partage cette image (liste dans `../../<code>/README.md`) |
| `<carte>` | `couleur`, `normale` (relief, convention OpenGL), `rugosite`, `metal`, `lumiere` (masque en gris) |
| `<empreinte>` | 12 caractères calculés sur les pixels, pas sur le fichier : un outil comme `Get-FileHash` donnera autre chose, c'est normal |

- Deux images identiques ne sont rangées qu'une fois, sous le nom de la première arme rencontrée. Le Patin cite ainsi `54B_glace_metal_...png` : c'est normal.
- Une image qui change prend une nouvelle empreinte, donc un nouveau nom : c'est un nouvel envoi sur Roblox.
- Elles sont fabriquées par `../manifeste.py` à partir des cuissons.
