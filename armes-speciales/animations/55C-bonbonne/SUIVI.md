# Bonbonne (55C) : suivi des animations

Sarbacane sans poignée, sans détente, sans crosse. Les gants ne cachent ni la bouteille ni l'anneau de fléchettes.
Module : `Animations.luau` (ce dossier). Planches : `planches/`.

## Étape 1 : mains et port : VALIDÉE, prise C

Les quatre prises gardent la place de l'arme à l'écran validée par l'utilisateur (`PLACE` dans le module).

| | Prise | Taille des mains | Réglages |
|---|---|---|---|
| A | État actuel : deux petites mains sous le tube, aux deux attaches | 0,6 | poses du jeu (M4A1 à droite, Olympia à gauche), sans retouche |
| B | Vraies mains, poings serrés, aux mêmes endroits | 1 | main droite couchée sur le tube, doigts par-dessus ; main gauche dessous, pouce refermé |
| C | Mains écartées : la droite près de l'embout, la gauche ouverte sous le tube | 0,8 | le tube repose sur les doigts ouverts, le pouce le tient |
| D | Façon sarbacane : deux mains serrées près de l'embout, paumes vers le haut | 0,75 | tout l'avant du tube reste dégagé ; coude droit ramené vers le bas |

- 27/12, 20 h 05 : module **poussé** dans la fenêtre 1 (réponse `ok`, les 4 variantes se chargent). **Pas sauvé** (chef Studio).
- 27/12, 20 h 07 : le chef Studio dit avoir repoussé le module depuis le disque et contrôlé les 4 variantes sans erreur sur le banc de la fenêtre 2 (par les nombres, pas en image).
- Règle du § 0 des consignes : banc et planches dans la fenêtre 2 seulement ; dans la fenêtre 1, pousser et un essai en jeu de moins de 3 minutes si Studio est en Edit.
- **Pas encore vu dans Studio** : au moment du tour, l'utilisateur jouait dans les deux fenêtres. Les réglages viennent d'un calcul hors Studio qui refait les formules du moteur et des gants (contrôlé sur la prise A : même place que la capture du jeu `captures/mains/mains-bonbonne.jpg`).
- `planches/mains-apercu-calcule.png` : aperçu calculé, formes simplifiées. **Ce n'est pas une capture.** La vraie planche (banc) et l'essai en jeu (console) restent à faire.
- 27/12, 20 h 42 : `planches/mains-jeu.png`, captures en jeu prises par le chef Studio (brutes dans `planches/mains-jeu/`). Elles collent à mon calcul. Défaut vu : en B le gant gauche cache un bout de l'anneau et le pied de la bouteille, en C il touche le bas de l'anneau (calcul : anneau visible à 87 % et 93 %).
- 27/12, 22 h 24 : B et C corrigées (main gauche reculée ; B : main droite un peu reculée aussi, pouce moins refermé). Calcul : anneau et bouteille visibles à 100 % pour les quatre. Contrôlées sans erreur au banc de la fenêtre 2 (image presque noire, inutilisable pour juger). **Repoussé dans la fenêtre 1, à sauver.**
- 27/12, vers 22 h 40 : le chef Studio a repris les 4 captures en jeu avec le module corrigé et **sauvé** la place. `planches/mains-jeu.png` refaite (A sous un autre angle que B, C, D ; gants bruns : autre classe jouée). Vu : anneau et bouteille dégagés dans les quatre ; en B les poings restent très gros au premier plan.
- **Reste à faire** : je n'ai pas lu moi-même la console pendant une partie avec la Bonbonne corrigée (mes deux tours de 22 h 23 et 22 h 27 sont tombés sur une partie que je n'avais pas lancée).
- Avis donné à l'utilisateur : C.
- **Choix de l'utilisateur, 27/12 vers 22 h 55 : « La C ».** Écrit dans `choix` du module (`mains = "C"`).

## Étape 4 (faite avant les étapes 2 et 3) : tir : VALIDÉE, geste A

