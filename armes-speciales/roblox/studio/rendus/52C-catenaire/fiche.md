# 52C Caténaire : fiche de contrôle (finie)

Montée dans `ServerStorage.Armes`, zéro écart avec le manifeste. Planche regardée : `comparaison.png` (sans effet), trois vues proches de l'image validée. Effets au repos allumés : `effets-droite.jpg`, `effets-gauche.jpg`, `effets-joueur.jpg`.

- Pièces : 36, dont 21 mobiles. Points d'attache : 11. Triangles : 40 622.
- Mémoire (plafond calculé, pas une mesure en jeu) : textures **170,2 Mo** pour 32 images distinctes (32 en 1024), maillages environ 2,6 Mo (47 487 sommets). Méthode et limites : `controle/rapport.md`.
- Envoyé : 1 modèle et 32 images, approuvés et privés (`envoyes-52C-catenaire.csv`). Aucune image manquante.
- Lumière : `reglages-52C-catenaire.luau`, identique au module `Reglages-52C-catenaire`, déjà appliqué au modèle. À rappeler si l'arme est remontée. Pas de lampe : le module d'effets pose les siennes.
- Caméras de la planche : droite et gauche, focale 84,10 ; joueur, focale 79,8, caméra (-10,302 ; 105,36 ; 11,13), cible (0,12 ; 100,028 ; 0,223), calées à l'œil sur l'image.

## Fluidité

Mode édition, arme seule, taille 1, plein cadre, vue 810 x 550, sur ce PC, aucun Blender en marche. Script : `elec/Fluidite.luau`.

| Cas | Images/s | 1 % les plus lentes | Processeur | Carte graphique | Script des effets | Appels de dessin (pic) |
|---|---|---|---|---|---|---|
| Vide | 60 | 55 | 9,2 ms | 0,95 ms | - | 2 |
| Sans effet | 60 | 55 | 10,1 ms | 1,43 ms | - | 36 |
| **Effets au repos, 304 bandes** | **59** | **55** | **10,5 ms** | **1,69 ms** | **0,18 ms** | **212 (233)** |
| Repos, qualité basse, 84 bandes | 60 | 55 | 10,6 ms | 1,58 ms | 0,05 ms | 98 (102) |
| Idées et tirs | 59 | 52 | 10,8 ms | 1,63 ms | 0,24 ms | 215 (291) |

- 60 images par seconde est le plafond de l'écran.
- Les bandes ne coûtent presque rien en temps ici, mais elles multiplient les appels de dessin par 6. C'est le chiffre à surveiller sur téléphone ou avec plusieurs joueurs.
- La vue compte 2 appels de fond, et 34 pièces sur 36 : l'interrupteur et la petite dynamo du côté caché ne sont pas dessinés.

## Regardé de près

- Aucun éclair sur les tôles, à droite, à gauche et en vue joueur, effets au repos. Le seul arc sur le corps relie les deux dynamos, comme sur l'image validée.
- « DIR. PORTE EST », « I/O » et « 750 » du médaillon gauche lisibles de près.
- Pièces mobiles : les 21 tournées de 25 degrés d'un coup, elles restent sur leur pivot.

## Écarts restants

- Éclairs plus fins et moins lumineux que l'image, presque sans halo bleu (réglage du module d'effets).
- Fusible grillé d'un brun uni, au lieu d'un verre fumé.
- Veines du bois plus discrètes, « 750 V » peu lisible de loin.
- Métal un peu plus clair que l'image.
- Contours de la crosse et du médaillon légèrement anguleux.

## Pas vérifié

- Mesure en vrai jeu : faite en mode édition, pour ne pas toucher à `EssaiArme`.
- Téléphone, plusieurs joueurs, éclairage du vrai jeu, arme dans les mains d'un personnage.
- Mémoire réelle en jeu.
- Aspect du tir et des idées : mesurés, pas regardés.

## Relecture du 27/12/2026 (contrôle)

- L'arme a été tenue et tirée dans l'essai jouable (captures dans `rendus/en-jeu/`) ; les mesures de fluidité restent celles du mode édition.
