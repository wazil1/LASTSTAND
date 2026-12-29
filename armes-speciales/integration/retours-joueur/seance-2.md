# Retour joueur — séance 2 (27/12/2026) : les armes spéciales dans le jeu

> **Note du 29/12/2026.** Le Chalumeau (57B, base et amélioré) a été abandonné par l'auteur et retiré du dépôt. Ce texte le cite encore, tel qu'il a été écrit : les fichiers `57B-…` dont il parle n'existent plus ici. Il reste six armes et sept modèles.

Copie `LASTSTAND-copie.rbxl`, Cap Azur, une partie de 7 min en mode d'essai (touche 9), 10 éliminations, puis mort volontaire arme spéciale en main. Captures : `seance-2-captures/`.

## Limites de mon test

- Je ne vise pas à la souris : la vue ne tourne qu'aux flèches gauche/droite, par sauts d'environ 100 à 250 px. Je n'ai jamais pu viser en hauteur ni poser le viseur finement sur une cible. Mes jugements de précision viennent des cas où un ennemi s'est trouvé sur le viseur ou juste à côté.
- Vague 1 non terminée (10 hostiles restants, faute de visée) : **passage de vague et boutique d'entracte non testés**.
- Après la mort, mes clics ne passent pas sur « Voir le bilan » ni « Rejouer » (alors que le clic sur « Lancer la partie » dans le hub est passé). Entrée passe « Voir le bilan ». **Rejouer après une mort non testé.** À vérifier à la main : la souris est-elle bien libérée sur les écrans de fin ?
- Pas de son dans mes captures.

## Ce qui a changé depuis la séance 1 (vu en jeu)

- Le gros compteur montre l'arme spéciale tenue (nom + munitions + « ∞ ») : réglé (capture 01).
- La ligne d'aide verte est en bas, sous le compteur, et ne gêne plus.
- Caténaire : arcs épais et brillants, avec une branche vers un voisin : très net progrès (capture 05).
- Visée au clic droit : zoom et point blanc, l'arme remonte vers le centre (captures 04, 06, 17).
- Mort arme spéciale en main : écran de fin propre, aucune arme qui traîne (capture 25).
- Console : aucune erreur.

## Classement, de la mieux intégrée à la moins bien

Pour chaque arme : ce que j'ai fait, ce que j'ai vu, la première chose à changer.

**1. Caténaire** — tir à la hanche puis en visée sur un groupe à 10-15 m. Arcs lisibles jusqu'à la cible, croix de touche sur le viseur, « TÊTE · ÉLIMINATION ». Taille à l'écran proche du M4A1. C'est la seule qui a l'air finie.
→ À changer en premier : en visée l'arme monte et cache les ennemis à droite du point (capture 06) ; la descendre un peu.

**2. Croc** — tir à la hanche : 2 éliminations, gros nuage blanc. Bonne taille, bon modèle.
→ À changer en premier : en visée le nuage blanc de bouche couvre tout le centre, juste sous le point (capture 08) ; je ne vois plus ce que je vise pendant le tir.

**3. Azote** — tir à la hanche et tenu 3,5 s. Beau modèle, éclat de givre lisible à la bouche. Tir tenu 3,5 s avec un ennemi à ~100 px à droite du viseur : aucune touche, donc l'arme touche bien seulement là où on vise.
→ À changer en premier : je n'ai jamais vu la teinte bleu gel. Les cibles touchées meurent et disparaissent tout de suite ; un ennemi gelé qui reste une seconde serait la signature de l'arme. Ensuite : le nuage de bouche cache la zone à droite du viseur (capture 24).

**4. Patin** — 5 coups, puis recharge automatique (« RECHARGE · PATIN », compteur orange à 0, revenu à 5 en moins de 3 s) : clair. Un seul clic a fait 3 éliminations alignées (capture 03) : arme forte et identifiable.
→ À changer en premier : aucun projectile, aucun trait, aucun impact visible, que ça touche ou non (captures 01-03). Je ne comprends ce que fait l'arme que par le compteur d'éliminations. Ensuite : arme très longue, elle traverse l'ennemi collé à moi.

**5. Gyroscope** — un tir sur un ennemi collé : éliminé. En ancienne tenue l'arme couvre le quart droit de l'écran, et la moitié droite en visée (captures 16, 17). En tenue proposée (touche 7) elle est nettement plus petite et basse : là elle va (capture 23).
→ À changer en premier : garder la tenue proposée. Ensuite : un clic court part en 2 coups (compteur 8→6, 4→2), on gaspille ; et un petit anneau blanc reste affiché près du viseur après le tir.

