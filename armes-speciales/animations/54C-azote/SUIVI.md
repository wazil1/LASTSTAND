# Azote (54C) : suivi des animations

Tenu par la discussion `anim-azote`. Une section par étape. Règles : `../CONSIGNES.md`.

## Étape 1 : mains et port — VALIDÉE : B (27/12/2026)

Les 4 variantes (toutes : pose de l'AUG, main gauche sur l'attache `MainGauche`, `bas = 0`) :

- **A** État d'avant : main gauche presque droite (14°), pas penchée comme la poignée.
- **B** Pleine poigne sur la corde : main penchée de 34° comme la poignée (`gr = V(-20, 0, 0)`), creux de la main ramené sur l'axe de la poignée, au milieu de la corde, doigts serrés (0,35). Arme à la même place.
- **C** Prise basse au pommeau : main penchée, 0,13 stud plus bas le long de la poignée, pouce levé, coude écarté à gauche.
- **D** Arme remontée : main penchée ; arme 0,17 plus haut et un peu tournée, pour voir la main droite.

Mon avis donné : B, « sur le papier seulement ».

Choix de l'utilisateur : **B** (ses mots : « Je garde la B », le 27/12 vers 20 h 15).

Ce qui a été vérifié : module sans erreur sur le banc de la fenêtre 2 (contrôle du chef Studio, par les nombres) ; angle de la main calculé dans Studio (la pose de l'AUG penche de 14°, la poignée de 34°). Module poussé dans la fenêtre 1 par le chef Studio.

**Pas vérifié par moi** : aucune image (ni banc ni jeu) : les deux fenêtres Studio étaient en Play, c'était l'utilisateur. À contrôler en image dès qu'une fenêtre est libre : doigts autour de la corde, main qui ne traverse pas la poignée.

## Notes pour les étapes suivantes

- Pièces mobiles du modèle (Motor6D) : `Vilebrequin` (volant des deux côtés, une seule pièce, axe X), `Piston_Avant`, `Piston_Arriere`, `Aiguille`, `Aiguille_Gauche`, `Detente`. Pas d'engrenage à part. Les aiguilles ne sont animées par aucun effet : elles sont à nous.
- Le module d'effets fait déjà tourner volant et pistons au tir (par `Transform`) : même sens et même course repris dans la fonction `compresseur` du module.
- En visée, le nuage cache la zone à droite du point ; un clic court tire plusieurs coups ; teinte de gel sur les ennemis jamais vue : à signaler au chef Studio aux étapes tir et visée.
- Recharge : 2 s côté serveur (proposition).

## Étape 2 : sortie et rangement — VALIDÉE : B (27/12/2026)

Choix de l'utilisateur, ses mots : « b » (réponse à « Quelle sortie tu gardes pour l'Azote ? », après la planche). Mon avis était C ; il a pris B (de l'épaule). Noté dans le module : `choix.sortie = "B"`, `etape = "recharge"`.

Planche montrée : `planches/sortie-jeu-1.png` (captures prises en jeu, fenêtre 1, une ligne par variante, 5 instants). Mon avis donné : C, parce qu'elle montre la pièce vedette (le compresseur) ; D si on veut du rapide.

Vérifié en jeu : les 4 sorties se jouent et se figent (`AnimFigeLS`), console sans erreur aux deux passages (20 h 46 et 22 h 58), module poussé (9994) et sauvé par le Chef Studio.
Pas vérifié : les 4 rangements en image (seulement en chiffres au banc, sans erreur) ; le geste en mouvement à vitesse réelle (seulement des instants figés) ; la prise des doigts de près.

Tenue de base : mains B. Durées et instant « prêt à tirer » : des propositions.

- **A** Montée lourde : d'en bas, sobre, léger affaissement à l'arrivée. 0,7 s, prêt à 0,52 s. Rangement vers le bas.
- **B** De l'épaule : pointe au ciel, un temps d'arrêt, tombe dans la main gauche, l'aiguille tressaute. 1,0 s, prêt à 0,84 s. Rangement sur l'épaule.
- **C** Compresseur lancé : l'arme monte couchée, la main gauche lance le volant (3 tours qui ralentissent), les pistons partent, l'aiguille monte, puis prise de la poignée. 1,35 s, prêt à 1,15 s. Rangement : un tour à l'envers, la pression retombe. Reprise le 27/12 : dans la première version la main cachait le compresseur vu du joueur ; maintenant la main donne son coup puis s'écarte en bas à gauche (0,64 à 0,92 s) et l'arme reste présentée, compresseur bien visible (vu au banc, fenêtre 2).
- **D** Coup de harpon : ramenée contre la hanche, pique droit devant, revient se caler. 0,56 s, prêt à 0,42 s. Rangement : retirée d'un coup vers l'arrière.

## Étape 3 : recharge — VALIDÉE : B (28/12/2026)

Choix de l'utilisateur, ses mots : « Je garde la B » (28/12/2026, après la planche et la vidéo). Noté dans le module : `choix.recharge = "B"`, `etape = "tir"`.

Durée : 2 s côté serveur (proposition), le moteur étire le geste à cette durée. Tenue de base : mains B. Dans les 4 variantes, les aiguilles tombent au début (pression vide) et remontent pendant le geste : aucun effet ne les anime, c'est le geste qui le fait.

- **A** Deux secousses : aucune main ne lâche l'arme ; elle se lève couchée (compresseur vers le joueur) et reçoit deux secousses sèches vers le bas ; à chacune le volant fait un demi-tour, les aiguilles remontent d'un cran. La plus sobre.
- **B** Cartouche d'azote : l'arme se dresse pointe au ciel (comme la sortie choisie), le dessus vers le joueur ; un coup de pouce au cul du réservoir, la cartouche bleue éteinte tombe par le bas ; la main gauche enfile la neuve par dessous et la claque ; le volant repart d'un tour. Le liquide du réservoir (`Azote_Reservoir`) est caché pendant l'échange et deux doubles (`CartoucheVide`, `CartoucheNeuve`) jouent la cartouche : le modèle n'est pas modifié.
- **C** Une tape : l'arme se couche, une tape du plat de la main sous le volant, le compresseur s'emballe seul (5 tours qui ralentissent), l'arme tremble.
- **D** Manivelle : pointe au ciel, la main gauche donne deux tours de manivelle au volant, il finit seul, l'arme retombe dans la main.

Idées écartées au banc : robinet des bouteilles (la main cache tout, le robinet est trop petit et trop près de la caméra) ; cartouche sortie par la crosse, pointe en bas (la crosse et le bras bouchent l'écran).

Vérifié au banc (fenêtre 2, 23 h 14) : les 4 gestes passent de 0 à 2 s sans erreur ; A, B, C, D regardés en image à plusieurs instants. Pas encore vérifié : en jeu ; la recharge vraie (touche R, durée étirée par le serveur) ; `evenements` non utilisés.

Planche montrée : `planches/recharge-jeu-1.png` (captures prises en jeu, fenêtre 1, 5 instants par variante). Mon avis donné : B, qui montre le réservoir bleu et rappelle la sortie choisie ; A si on veut du sobre.

Vérifié en jeu (23 h 20 à 23 h 23) : module poussé (`54C-azote 22327 ok`) ; les 4 recharges se figent à tous les instants demandés ; vraie recharge essayée avec la variante B (un tir, 12 → 11, touche R, « RECHARGE » affiché, geste joué, retour à 12) ; console sans erreur ; partie arrêtée, tour rendu. Un clic court n'a tiré qu'un coup cette fois.
Pas vérifié : la vraie recharge (touche R) des variantes A, C et D, seulement figées ; le geste en mouvement à vitesse réelle vu d'un œil humain ; en B, à 1,12 s, on voit la cartouche neuve arriver par le bas mais pas encore la main (elle est sous le bord de l'écran).

Vidéo montrée (27/12, 23 h 55) : `planches/video-recharge.mp4`, filmée en jeu par le Chef Studio (26 s, vitesse normale, A, B, C, D à la suite, chacune deux fois). Ni lui ni moi ne l'avons visionnée : seule son existence est vérifiée (39 Mo). Le module (22327) est sauvé par le Chef Studio.

## Étape 4 : tir — VALIDÉE : C (28/12/2026)

Choix de l'utilisateur, son mot : « c » (mon avis était B). Noté : `choix.tir = "C"`, `etape = "visee"`.

Cadence 0,3 s côté serveur (proposition). Le volant, les pistons et la détente sont déjà animés par le module d'effets à chaque coup : le geste n'ajoute que le recul de l'arme, la main gauche qui serre et les aiguilles qui tressautent (aucun effet ne les anime).

- **A** Sec : ressort raide et très amorti (0,07 en arrière, 2,5° de pointe), revient net sans dépasser. En visée : moitié.
- **B** Coup de bélier : ressort mou (0,13 en arrière, 5°), retour lent, les coups rapprochés s'additionnent. En visée : 0,6.
- **C** Harpon : pas de ressort, un clip : l'arme pique d'abord en avant (0,06), puis recule plus loin (0,075, 3°). En visée : moitié.
- **D** Frisson : petit recul, mais l'arme vrille (5° de roulis) et vibre après chaque coup (ressort peu amorti). En visée : 0,4.

Défauts d'effets à signaler au Chef Studio à cette étape : un clic court tire parfois plusieurs coups (vu une seule fois sur deux essais : le 27/12 à 23 h 22, un clic n'a tiré qu'un coup) ; teinte de gel sur les ennemis jamais vue.

Montré : planche `planches/tir-jeu-1.png` (captures en jeu, repos et sommet du recul) et vidéo `planches/video-tir.mp4` (41 Mo, vitesse normale, A, B, C, D à la suite, chaque variante jouée deux fois, 4 coups par passage). Mon avis donné : B.

Vérifié : banc de la fenêtre 2 sans erreur (4 variantes, clip `tir` de 0 à 0,28 s et ressort) ; module poussé (`54C-azote 25405 ok`, à sauver) ; en jeu les 4 variantes se figent, console sans erreur, partie arrêtée, tour rendu à 0 h 31. Premier essai du ressort en jeu pour l'Azote : aucune erreur.
Pas vérifié : la vidéo n'a pas été visionnée (je ne peux pas lire un .mp4) ; sur les images figées les 4 reculs se ressemblent beaucoup, la différence est dans le mouvement ; le vrai tir au clic et le tir en visée n'ont pas été essayés à cette étape.
Incident : au premier lancement, la touche 9 a été pressée deux fois (sans mort coupé), le personnage est mort ; partie relancée.
