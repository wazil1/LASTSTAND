# 52C Caténaire : suivi des animations

Tenu par la discussion « anim-catenaire ». Module : `Animations.luau` (même dossier). Consignes : `../CONSIGNES.md`.

## Étape 1 : mains et port (`mains`) — VALIDÉE : B (27/12/2026)

Planche en jeu (prise par le chef Studio, module 1805 octets, sauvé) : `planches/mains-jeu.png`, captures brutes dans `planches/mains-jeu/`.

| Variante | Nom en jeu | Ce qu'elle fait |
|---|---|---|
| A | État actuel : poing fermé sur le transformateur | pose du M4A1 à droite, poing du Striker à gauche sur l'attache `MainGauche`, `bas = 0` |
| B | Main à plat sous le transformateur, bras de côté | main gauche à plat (pose du M4A1), paume sous la cuve (`bas = -0.03`), coude sorti à gauche : l'avant-bras arrive de côté |
| C | Prise courte sous le bloc 72 V | main gauche à plat, reculée de 0,2 stud et plus basse, sous le bloc « 72 V », coude rentré |
| D | Arme relevée, les deux mains visibles | main gauche de B (coude moins sorti) ; arme montée de 0,22 stud, penchée de 8° |

Vu au banc de la fenêtre 2 (vue de côté et vue du joueur agrandie), le 27/12 :

- A : le poing se referme sur la cuve du transformateur et la cache ; le pouce monte devant la petite dynamo.
- B : la cuve est tenue dans le creux de la main ; le talon de la main et le pouce couvrent le bas de sa face gauche.
- C : seule variante où la cuve reste entièrement visible ; en jeu la main gauche ne se voit presque pas.
- D : main droite visible dans la crosse évidée, dynamos et fusibles face au joueur. L'arme prend plus de place à l'écran.
- La main (taille 1) est plus large que la cuve : les doigts dépassent un peu devant, sous le bras bas du pantographe.

Mon avis donné : D ; B s'il voulait garder la place actuelle de l'arme à l'écran (il avait dit de cette place : « ca me va »).

Choix de l'utilisateur : **B**. Ses mots exacts : « La B ». Écrit dans `choix.mains`.

Pas vérifié par moi : la console pendant les captures en jeu de cette étape (prises par le chef Studio) ; les mains en mouvement (marche, visée).

## Étape 2 : sortie et rangement (`sortie`) — VALIDÉE : C (28/12/2026)

Tenue de base : mains B. Durées et instant « prêt à tirer » : des propositions.

| Variante | Nom en jeu | Ce qu'elle fait | Durée | Prêt | Rangement |
|---|---|---|---|---|---|
| A | Montée franche : d'en bas, courte et lourde | monte d'en bas, dépasse un peu, s'affaisse, se pose ; la main gauche arrive après l'arme | 0,66 s | 0,50 s | vers le bas, 0,44 s |
| B | Pantographe : les griffes se déploient à l'arrivée | monte de profil (bouche vers la gauche), griffes fermées ; les deux bras s'ouvrent d'un coup de ressort (le bas 0,02 s après le haut), l'arme tressaute, puis se remet dans l'axe | 0,90 s | 0,80 s | les griffes se referment puis l'arme descend, 0,56 s |
| C | Mise sous tension : l'interrupteur lance les dynamos | arrive par la droite, se présente face gauche vers le joueur ; l'index (venu par dessous) bascule l'interrupteur ; la grande dynamo fait 2 tours, la petite 3 dans l'autre sens ; l'arme se pose dans la main | 1,20 s | 1,02 s | l'index coupe l'interrupteur, l'arme part à droite, 0,62 s |
| D | De l'épaule : elle tombe de tout son poids dans la main | descend de l'épaule bouche au ciel, un temps d'arrêt, tombe dans la main gauche ; les dynamos tournent d'un cran sous le choc et reviennent | 1,00 s | 0,84 s | remonte sur l'épaule, 0,52 s |

Planche montrée (captures en jeu, 5 instants par variante, le dernier = rangement) : `planches/sortie-jeu.png` ; captures brutes dans `planches/sortie/` ; plan dans `planches/plan-sortie-jeu.json`.

Contrôles faits le 27/12 vers 23 h :

- Banc de la fenêtre 2 : les 8 gestes joués en 9 instants chacun sans erreur ; à t = 0 de chaque sortie et à la fin de chaque rangement, aucune pièce de l'arme dans l'écran (compté par les nombres) ; instants clés de B, C, D regardés en image.
- En jeu, fenêtre 1 (module poussé, 10908 octets, signalé « à sauver » au chef Studio à 23 h 10) : 23 instants figés avec `AnimFigeLS` en deux parties, console sans erreur. Instants de la planche : A 0,20 / 0,32 / 0,48 / 0,66 puis rangement 0,33 ; B 0,20 / 0,50 / 0,60 / 0,90 puis 0,38 ; C 0,30 / 0,52 / 0,80 / 1,20 puis 0,45 ; D 0,30 / 0,55 / 0,72 / 1,00 puis 0,30. Les éclairs entre les griffes et sur les dynamos viennent de l'effet de l'arme, pas du geste.

Pas vérifié : le mouvement en continu (seulement des instants figés) : rythme, dépassements, démarrage des dynamos en C ; le sens de bascule de l'interrupteur en C (angle de départ -40°, jamais vu de près) ; le rangement de C (l'index sur l'interrupteur) vu seulement sur un instant.

Défauts vus sur les images, pas corrigés : en jeu, les griffes fermées puis ouvertes de B se distinguent moins bien que sur le banc (pièces fines, éclairs de l'effet par-dessus) ; en C la main gauche tendue vers l'interrupteur couvre le bas de la crosse ; en D l'arme dressée couvre le quart droit de l'écran pendant 0,4 s.

Vidéo en jeu filmée par le chef Studio (27/12, 23 h 51) : `planches/video-sortie.mp4` (28 s, vitesse normale, A, B, C, D à la suite, chacune deux fois avec rangement puis sortie). Montrée à l'utilisateur. Ni le chef ni moi ne l'avons visionnée : le mouvement en continu reste non vérifié de notre côté.

Remarque du chef Studio (rien de tranché) : la D « de l'épaule » ressemble à la sortie B déjà choisie pour l'Azote ; garder de la variété entre les armes. Dite à l'utilisateur.

Mon avis donné : C (elle raconte l'arme : interrupteur puis dynamos), ou B s'il la trouvait trop longue en combat.

Choix de l'utilisateur : **C**, « Mise sous tension ». Ses mots exacts : « La C » (après la planche et la vidéo). Écrit dans `choix.sortie`.

## Défauts à traiter plus tard

- Visée : l'arme cache les ennemis à droite du point (étape 5).
- Main droite sous le bord de l'écran et sous le bandeau « Clic droit · Viser ».
- Recharge : 2,2 s côté serveur (proposition).
- Banc de la fenêtre 2 : très sombre sans lampes ; j'ajoute des lampes dans le dossier `BANC_ANIMATIONS` (enlevées par `ranger`). `B.tourner` doit être appelé dans le même appel que `B.montrer`, sinon la caméra revient ailleurs. Jouer beaucoup d'instants : `B.montrer` une fois puis `B.aller(clip, t)` (un `B.montrer` par instant dépasse 90 s).
