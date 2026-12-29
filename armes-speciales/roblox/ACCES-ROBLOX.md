# Accès aux fichiers déjà envoyés sur Roblox

> **Note du 29/12/2026.** Le Chalumeau (57B, base et amélioré) a été abandonné par l'auteur et retiré du dépôt. Ce texte le cite encore, tel qu'il a été écrit : les fichiers `57B-…` dont il parle n'existent plus ici. Il reste six armes et sept modèles.

## Ce qui a été envoyé

Le 27/12/2026, l'auteur du projet a accepté l'envoi, sur **son compte Roblox personnel** (pas un groupe), des 9 modèles, de leurs images et des images d'effets : 320 fichiers d'après les listes d'envoi de l'équipe, sans les 3 images de métal entièrement noires. 16 images recuites ont été renvoyées ensuite (`REMPLACEMENTS.md`), soit **336 fichiers** au contrôle final (`studio/controle/rapport.md`). Chaque envoi a été fait en **« Restricted »** (privé), et l'auteur a aussi activé lui-même le réglage Asset Privacy de son compte.

Ce qui a été constaté :

- Sans compte, Roblox refuse de livrer les 336 fichiers (réponse 403). Contrôle fait un par un.
- Dans la place de test de l'auteur, créée par le même compte, les fichiers se chargent en édition et en essai, sans qu'aucune autorisation ait été donnée à la main. On ne sait pas si c'est parce que le créateur est le même ou parce qu'une autorisation s'est ajoutée toute seule.
- **Avec un autre compte connecté : jamais essayé.** Ne pas supposer que cela marche sans rien faire.
- Trois images de métal entièrement noires n'ont pas été envoyées, exprès (`import/README.md`).

Les numéros Roblox de ces fichiers ne sont **pas** dans ce dépôt, qui est public. Dans les modules d'effets, les identifiants d'images sont vides (`""`) : l'effet marche alors avec des bandes unies et les particules fournies par Roblox.

## Ce que dit la documentation Roblox

Page « Asset privacy » de la documentation officielle (`create.roblox.com/docs/projects/assets/privacy`), lue le 27/12/2026 :

- Un fichier **Restricted** ne peut être utilisé par un autre créateur ou un autre jeu qu'après autorisation du propriétaire.
- Sans autorisation, le fichier ne se charge pas dans Studio et une erreur cliquable apparaît dans la fenêtre Output.
- Un fichier **Open Use** est utilisable par tout le monde, et ce choix est **définitif**. On peut passer de Restricted à Open Use, jamais l'inverse.
- Une autorisation donnée à un jeu **ne peut pas être retirée**.

## Deux façons de reprendre le travail

### A. Renvoyer les fichiers sur ton propre compte (le plus simple)

Tout ce qu'il faut est dans ce dépôt : `roblox/import/<code>/<code>.fbx` et les images de `roblox/import/images/` nommées par la fiche de l'arme. Suis `roblox/import/README.md`.

- Avant le premier envoi, décide si tes fichiers seront privés : `Creator Dashboard > ton nom > Settings > Advanced > Opt-in to restrict assets on creation`. Ce réglage ne vaut que pour les envois faits après, et seulement pour les images et les maillages.
- Compte environ 20 à 50 images par arme. Commence par une seule arme.
- Chaque envoi passe par la modération de Roblox.

### B. Demander l'accès aux fichiers de l'auteur

Seul l'auteur peut le donner, depuis son compte :

- **À une personne** : il faut être ami avec lui sur Roblox. `Creator Dashboard > Development Items > onglet du type de fichier > le fichier > Permissions > Collaborators > Add collaborators`.
- **À un jeu** : même page, onglet `Experiences > Add experiences`, puis le numéro d'univers du jeu. Plusieurs numéros peuvent être séparés par des virgules.
- Pour beaucoup de fichiers à la fois, la documentation renvoie au nouvel Asset Manager (en bêta).

Il y a plus de 300 fichiers : la voie A est en général plus rapide. Dans les deux cas, il faut ensuite noter les numéros dans `roblox/import/identifiants.luau` (créé par `manifeste.py`), en face de l'empreinte de chaque image.

## Non vérifié

- La voie B n'a pas été essayée.
- Le nombre d'autorisations possibles n'est pas écrit dans la documentation.
