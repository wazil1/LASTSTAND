# Croc (54B) : suivi des animations

Tenu par la discussion `anim-croc`. Une section par étape. Règles : `../CONSIGNES.md`.

## Étape 1 : mains et port — VALIDÉE : B (27/12/2026)

Déjà dit par l'utilisateur avant cette étape : « la A mais faut que la main aille plus bas chercher la poignée qu'on a créée sur l'arme et fais pareil pour les prochaines », puis « j'ai besoin de les voir dans roblox studio pour te dire ».

Les 4 variantes (toutes : pose de l'Olympia, main gauche sur l'attache `MainGauche`) :

- **A** État actuel : main à plat sous la poignée cordée, doigts dans la pose du jeu, arme basse (main droite sous l'écran).
- **B** Poigne serrée : même place à l'écran ; main recalée de 0,06 vers l'arrière pour être centrée sur la corde, 0,06 sous l'attache, doigts refermés autour.
- **C** Arme remontée : prise de B ; arme 0,2 plus haut et un peu vers le centre : la main droite se voit sur le col de crosse, le tambour est entier au-dessus du bandeau.
- **D** Arme penchée : prise de B ; arme roulée de 14° (côté gauche et tambour tournés vers le joueur), remontée de 0,12, coude gauche sorti (l'avant-bras vient de la gauche).

Planches : `planches/planche-mains-1.png` (vue du joueur, banc), `planches/planche-mains-1-pres.png` (mains de près), `planches/planche-mains-1-jeu.png` (en jeu). Captures dans `planches/mains/`.

Mon avis donné : D (le tambour, pièce vedette, se lit le mieux ; main droite visible).

Essayé en jeu le 27/12 : les 4 variantes s'affichent avec la touche 0, un tir et une recharge en D, console propre. Module poussé dans Studio (pas sauvé : c'est le chef Studio qui sauve).

Choix de l'utilisateur : **B** (son mot exact : « b », le 27/12 vers 20 h, après son essai). Après les planches il a répondu : « j'ai besoin de visuel directement dans roblox studio que je puisse essayer et voir dans le jeu dit le aussi au autre disscution ». Relayé au chef Studio et aux 6 autres discussions d'animations. Il juge en jeu : les planches ne suffisent pas.

À vérifier ensuite : la visée et la recharge avec la tenue choisie (une arme remontée ou penchée change ce qui cache la cible) ; en jeu le bandeau « Clic droit · Viser » coupe le bas de l'arme en A et B.

## Notes pour les étapes suivantes

- En visée, le nuage blanc de bouche couvre le centre : effet, à signaler au chef Studio à l'étape visée.
- Recharge : 2,6 s côté serveur (proposition). Idée du FINI.md : le tambour sort vers le bas ou le côté. Groupe `Tambour` déjà déclaré dans le module.
- Banc : après `B.tourner`, la capture rate une fois sur deux (caméra remise droite) ; refaire `B.tourner` 3 ou 4 fois avec `task.wait(0.15)` avant de capturer.
- En jeu, `AnimVarianteLS` posé juste après `ArmeVoulueLS` change le titre mais pas la pose : passer par la touche 0.
- 27/12, 20 h : consignes § 9 à 12 lues (fenêtre 2 = banc seulement avec `banc2.ps1` ; recul à ressort pour l'étape tir ; dix règles d'animation à appliquer dès l'étape 2 ; aucun plugin). Variantes de mains relues avec la règle 7 : B, C, D ont les doigts refermés sur la corde, A garde la pose du jeu ; rien à changer avant le choix.
- 27/12 : l'utilisateur jouait dans la fenêtre « Armes test » (pas d'animations là-bas) ; je lui ai indiqué la fenêtre « LASTSTAND-copie ».

## Étape 2 : sortie et rangement — VALIDÉE : C (27/12/2026)

Tenue de base : mains B (arme basse, main droite sous l'écran). Durées et instant « prêt à tirer » : des propositions.

- **A** Montée franche : monte d'en bas, dépasse un peu, se pose ; main gauche après l'arme. 0,62 s, prêt à 0,46 s. Rangement vers le bas.
- **B** Par le côté : arrive de la droite, couchée, tambour face au joueur, se redresse dans la main. 0,74 s, prêt à 0,58 s. Rangement vers la droite.
- **C** Croc au ciel : descend de l'épaule bouche en l'air, un temps d'arrêt, tombe dans la main gauche. 1,0 s, prêt à 0,84 s. Rangement sur l'épaule.
- **D** Tambour lancé : monte penchée, la main gauche fait tourner le tambour d'un tour, les volants démarrent, puis prise. 1,05 s, prêt à 0,86 s. Rangement vers le bas.

Planche montrée (captures en jeu, 5 instants par variante, le dernier = rangement) : `planches/planche-sortie-1.png`, captures dans `planches/sortie/`.

Contrôles : par les nombres sur le banc de la fenêtre 2 (aucune erreur, départ hors écran, arrivée dans la prise B) ; en jeu dans la fenêtre 1 à 20 h 45 (4 variantes figées avec `AnimFigeLS`, console propre). Module poussé et sauvé par le chef Studio (20 h 40, même version).

Mon avis donné : B (montre le tambour, rapide, ne bouche pas la vue) ; C ou D pourraient servir de « première prise en main » à l'étape 7.

Défauts vus sur les images, pas corrigés : en C la main gauche attend devant le tambour (instants 0,15 à 0,40 s) et l'arme couvre le tiers droit de l'écran ; en D le gant cache le tambour à l'instant où il le lance (0,40 s). Mouvement jamais vu en continu (seulement des instants figés) : rythme, dépassements et rotation du tambour à vérifier au ralenti.

Choix de l'utilisateur : **C**, « Croc au ciel ». Ses mots exacts : « c ». Écrit dans `choix.sortie`.

Retouches de C après son choix (annoncées avant : « je corrige ces défauts si tu prends C ou D ») : pose dressée `CIEL` plus à droite et plus loin (bouche à l'écran de (0,46 ; 0,6) à (0,53 ; 0,44)) ; main gauche qui attend en bas (`GUET`), plus devant le tambour (main (0,21 ; -0,73), tambour (0,49 ; -0,35)). Vérifié par les nombres sur le banc de la fenêtre 2 ; à revoir en image en jeu.

## Étape 3 : recharge — VALIDÉE : D (28/12/2026)

Durée 2,6 s (celle du serveur, une proposition). Pas de `rechargerVide` pour l'instant (jamais essayé par le moteur) : à voir à l'étape 8.

- **A · Par le bas** : l'arme se relève et roule, la main prend le tambour par dessous, quart de tour, le sort par le bas de l'écran, en remonte un neuf, le claque, le verrouille.
- **B · Barillet** : le tambour sort sur le côté gauche, la main le lance (deux tours, les mains de zombie tournent à vue), puis le reclaque de la paume.
- **C · Remontoir** : pas d'échange. La main reste sous le tambour et le remonte de trois crans (un tiers de tour chacun) ; à chaque cran volants et bielles repartent, les chiens tombés se réarment. (Première version « Manivelle », main sur le volant arrière : abandonnée, le gant bouchait tout l'arrière de l'arme en jeu.)
- **D · Croc au ciel** : reprend la sortie validée. Arme dressée, la main tape le tambour, il tombe tout seul hors de l'écran, le neuf est claqué par dessous, puis l'arme retombe dans la main.

Contrôle sur le banc de la fenêtre 2 (22 h 30) : aucune erreur sur les 4 variantes, 10 instants chacune ; tambour hors écran pendant l'échange (A : y = -1,30 ; D : y = -1,31) ; retour exact au repos. **La fenêtre 2 ne rend pas d'image** (capture en échec 3 fois, fenêtre sans doute réduite) : rien vu en image sur le banc, tout se juge sur les captures en jeu.

À surveiller sur les images : en A la paume est juste sous le bord bas gauche du tambour ; en B la main passe devant le tambour 0,1 s pendant le lancer ; en C la main est entre l'œil et le volant ; sens de rotation des chiens et des volants jamais vu.

Planche montrée (captures en jeu, 5 instants par variante) : `planches/planche-recharge-1.png`, captures dans `planches/recharge/`. Deux passages en jeu (22 h 50 : A, B, D et sortie C corrigée ; 23 h 02 : C refaite), console propre les deux fois. La ligne C a des gants d'une autre couleur : autre personnage tiré au sort à la seconde partie.

Sortie C corrigée vue en jeu (`planches/sortie/C-corrigee.jpg`) : tambour dégagé, main en dessous.

Mon avis donné : D (reprend la sortie qu'il a choisie, la main de zombie est en plein écran au claquement) ; A si on veut la plus lisible.

Pas vérifié : le mouvement en continu (rythme, tours du tambour en B, chute en D), le sens de rotation des volants et des chiens, la recharge jouée par la touche R avec la vraie durée du serveur.

Module poussé à 23 h 02 (17925 caractères), à sauver par le chef Studio.

Choix de l'utilisateur pour la recharge : **D**, « Croc au ciel ». Ses mots exacts : « La D » (après la planche et la vidéo). Écrit dans `choix.recharge`.

Vidéo des 4 recharges en mouvement, filmée en jeu par le chef Studio (23 h 51) : `planches/video-recharge.mp4` (29 s, A, B, C, D, chacune deux fois, geste seul à la touche 7). Montrée à l'utilisateur. Ni le chef ni moi n'avons pu la visionner : son contenu n'est pas vérifié.

## Étape 4 : recul et geste au tir — VALIDÉE : D (28/12/2026)

L'effet de tir anime déjà chiens, volants, détentes et tambour (un canon après l'autre) : les variantes ne règlent que le recul (ressort, CONSIGNES § 10) et le geste des mains.

- **A · Sec et lourd** : recule droit (0,14), lève de 5°, revient net ; la main gauche se crispe.
- **B · Ruade** : la bouche monte de 10°, l'arme roule de 7° et rebondit ; la main gauche glisse.
- **C · Morsure** : coup droit vers le joueur (0,22), presque pas de montée, puis le croc replonge de 3° vers l'avant.
- **D · Une-deux** : `tirs` alternés, un coup jette l'arme à droite (tourne -4°, roule -6°), le suivant à gauche.

Contrôle sur le banc de la fenêtre 2 (00 h 12, nombres : 2 coups par variante simulés image par image) : aucune erreur, alternance de D confirmée (premier essai des `tirs` multiples), retour exact à zéro ; une image du banc vue (B au sommet). En jeu (00 h 13) : 5 captures figées (`ressort:1`, `tir:t`), une vidéo de 17 s des 4 variantes en tir de démonstration (4 coups chacune), console propre.

Planche : `planches/planche-tir-1.png` ; vidéo : `planches/video-tir.mp4` (17 s, A, B, C, D dans l'ordre, 265 images perdues à l'enregistrement d'après le manifeste). **Je n'ai pas pu visionner la vidéo.**

Mon avis donné : D, si le côté du coup correspond bien au canon qui tire (pas vérifié) ; sinon A.

Pas vérifié : le mouvement réel du ressort en jeu (seulement figé au sommet), l'accord entre l'alternance de D et le canon qui tire dans l'effet, le recul en visée (`enVisee`), le tir réel au clic avec munitions.

Module poussé à 00 h 13 (20660 caractères), à sauver par le chef Studio.

Choix de l'utilisateur pour le tir : **D**, « Une-deux ». Ses mots exacts : « Le D » (après la vidéo et la planche). Écrit dans `choix.tir`.