**6. Gyroscope +** — tir dans le vide : rien à l'écran, ni anneau, ni projectile, ni impact (capture 18), compteur 10→8. À l'œil je ne la distingue presque pas du Gyroscope (un peu plus d'étincelles violettes), et je n'ai pas senti de différence de puissance.
→ À changer en premier : qu'on voie le tir même quand il rate, et qu'elle se distingue du Gyroscope au premier regard.

**7. Bonbonne** — ancienne tenue : minuscule, on dirait que c'est l'ennemi d'en face qui la tient (capture 11). Tenue proposée : grande, haute, le tuyau se voit, beaucoup mieux (capture 21). 5 fléchettes à côté d'une tête à 2 m : aucune touche (normal, je visais à côté). Une touche ensuite : élimination, nuage vert au sol et voisin teinté vert (capture 12), lisible.
→ À changer en premier : garder la tenue proposée. Ensuite : la fléchette ne se voit pas en vol.

**8. Chalumeau +** — buse bleuie par la chaleur : bonne idée, on la distingue du Chalumeau (capture 15). Flamme tenue ~2,4 s, viseur sur le visage d'un ennemi à bout portant : il prend une teinte orange pendant la flamme, la teinte part dès que j'arrête, il ne meurt pas.
→ À changer en premier : la flamme est une petite boule au bout du tube ; elle doit aller jusqu'à la cible.

**9. Chalumeau** — même ennemi, ~2 s de flamme à bout portant juste avant : pas mort non plus. Avec le Chalumeau + ensuite, ça fait plus de 4 s de feu sur lui sans le tuer, alors que les 7 autres armes tuent en un coup. Gros tube gris lisse, sans détail, qui ne ressemble à aucune autre arme du jeu (capture 13) ; mieux en tenue proposée (capture 22).
→ À changer en premier : la puissance ressentie. C'est la seule arme spéciale avec laquelle je me sens désarmé. Ensuite : la flamme, puis l'aspect du tube.

## Changement d'arme

- 6 : fait le tour des 9 et revient au Patin après le Gyroscope + : OK.
- 6 pendant un tir tenu (Patin → Caténaire) : l'arme change, pas de tir fantôme, pas de blocage : OK.
- R puis 1 tout de suite : M4A1 sort avec 30/150 intact ; 2 : M9 15/75 ; 5 : je retrouve la Caténaire, la dernière tenue : OK (captures 19, 20).
- Molette : retour au M4A1 : OK.
- 5 trois fois de suite (sortir, ranger, sortir) : OK.
- Non testé : 6 ou 1 exactement pendant une recharge automatique en cours.

## Compteur et munitions

- Lisible et juste pour chaque arme. Le compteur passe en jaune à 1 et en orange à 0 : bien.
- En visée, le nom de l'arme disparaît du compteur (il ne reste que « 5 / ∞ ») : sans gravité.
- L'en-tête « 5 / PATIN » : le « 5 » est le numéro de touche, mais posé juste au-dessus des munitions il se lit comme un chargeur de 5.
- Un clic court consomme plusieurs munitions sur Azote (4→1 vu une fois) et Gyroscope (2 par clic) : cadence trop rapide pour des armes à petit chargeur.
- PV affichés « 100000… » coupés en mode d'essai : sans gravité, c'est un mode d'essai.

## À côté des armes normales

- Taille : le M4A1 et le M9 occupent le bas-centre, modestement (captures 19, 20). Caténaire, Croc, Azote sont dans la même famille. Patin plus long. Gyroscope, Chalumeau et Bonbonne ne vont qu'en tenue proposée.
- Sensation : avec le recul activé (touche 8) je n'ai pas vu de différence sur mes captures ; à juger en mouvement par quelqu'un qui joue en vrai.
- Ambiance : décor d'aérogare réaliste et soldats en noir d'un côté, armes à bobines, anneaux et fioles de l'autre. Les armes ont l'air de venir d'un autre jeu. Ce n'est pas un défaut si c'est voulu (armes « miracle » rares), mais il faut que le jeu le raconte : comment on les obtient, pourquoi elles sont là.
- Puissance : 7 armes sur 9 tuent en un coup à la vague 1, à munitions infinies. À côté d'un M4A1 qui vide 30 balles en 2 s, plus personne ne reprendra l'arme normale.

## Jeu de base, en une ligne

Les ennemis viennent se coller au joueur et restent plantés à 1 m en tirant ; le bilan annonce une mort par « coup de crosse ».