Demande de l'utilisateur, 27/12 vers 22 h 57, juste après son choix des mains : « il faut creer l'animation ou il souffle dedans pour tirer ». Lecture (la mienne) : faire le geste de tir tout de suite ; la sortie et la recharge viennent après. `etape = "tir"` dans le module.

Le geste : l'embout (attache `Souffle`) vient à la bouche, au centre sous le bas de l'écran, le tube droit devant ; coup de souffle ; retour. Cadence du serveur 0,5 s et un geste de tir repart de zéro à chaque coup : 0,48 s au plus.

| | Geste | Durée |
|---|---|---|
| A | Souffle sec : tout droit à la bouche, un temps, le souffle pousse le tube, retour | 0,48 s |
| B | Souffle court : le tube ne fait que la moitié du chemin, vif | 0,40 s |
| C | Coup de fouet : il arrive la gueule levée, puis s'abat sur la cible avec le souffle | 0,48 s |
| D | Le serpent crache : tube roulé (bouteille en vue), recul, puis coup en avant | 0,48 s |

- Réglé par le calcul hors Studio (embout en (0, -0,30, -0,18) devant la caméra avec la prise C), puis vu en jeu : ça colle.
- 27/12, 23 h 04 : module **poussé** dans la fenêtre 1 (`55C-bonbonne 6793 ok`, les 4 gestes se chargent). **À sauver** (chef Studio).
- 27/12, 23 h 04 à 23 h 07 : partie lancée par moi, 17 captures en jeu (gestes figés avec `AnimFigeLS`), puis 6 vrais tirs avec le geste A (munitions 16 → 10). **Console propre** (rien de rouge). Partie arrêtée, tour rendu.
- Planche : `planches/tir-jeu.png` (brutes dans `planches/tir-jeu/`, plan `planches/plan-tir-jeu.json`).
- **Pas fait** : le contrôle au banc de la fenêtre 2 avant de pousser (3 discussions dans la file) ; remplacé par le chargement du module en Edit et l'essai en jeu. Le mouvement lui-même (vitesse, enchaînement à 2 tirs par seconde) n'a pas été regardé au ralenti ni en vidéo : seulement des images figées et une capture pendant un vrai tir.
- Vu : à la bouche, les deux gants prennent beaucoup de place en bas de l'écran ; en C la gueule levée passe sur le point de visée pendant environ 0,1 s ; en D les gants cachent presque tout le tube.
- L'effet fait partir la fléchette 0,10 s après le clic ; le coup de souffle du geste tombe entre 0,12 et 0,16 s.
- Idée pour l'étape visée : clic droit = le tube reste à la bouche, le tir n'est plus que le souffle.
- 27/12, 23 h 16 à 23 h 18 : deuxième partie lancée par moi, vrai tir au ralenti (touche 8) avec le geste A, bouton tenu, 6 tirs (munitions 16 → 10). Console propre. Captures : `planches/tir-jeu/vrai-tir-ralenti-1.jpg` à `-3.jpg`. La brume verte se voit à la gueule.
- **Fléchette en vol, mesurée côté client pendant ces tirs** : elle existe (dossier `workspace.Bonbonne_Effets`, pièce « Flechette », jusqu'à 6 en vol ensemble, transparence 0, vue jusqu'à 233 studs), mais elle mesure 0,030 × 0,023 × 0,168 stud : c'est la fléchette de l'arme tenue en main, à sa petite taille. Elle est donc trop petite pour se voir. Dit au chef Studio (c'est l'effet, pas mon module).
- Toujours pas fait : regarder le mouvement en continu (vidéo). Les trois captures au ralenti montrent le tube en route, à la bouche, puis au retour.
- 27/12, 23 h 23 à 23 h 27 : troisième partie lancée par moi pour les 4 essais de fléchette en vol ajoutés par le chef Studio dans l'effet (attribut `VolFlechetteLS`). Vrais tirs, vitesse normale (pas au ralenti), visée à 233 studs (pas le mur à 20 ou 30 studs demandé : je n'ai pas tourné la caméra). Console propre. Partie arrêtée, tour rendu.
  - Mesures côté client : A 0,023 × 0,030 × 0,168 stud ; B 0,112 × 0,104 × 0,671 ; C taille de A + traînée (largeur 0,12 stud, durée 0,18 s, soit environ 16 studs de long, transparence 0,25, face à la caméra) ; D 0,090 × 0,068 × 0,503 + la même traînée. Les quatre : 6° entre l'axe de la fléchette et le vol (comme l'originale), départ à 3,5 studs devant la caméra, 0,23 sous l'axe du regard.
  - **Vu sur les captures (`planches/vol-jeu.png`, brutes dans `planches/vol-jeu/`) : aucune des quatre ne se voit depuis les yeux du joueur.** Seule la brume verte à la gueule se voit. La fléchette part dans l'axe du regard : elle et sa traînée sont vues par le bout. Limite : une capture par essai pendant un tir tenu, plus un tir isolé pour B, C et D ; pas de vidéo.
