# Chalumeau (57B, base et améliorée) : suivi des animations

Tenu par la discussion `anim-chalumeau`. Module : `Animations.luau` (un seul pour les deux versions ; gestes propres à l'améliorée dans la table `amelioree`).

| N° | Étape | État | Choix |
|---|---|---|---|
| 1 | Mains et port | **choisi** le 27/12 ; vu en jeu sur les deux versions le 27/12 | **B** |
| 2 | Sortie et rangement | **choisi** le 28/12 ; vu en jeu sur les deux versions | **C** |
| 3 | Recharge | 4 variantes écrites le 28/12, en cours de réglage | |
| 4 | Tir | pas commencé | |
| 5 | Visée | pas commencé | |
| 6 | Repos, marche, course | pas commencé | |
| 7 | Inspection | pas commencé | |
| 8 | Chargeur vide | pas commencé | |
| 9 | Sons | pas commencé | |

## Étape 1 : mains et port

Rappel : l'utilisateur avait demandé de « réduire un peu et tourner légèrement » l'arme (28/12, `ETAT.md`), sans jamais voir le réglage (0,82 et 14°). Règle pour toutes les armes : « faut que la main aille plus bas chercher la poignée qu'on a créée sur l'arme ».

| Variante | Port | Mains |
|---|---|---|
| A | réduit 0,82, tourné 14° (ancien état) | pose du M4A1, main gauche à plat sous la coque |
| B | taille normale, tourné 10° | poing gauche dans la poignée avant (pose du Striker), index droit sur la détente |
| C | réduit 0,82, tourné 14°, arme remontée | les deux mains visibles dans les poignées |
| D | taille moyenne 0,9, penché de 24° : tout le flanc tourné vers le joueur | main gauche sous la poignée avant, coude sorti |

- Planche : `planches/planche-mains.png` (banc de la fenêtre 1, 27/12 vers 19:50). Images de B, C, D prises à des réglages très proches des valeurs finales (main gauche 0,04 plus haut ; D 0,08 plus loin).
- **Choix : B.** Ses mots exacts, le 27/12 : « b ». Il n'a rien dit de plus (ni sur ce qu'il a vu en jeu, ni sur la version améliorée). Le port réduit (0,82, 14°) n'est donc pas retenu : taille normale.
- La version améliorée reprend le même port (annoncé à l'utilisateur ; il n'a pas demandé autre chose).
- **Reste à vérifier** : B en jeu sur les deux versions, console propre (l'utilisateur jouait pendant mon tour du 27/12). Module pas encore sauvé dans la place.

## Étape 2 : sortie et rangement

Durées : des propositions. La base et l'améliorée ont les 4 mêmes gestes ; sur l'améliorée, les volets de la bouche s'ouvrent l'un après l'autre en faisant le tour (« la vague ») au lieu de battre tous ensemble.

| Variante | Sortie | Rangement |
|---|---|---|
| A | Levée lourde (0,95 s) : monte du bas, dépasse, s'affaisse ; la main gauche empoigne ; les volets battent une fois | redescend bouche vers le sol (0,55 s) |
| B | Vrille (0,75 s) : arrive couchée par la droite, se redresse d'un coup de poignet ; pas de volets sur la base | repart en roulant vers la droite (0,5 s) |
| C | Coup de gaz (1,25 s) : bouche en l'air tournée vers le joueur, détente pressée, les volets s'ouvrent grand et claquent, puis l'arme se couche | purge des volets puis baisse (0,7 s) |
| D | De l'épaule (1,0 s) : bascule d'en haut à droite et tombe dans la main gauche | remonte sur l'épaule (0,6 s) |

- Vérifié au banc de la fenêtre 2 le 27/12 : 16 clips × 7 instants et 8 poses de mains, aucune erreur, aucun avertissement. Trois instants vus en image (C à 0,6 s, D à 0,36 s, B à 0,22 s) : image très sombre là-bas (place de nuit), gestes lisibles. C prenait trop d'écran : réduit ensuite (pas revu).
- Module poussé dans la fenêtre 1 le 27/12 à 20:52 (7251 caractères), **à sauver**.
- En jeu, une seule capture faite (20:53) : port B au repos, version de base. Constat : la main gauche ne se voit pas (cachée par la coque et par le bandeau « Clic droit · Viser »).
- 22:23 à 22:33 : deux parties lancées par erreur hors de mon tour (ticket retiré pendant la coupure d'usage), arrêtées ; la vue de 1 × 1 venait de ce croisement, pas d'une fenêtre réduite.
- **Captures en jeu faites le 27/12 à 22:55** (fenêtre 1, Cap Azur, sans mort) : sortie A (4 instants), B, C, D (3 instants chacune), Chalumeau + (B, C, D, 1 instant chacune). Planche : `planches/planche-sortie.png`, captures dans `planches/captures/sortie-*.jpg`. Console : aucune erreur. Partie arrêtée, tour rendu à 22:57. Module identique au disque (7251), sauvé par le chef Studio à 22:24.
- Montrée à l'utilisateur le 27/12 vers 23:00.
- **Choix : C (Coup de gaz).** Ses mots exacts, le 28/12 : « La C ». Rien de plus. Le Chalumeau + garde le même geste avec la vague de volets (`amelioree.sortie`, même lettre).
- Vidéos du chef Studio (27/12, 23:51), envoyées à l'utilisateur : `planches/video-sortie.mp4` (base) et `planches/video-sortie-plus.mp4` (+), 30 s chacune, A, B, C, D à la suite avec rangement puis sortie. **Ni le chef ni moi ne les avons visionnées.**
- Signalé à l'utilisateur : l'Azote a déjà une sortie « de l'épaule » (choisie) et le Patin en propose une ; mon avis est passé de D à C pour que le Chalumeau garde un geste à lui.
- Pas capturé en image fixe : les 4 rangements ; le Chalumeau + en A. La vague des volets du + ne se lit pas sur une image fixe à cette taille (à juger en mouvement). En jeu, l'écran rougit quand les ennemis tirent, même en « sans mort ».
- Vu en jeu : au repos (port B), la main gauche est cachée par la coque et le bandeau « Clic droit · Viser » ; elle se voit pendant les gestes.

## Défauts connus, à traiter à leur étape

- Flamme trop courte (effet : à signaler au chef Studio à l'étape tir).
- Arme faible à côté des autres (dégâts : c'est l'utilisateur qui décide).
- La version de base lit comme un tube gris lisse.
- Main droite sous le bord de l'écran.
- Recharge : 3 s côté serveur (proposition).

## Étape 3 : recharge (en préparation)

3 s côté serveur (proposition). L'arme n'a pas de chargeur : seules bougent la détente, les deux aiguilles et les 15 volets. Dans les 4 variantes les aiguilles tombent à vide (-80°, sens à vérifier) puis remontent. Chalumeau + : mêmes gestes, volets en vague, plus une vague à la fin.

| Variante | Geste |
|---|---|
| A | Purge : bouche vers le sol, trois secousses à deux mains ; la détente part et les volets crachent à chaque secousse |
| B | Manomètre : l'arme en travers, le flanc devant le joueur ; l'index gauche tapote le cadran, l'aiguille remonte par à-coups |
| C | Tuyère : la main gauche empoigne la bouche et la dévisse d'un quart de tour, les volets s'ouvrent ; elle la revisse, ils claquent |
| D | Claque : l'arme reste en place ; deux coups du plat de la main sur la trappe, puis un coup de détente pour voir |
