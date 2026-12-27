# Bonbonne : erreurs et difficultés rencontrées

> Écrit quand le dessin a été validé, avant le travail dans Roblox. Ce qui est dit « non mesuré » ou « pas converti » a pu être fait depuis : l'état actuel est dans `../../ETAT.md`.

Seulement ce qui est arrivé pour de vrai. Arme entière VALIDÉE par l'utilisateur le 26 décembre 2026 : sarbacane à la vipère, sans poignée ni détente ; l'animation de tir devra se faire en soufflant, l'arme tenue à deux mains. Fiche : `armes/55C-bonbonne/FINI.md`.

## Pour l'agent Roblox

La conversion n'a pas été testée. À surveiller, d'après la façon dont le modèle est construit :

- **Textures liées à la position** : rouille, bois, cuivre et cuir dépendent de la position dans la scène. Les cuire avant de déplacer, tourner ou réduire les pièces. Exception : les écailles de la gueule de bronze suivent la pièce.
- **Pièces réduites** : dans la version sarbacane, la gueule, les ampoules, la bonbonne et la poignée sont réduites par leur matrice (environ 0,5 à 0,75). Appliquer l'échelle avant l'export.
- **Acide** : la bonbonne est un volume qui absorbe et émet de la lumière, propre au moteur de Blender. À refaire autrement dans Roblox, en gardant la vipère lisible à travers le verre.
- **Géométrie** : 435 objets et environ 836 000 triangles mesurés sur la version finale, dont beaucoup de courbes (osier tressé, racines). 32 rivets de sangle font à eux seuls 83 000 triangles : les simplifier en premier.
- **Vues `dos`** : prises de l'autre côté avec une vraie caméra, sans miroir.
- **Noms en double** : la vipère de la bouteille et celle de la gueule ont les mêmes noms de pièces ; les séparer par leur position x (moins de 4,6 ou plus de 5,5).

## Erreurs sur le modèle

| Problème | Cause | Solution |
|---|---|---|
| Vipère presque invisible pour le joueur | bonbonne sanglée au flanc droit, il ne voit que l'osier | côté gauche travaillé à partir du corps ; la vue du joueur reste à régler |
| Côté gauche regardé tard | rendus surtout du côté droit jusqu'à la partie « corps » | vues `dos` ajoutées ; à faire dès le début |
| Lames refusées, arme trop chargée | une deuxième grosse pièce à côté de la gueule | une seule pièce vedette, le reste petit et sobre |
| Liaison vers la gueule refusée, puis jugée trop longue | gros manchon laissé entre le barillet et la gueule | bague courte, gueule dans l'axe du barillet |
| Acide qui ressemble à du plastique | matière opaque, lumière trop uniforme | matière transparente, moins d'émission, couleur plus sombre |
| Pièce cachée qui perce une autre (canon dans le cou, cuivre dans le collier) | ancienne pièce gardée après un changement de forme | la raccourcir, ou ajouter une coupelle qui couvre le raccord |
| Arceau de détente dans le vide | la pièce qui le tenait avait été retirée | vérifier ce qui était attaché avant d'enlever une pièce |
| Inscription invisible | texte placé sous la surface de la fonte | le sortir de quelques millièmes |
| Chiens de fusil en forme de fourchette | biseau trop large pour une petite pièce | biseau fin (0,008) |
| Bois rayé, cuir craquelé peu crédible | veines trop contrastées, cellules trop grandes | nouvelles matières `mat_noyer` et `mat_cuir` dans `arme.py` |
| Pointes agrandies au lieu des tubes | demande mal comprise : << les pointes derrière la bouche >> désignait les tubes verts | l'utilisateur a précisé ; dire quelle pièce on va changer avant de lancer les rendus |
| Motifs du canon illisibles au premier essai (acide = peinture verte, damas = tuyau annelé, écailles = filet) | motif trop grand, trop de lumière ou trop de relief | motif plus fin, moins d'émission, relief faible ; juger en gros plan ET sur l'arme entière |
| Supports de la bouteille qui entrent dans le verre, vus seulement au rendu final | barres trop longues, cachées sur les vues précédentes | barres raccourcies et berceau d'acier ; regarder les attaches en gros plan dès leur création |
| Vipère illisible en vue du joueur | tête tournée vers le côté droit | une direction de tête réglée pour chaque position de la bouteille (REGARD dans arme.py) |

## Difficultés de travail

- **Vue entièrement noire** : la caméra était derrière le mur du décor, placé à 7 unites. Rendu réussi sans aucun message d'erreur ; seule l'image le montrait. Le mur est maintenant masqué pour ces vues.
- **`OCCUPE`, code 2** : une fois, le verrou est resté pris plus de 8 minutes. Mon script assemblait quand même des planches vides : il s'arrête maintenant, après un second essai.
- **`-Vues`** : passer un vrai tableau. En une seule chaîne, un faux « PAS A JOUR » apparaît.
- **Remplacements de texte** : chaque remplacement vérifie que le texte existe une seule fois, et rien n'est écrit si l'un d'eux échoue. Ça a évité un fichier à moitié modifié.
- **Avertissement `HIPEW`** : sans effet.

## Avec l'utilisateur

- 4 choix vraiment différents en image, gros plan et arme entière, puis une seule question.
- Il peut changer de direction après plusieurs validations (AK-47, puis sarbacane pour toute l'arme) : garder une copie de `arme.py` à chaque étape.
- Ses messages courts sont à prendre au pied de la lettre : « plus court » voulait dire raccourcir la pièce.