- 27/12, 23 h 29 à 23 h 32 : quatrième partie lancée par moi, essais de fléchette **renforcés** par le chef Studio. Vue inclinée de 3,5° vers le muret à 23 studs (réglage de la caméra pendant la partie seulement), tirs isolés à vitesse normale, une capture juste après chaque clic ; un tir de D au ralenti en plus. Console propre. Partie arrêtée, tour rendu. Captures : `planches/vol-jeu-2/`.
  - Mesures côté client : B 0,159 × 0,210 × 1,174 stud, 97 studs/s ; C taille d'origine, 88 studs/s, traînée large 0,40, 0,45 s, lumineuse ; D 0,157 × 0,168 × 1,006, 58 studs/s, même traînée. Départ à 0,21 sous l'axe du regard (le tube est à la bouche quand la fléchette part).
  - **Vu : D se voit nettement** (un trait vert en pointe, de la gueule jusqu'au viseur), à vitesse normale et au ralenti. A, B et C donnent la même image sur mes captures : brume à la gueule, éclat et flaque à l'impact. Pour B et C je ne peux pas conclure : à 23 studs le vol dure 0,26 s et la traînée de C 0,45 s de plus, ma capture arrive après.
  - Le ralenti (touche 8) ne ralentit que mon geste, pas l'effet : au ralenti la fléchette part alors que le tube est encore en route.
  - Pas montré en planche à l'utilisateur (règle du chef : au moins deux essais qui se distinguent).
- 27/12, 23 h 32 à 23 h 34 : cinquième partie lancée par moi, troisième réglage des essais de fléchette par le chef Studio. Mêmes conditions (muret à 23 studs, vitesse normale, tirs isolés, une capture juste après chaque clic). Console propre. Partie arrêtée, tour rendu. Captures : `planches/vol-jeu-3/`.
  - Mesures côté client : A 0,023 × 0,030 × 0,168 stud, 88 studs/s, sans traînée ; B taille d'origine, 55 studs/s, traînée 0,40 de large, 0,45 s ; C 0,157 × 0,168 × 1,006, 90 studs/s, traînée 0,80 s ; D 0,168 × 0,157 × 1,006, 56 studs/s, traînée 0,45 s.
  - **Vu : B et D montrent le même trait vert en pointe, de la gueule au viseur ; on ne peut pas les distinguer** (la fléchette grossie est vue par le bout, seule la traînée se voit). **C ne montre aucun trait**, comme A, malgré sa traînée de 0,8 s.
  - Supposition, pas vérifiée dans le code de l'effet : la traînée disparaît avec la fléchette quand elle est détruite à l'impact. À 90 studs/s l'impact arrive 0,36 s après le clic, avant ma capture ; à 55 studs/s la fléchette vole encore.
  - Pas montré en planche à l'utilisateur : B, C et D ne se distinguent pas (règle du chef). Dit au chef ce qui manque.
- 27/12, 23 h 36 à 23 h 39 : sixième partie lancée par moi, quatrième réglage des essais de fléchette par le chef Studio (taille d'origine partout, traînée qui survit à l'impact). Mêmes conditions (muret à 23 studs, vitesse normale, tirs isolés) ; deux captures par lettre B, C, D (juste après le clic, puis après 0,3 s d'attente), une pour A. Console propre. Partie arrêtée, tour rendu. Captures : `planches/vol-jeu-4/`.
  - Mesures côté client (temps depuis l'apparition de la fléchette) : A 90 studs/s, sans traînée, détruite à 0,23 s ; B 55 studs/s, traînée 0,40 de large, 0,45 s, invisible à 0,38 s, détruite à 0,85 s ; C 89 studs/s, même traînée, invisible à 0,23 s, détruite à 0,71 s ; D 56 studs/s, traînée 0,80 de large, invisible à 0,38 s, détruite à 0,87 s. La correction du chef marche : la traînée finit de s'effacer après l'impact.
  - **Vu (`planches/vol-jeu-4.png`) : A sans trait ; B et C un trait vert fin en pointe, de la gueule au viseur ; D le même trait deux fois plus large.** B et C donnent la même image : ils ne diffèrent que par la vitesse, qu'une image ne montre pas. Sur les captures prises 0,3 s plus tard, le trait a disparu pour les trois, il reste les éclats et la flaque.
  - Limites : l'instant de capture n'est pas le même d'une lettre à l'autre (en B l'arme est déjà revenue au repos, en A, C et D le tube est à la bouche) ; pas de vidéo.
  - Planche montrée à l'utilisateur le 27/12 à 23 h 40, avec mon avis : C (deuxième choix : D). **Choix de l'utilisateur pour la fléchette en vol : C (trait fin, vol rapide).** Ses mots, le 27/12 à 23 h 59, après avoir reçu la planche et les deux vidéos : « Le C », en réponse à la question « Quel trait gardes-tu pour la fléchette en vol de la Bonbonne ? ». Lettre donnée au chef Studio. Le réglage du trait (plus fin, plus vert, fondu au départ) n'est pas décidé. Ce « Le C » ne répond pas à la question du geste de souffle, toujours en attente. C'est le chef Studio qui figera la lettre dans l'effet.
- 27/12, 23 h 51 : le chef Studio a filmé en jeu deux vidéos à vitesse normale, sans pouvoir les visionner : `planches/video-tir.mp4` (26 s, les 4 gestes de souffle, nom de la variante en haut) et `planches/video-flechette.mp4` (28 s, geste A, les 4 traits de fléchette avec une étiquette). Contrôle fait par moi à 23 h 55 : 8 images extraites de chacune (1360 × 624, 30 images/s) ; elles montrent bien le jeu, les noms A, B, D des gestes et les étiquettes « A : sans trait », « B : trait fin, vol lent », « C : trait fin, vol rapide », « D : trait large, vol lent » se lisent. Pas regardées en mouvement, ni par le chef ni par moi. Montrées à l'utilisateur à 23 h 56.
  - Réglage possible de la traînée, proposé par la discussion principale et à lui soumettre après son choix : fondue au départ, plus fine, plus verte (aujourd'hui elle se lit comme un petit triangle clair coupé net en bas). Rien n'est changé.
- 28/12, 0 h 00 : **fléchette en vol, VALIDÉE par l'utilisateur (« Le C ») et figée par le chef Studio** dans l'effet `55C-bonbonne` ; l'essai est retiré (plus d'attribut `VolFlechetteLS`), place sauvée par lui. Réglage pour tous les tirs, d'après son message : taille d'origine, vol à 90 studs/s, traînée verte 0,40 de large et 0,45 s, qui finit de s'effacer après l'impact. Contrôle fait par lui en jeu (4 fléchettes, 4 avec traînée, 90 studs/s, console sans erreur, pas de capture) ; pas revérifié par moi. L'affinage du trait reste en attente du oui de l'utilisateur.
- Avis donné à l'utilisateur : A (deuxième choix : C).
- **Choix de l'utilisateur, 28/12 vers 0 h 10 : « Le A »**, en réponse à la question « Quel geste de souffle gardes-tu pour le tir de la Bonbonne ? », après la planche `tir-jeu.png` et la vidéo `video-tir.mp4`. Écrit dans `choix` du module (`tir = "A"`).
- Dit au chef Studio à 0 h 11 : lettre A, souffle entre 0,12 et 0,16 s après le clic, valeur proposée pour `DUREE_SOUFFLE` : 0,14 s (aujourd'hui 0,10 s). C'est lui qui la change dans l'effet.
- Idée gardée pour l'étape visée : en visée, le tube reste à la bouche et le tir n'est plus que le souffle.

## Étape 2 : sortie et rangement : EN ATTENTE DU CHOIX

`etape = "sortie"` dans le module depuis le 28/12. Quatre variantes écrites le 28/12 vers 0 h 15, poses réglées hors Studio (simulateur) :

| | Sortie | Durée (prêt à tirer) | Rangement |
|---|---|---|---|
| A | Montée simple : le tube monte d'en bas, dépasse à peine, se pose ; la main gauche arrive un temps après | 0,62 s (0,46) | 0,42 s, redescend |
| B | En travers : le tube arrive couché, balaie l'écran comme une lame, la main gauche déjà en place l'arrête | 0,80 s (0,62) | 0,50 s, repart en travers |
| C | La bouteille d'abord : le tube se dresse au centre, bouteille et anneau près du viseur, il secoue, puis l'abat dans la main gauche | 1,20 s (1,02) | 0,50 s, redescend |
| D | Le serpent frappe : ramené contre la hanche, il pique droit devant, bras tendus, puis revient se caler | 0,56 s (0,44) | 0,40 s, retour à la hanche |

- Contrôle au banc (fenêtre 2) : pas fait, trois discussions y attendaient.
- 28/12, 0 h 31 : module poussé dans la fenêtre 1 (`55C-bonbonne 12415 ok`), **à sauver par le chef Studio**. Contrôle de chargement en Edit : `etape=sortie`, `choix` mains C et tir A, 4 sorties et 4 rangements lus.
- 28/12, 0 h 31 à 0 h 35 : partie lancée par moi. 17 captures figées (`AnimFigeLS`, 4 instants par variante, 5 pour C) dans `planches/sortie-jeu/`, planche `planches/sortie-jeu.png`. Puis un vrai rangement et une vraie sortie (touche 5, variante C) et 3 vrais tirs avec le geste A (chargeur 16 → 13). Console propre. Partie arrêtée, tour rendu.
- Pas fait ou pas vu : les rangements ne sont pas capturés ; le vrai rangement et la vraie sortie ont été joués sans capture ni vidéo, donc le mouvement lui-même n'est pas regardé ; la mesure du délai clic-fléchette demandée par le chef Studio (nouveau `DUREE_SOUFFLE` 0,14 s) a échoué (mon compteur n'a rien enregistré) : à refaire au prochain passage.
- Vu sur les captures : en C la bouteille et l'anneau sont au milieu de l'écran, la main gauche hors champ ; en D, au moment du coup, l'embout doré passe au premier plan en bas de l'écran ; des poutres traversent deux captures (C et D) : elles viennent du jeu, pas de l'arme.
- Avis donné à l'utilisateur : D (deuxième choix : A) ; C proposée plutôt pour la toute première sortie de l'arme, à l'étape inspection.
- Choix de l'utilisateur : (en attente)

## Étape 3 (recharge) : pas commencée

## À signaler au chef Studio plus tard

- Étape tir : fléchette invisible en vol (effet) : signalé et réglé le 28/12 (trait C).
- Image d'effet <numero> : à regarder en jeu, à signaler si elle ne s'affiche pas.
