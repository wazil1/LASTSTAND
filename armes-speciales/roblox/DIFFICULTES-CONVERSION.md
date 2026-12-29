# Conversion vers Roblox : erreurs et difficultés rencontrées

> **Note du 29/12/2026.** Le Chalumeau (57B, base et amélioré) a été abandonné par l'auteur et retiré du dépôt. Ce texte le cite encore, tel qu'il a été écrit : les fichiers `57B-…` dont il parle n'existent plus ici. Il reste six armes et sept modèles.

> Écrit pendant la conversion, avant les essais dans Roblox Studio. « Rien n'a encore été testé dans Roblox » n'est plus vrai : l'état actuel est dans `../ETAT.md`.

Écrit par l'agent Roblox. Essai complet fait sur l'Azote ; Croc cuit, Gyroscope et Caténaire en préparation, Patin en pause. Rien n'a encore été testé dans Roblox même : les images comparées viennent de Blender.

## Ce que les discussions d'armes peuvent préparer

- **Ne plus changer `arme.py` après `FINI.md`**, ou prévenir. Je repère les pièces par leur numéro de création : une pièce ajoutée au milieu décale toutes les suivantes, et il faut tout refaire. C'est arrivé avec la poignée de l'Azote.
- **Le Patin a changé pendant ma cuisson** : textures jetées. Mes outils gardent maintenant une empreinte des scripts et refusent de mélanger deux versions.
- **Dans `FINI.md`** : graine, fonction à appeler, image de référence, pièces mobiles avec leur pivot, et ce qui n'est qu'un effet (arcs, lampes). Les fiches du Patin et du Croc le font bien.
- **Un nom par sorte de pièce.** Dans le Patin, `lame` désigne la crosse et la dynamo, `bras` la pompe et la couronne.
- **Formes fermées.** Un pignon de l'Azote avait 36 arêtes ouvertes ; Roblox demande des formes fermées.
- **Pièces répétées** : les faire vraiment identiques. Elles partagent alors la même place dans l'image, qui devient plus nette.
- **Détails minuscules** (filets de vis, bulles, fentes) : inutile de les pousser, ils finissent peints dans la texture ou retirés.
- **Transparence** : garder peu de couches l'une derrière l'autre. Roblox n'a pas de réfraction, et la glace devient une simple image transparente.

## Problèmes, causes, solutions

| Problème | Cause | Solution |
|---|---|---|
| Arme beaucoup trop lourde (268 000 à 475 000 triangles) | filets de vis, sphères et câbles très fins | relancer le même `arme.py` avec des formes de base plus simples |
| Glace trop blanche, azote laiteux | la réfraction de Blender n'existe pas dans Roblox | bleuir la couleur, baisser l'opacité, assombrir le verre |
| Creux noircis dans les textures | le modèle léger faisait de l'ombre sur le modèle détaillé | couper son ombre pendant la cuisson |
| Bobines floues (98 px par unité) | chaque spire avait sa propre place dans l'image | une seule place pour les pièces identiques : 218 px par unité |
| Disques à facettes | trop peu de côtés sur les grands rayons | 36 côtés pour les grands disques |
| Mains du Croc à 15 000 triangles malgré la réduction | calcul fait avant le modificateur de remaillage | compter les triangles après les modificateurs |
| Comparaison faite avec une vieille image | l'arme avait été mise à jour entre-temps | vérifier la date de l'image de référence |
| Fichier de 27 Mo | textures incluses dans le .glb | limite Open Cloud de 20 Mo : envoyer la forme et les images séparément |
| Côté gauche tordu : environ 1 900 petites faces du Croc | une pièce en miroir parcourt ses faces à l'envers ; je recopiais sa place dans l'image dans le mauvais ordre | recopier sommet par sommet, puis contrôler la longueur des arêtes |
| Relief creusé au lieu de bombé par endroits (jusqu'à 8 % de l'image) | faces à l'envers dans le modèle d'origine, invisible dans Blender | retourner la normale quand elle rentre dans la surface |
| Vitre du Croc peinte avec le nuage qui est derrière | la cuisson voyait à travers la matière en volume | couper le volume pendant la cuisson |
| Lumière en couleur impossible dans Roblox | le masque lumineux (`EmissiveMaskContent`) est en gris, avec une seule teinte | masque gris + `EmissiveTint` ; deux couleurs de lumière = deux pièces |
| Grands anneaux et barres courbes flous (13 à 17 % de l'image utilisés) | un anneau laisse un grand vide au milieu | le couper en arcs avant le rangement |
| Numéros des pièces différents à chaque lancement (Azote, corps F) | `list(set(...))` ne sort pas toujours dans le même ordre | trier par ordre de création ; dans un script d'arme, éviter de parcourir un ensemble |
| Neige qui se retrouverait dessous | deux pièces tournées autrement partageaient la même image | ne partager qu'entre jumelles gauche et droite |
| Coque du Chalumeau à 2 millions de triangles | remaillage très fin | même arrondi avec un maillage plus gros, réduction à 14 000, puis une moitié retournée |
| Rainures du Croc disparues derrière la hausse | peintes au lieu d'être en relief | garder en volume ce que le joueur a sous les yeux |
| Faux trous signalés par le contrôle | deux coques qui se touchent | ne compter que les vrais bords |

## Difficultés de travail

- **Cuisson lente** : cacher les pièces éloignées de celle qu'on cuit (35 s à 14 s en miniature), et réunir les autres en quelques blocs (412 s à environ 50 s par image). Deux pièces qui se touchent restent dans des blocs séparés, sinon l'usure des arêtes change.
- **Rangement des UV en mode `CONCAVE`** : plus de 200 s sans finir. Le mode `CONVEX` suffit.
- **Mini-essai sans carte graphique d'abord** : il montre les erreurs de script sans attendre le verrou.
- **PowerShell** : `$P` et `$p` sont la même variable, et `-File` colle les listes `a,b,c` en un seul texte.
- **Remplacement de texte introuvable** : il ne prévient pas. Afficher « ABSENT ».

## Ajouts du 27/12/2026, à la livraison des six armes

- Textes à l'envers sur un côté (« 750 V », « 57 ») : deux pièces en miroir partageaient la même image. Chaque pièce qui porte un texte a maintenant la sienne.
- « 57 » à moitié noir : lettres plates sur une bouteille ronde. Elles sont enroulées sur la bouteille avant la cuisson.
- Bouteille gauche de l'Azote grise et volets gris du Chalumeau amélioré : image d'une pièce copiée sur d'autres dont la teinte change selon la place.
- Une première correction des volets n'a rien changé : le réglage est lu par `alleger.py`, qu'il fallait relancer. Toujours revoir l'image après une correction.
- Un contrôle fait par une autre session a trouvé trois défauts que je n'avais pas vus.
- Détail des solutions : `PIEGES-CONNUS.md`.
