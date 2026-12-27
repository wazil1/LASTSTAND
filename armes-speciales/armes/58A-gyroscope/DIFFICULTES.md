# Gyroscope : erreurs et difficultés rencontrées

> Écrit quand le dessin a été validé, avant le travail dans Roblox. Ce qui est dit « non mesuré » ou « pas converti » a pu être fait depuis : l'état actuel est dans `../../ETAT.md`.


## Pour l'agent Roblox

À surveiller, car je n'ai pas testé la conversion :

- **Textures liées à la position** : usure, rouille et surtout fissures violettes dépendent de la place des pièces dans la scène (les fissures suivent la distance au centre de la roue). Cuire les textures avant de déplacer, tourner ou recentrer l'arme.
- **Griffes** : chacune est d'un seul tenant avec une barre qui cercle la roue. Elles ne peuvent pas tourner sans être coupées, et l'utilisateur tient à cette continuité entre l'avant et l'arrière.
- **Halo du trou noir** : il est orienté vers la caméra du côté droit. Le faire toujours face au joueur.
- **Matière violette** : couleur et transparence peintes sur les sommets (attribut `Col`). Vérifier ce qui en reste après l'export, sinon la refaire en effet.
- **Copies du côté gauche** : échelle négative en Y pour la plupart. Appliquer l'échelle et recalculer les normales. Le compteur et la plaque sont tournés d'un demi-tour, pour rester lisibles.
- **Vues `gauche`, `joueur`, `g1`, `g4`** : la scène y est en miroir. Ne pas exporter depuis ces vues.
- **Géométrie** : 775 objets avec le décor et les lampes, courbes et biseaux non appliqués. Nombre de triangles non mesuré. Construire sans appeler `studio()`, qui ajoute le décor.
- **Mouvements et effets de tir** : seulement proposés, pas validés.
- **Fissures de l'améliorée** : discrètes de loin. L'utilisateur le sait et a validé ainsi.

## Erreurs sur le modèle

| Problème | Cause | Solution |
|---|---|---|
| Quatre mécaniques refusées d'un coup | l'avant et l'arrière de l'arme semblaient être deux objets collés | six barres d'un seul tenant, de l'arrière de la roue au bout des griffes |
| Crosses et doubles poignées refusées | je n'avais pas demandé si l'arme se tenait à une ou deux mains | une seule poignée, d'après le pistolet laser de Black Ops 2 ; poser la question avant de dessiner la prise |
| Compteur, plaque, marques, cadran et voyant absents à gauche, vu seulement après la validation | toutes mes vues montraient le côté droit, et j'ai lu la note du Croc trop tard | `gauche.py` recopie les pièces ; il a fallu une deuxième validation |
| Barbelé en double à gauche après la recopie | la recopie automatique prenait aussi une pièce qui fait déjà le tour | exclure ces pièces, et lire la liste des pièces copiées dans le journal |
| Graduations et vis manquantes près du tube | zone d'exclusion trop large | limiter l'exclusion au tube ; comparer le nombre de pièces copiées au nombre attendu |
| Pièces qui flottent (anneau de visée, prise avant, renfort de crosse, pommeau) | détails posés sans support | leur donner un pied, ou les enlever |
| Matière violette du tube qui ressemble à un filet de dessin animé | fils trop réguliers | nappes en spirale peintes sur les sommets, avec trous et bords déchirés |
| Boule de lumière visible dans le tube | lampe vue à travers le verre | lampe cachée à la caméra, aux reflets et à la transmission |
| Nébuleuse et émail en rayures de zèbre | texture en ondes trop régulière | bruit doux pour la nébuleuse, lignes de niveau pour l'émail |
| Fissures partout, qui volaient la vedette au trou noir | trop de fentes, trop larges, trop lumineuses | plus fines, par zones, plus fortes près de la roue |
| Plaque traversée par les vis de la jante, texte illisible | plaque posée au ras de la surface | l'avancer sur deux petites entretoises |
| « 58 » du jeton illisible | noir sur bronze sombre | chiffres clairs et plus grands |

## Difficultés de travail

- **Force lumineuse bloquée** : `g.op` borne ses résultats entre 0 et 1. Une lumière calculée avec `g.op` ne dépasse donc jamais 1. Calculer entre 0 et 1, puis agrandir avec `g.rampe(f, 0, 1, 0, force)`.
- **Lignes collées** : un texte `@'...'@` de PowerShell n'a pas de retour à la ligne final. Deux lignes se sont collées, le script a planté et la planche a montré les anciennes images. Ajouter le retour à la ligne, vérifier la syntaxe avant le rendu, et chercher « PAS A JOUR » dans le journal.
- **`ressort_vrai`** : le nombre de tours doit être un entier, sinon le script plante.
- **Noms de planches** : le code lit un seul caractère après `p`. Après `p9`, `p10` ne marche pas ; j'ai utilisé des lettres (`pX`, `pY`).
- **Attente du verrou** : une fois, le rendu a abandonné après 8 minutes (`OCCUPE`, code 2). Relancer suffit ; ne pas arrêter le Blender d'une autre arme.
- **Gros plans** : un cadrage commun aux quatre choix rendait les petits détails invisibles. Un cadrage par variante a réglé le problème.
- **Vue `joueur`** : on voyait le bord du décor. Un fond ajouté loin derrière le cache.

## Avec l'utilisateur

- Il combine volontiers des choix : « a et c », « a c d ». Pour « a et c » sur les habillages, j'ai compris « normale et améliorée » et je l'ai dit clairement, pour qu'il puisse corriger.
- Quand il refuse tout, sa raison vaut pour toute l'arme. Reprendre l'ensemble plutôt que refaire quatre variantes de la même idée.
- Montrer les deux côtés et la vue du joueur **avant** de demander la validation finale.
