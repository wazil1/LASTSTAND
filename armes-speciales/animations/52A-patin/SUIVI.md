# 52A Patin : suivi des animations

Tenu par la discussion `anim-patin`. Une étape à la fois, 4 variantes, choix de l'utilisateur.

| N° | Étape | État | Choix |
|---|---|---|---|
| 1 | Mains et port | **validé** le 27/12, essayé en jeu par l'utilisateur | **C** |
| 2 | Sortie et rangement | **validé** le 28/12 sur la bande en jeu et la vidéo | **C** |
| 3 | Recharge | en cours | |
| 4 | Tir | pas commencé | |
| 5 | Visée | pas commencé | |
| 6 | Repos, marche, course | pas commencé | |
| 7 | Inspection | pas commencé | |
| 8 | Chargeur vide | pas commencé | |
| 9 | Sons | pas commencé | |

## Étape 1 : mains et port

Règles reçues : la main va chercher la poignée créée sur l'arme (la pompe, attache `MainGauche`) ; ancienne tenue du Patin gardée ; ne pas cacher les hublots ni la dynamo ; aucun éclair sur le rail.

- A : état d'avant. Main droite du M60, main gauche du SPAS-12 à plat sous la pompe.
- B : poigne serrée sur la pompe, index allongé vers l'avant.
- C : main gauche par le côté, coude sorti (l'avant-bras ne passe plus sous la dynamo).
- D : arme relevée et penchée pour voir la main droite sur la poignée cordée. **Change la place de l'arme.**

Planche : `planches/planche-mains-1.png` (banc, 27/12 19:49). Captures : `planches/captures/`.

Essayé en jeu le 27/12 : A, B, C, D s'affichent, nom en haut de l'écran, console propre. Module poussé dans Studio, **pas sauvé** (au chef Studio).

Vu : en jeu, le bandeau « Clic droit · Viser » cache la main droite même en D. En C, la manche est large et claire en bas à gauche. Pas essayé avec ces variantes : tir, recharge, visée.

Avis donné : B (le gant se lit sur la pompe sans rien cacher) ; D si l'utilisateur veut voir la main droite.

Choix : **C**. Ses mots exacts : « c » (27/12, après avoir essayé lui-même en jeu dans la fenêtre LASTSTAND-copie). Noté dans `choix.mains` du module.

Reste à vérifier : tir, recharge et visée avec la prise C (aux étapes concernées).

## Étape 2 : sortie et rangement

Durées : des propositions.

- A : montée lourde par le bas (0,8 s), rangement vers le bas.
- B : arrive couchée par la droite, la main gauche l'attrape puis donne un coup de pompe, la dynamo se lance (1,15 s).
- C : tombée de l'épaule : le rail tombe de tout son poids dans la main gauche (0,95 s).
- D : réarmement du disjoncteur : arme penchée vers le joueur, la main gauche rabat le couteau, la dynamo s'emballe (1,3 s).

**État au 27/12, 22 h 30.**

- Captures en jeu prises le 27/12 à 20 h 46 (fenêtre 1, vraie partie, 4 instants figés par variante, console propre, partie arrêtée, tour rendu) : `planches/captures/sortie-A1…D4.jpg`.
- A et B : bons en jeu (montée par le bas ; arrivée par la droite puis coup de pompe). Ces 8 captures servent pour la bande.
- C et D : **ratés en jeu dans la version de 20 h 13**, corrigés sur le disque à 20 h 53 :
  - C : la main gauche suivait l'arme debout et traversait tout l'écran. Maintenant elle attend en bas et vient prendre la pompe quand le rail tombe.
  - D : la main retournée au-dessus du rail cachait toute l'arme. Maintenant la main reste de chant à gauche du rail, le pouce rabat le couteau ; arme avancée de 0,3 et moins penchée (roulis 12 au lieu de 24).
- C et D corrigés : vus **au banc de la fenêtre 2 seulement** (sortir 0,30 et 0,44 pour C ; 0,58 et 0,70 pour D : l'arme, le couteau et les hublots restent visibles). **Pas encore poussés dans la fenêtre 1, pas encore vus en jeu.** Rangement de C modifié aussi : pas vu du tout.
- Le module du disque (version de 20 h 53) est donc **en avance sur la fenêtre 1** (qui a la version de 20 h 13, sauvée par le chef Studio). À faire : pousser, recapturer C et D en jeu, faire la bande `planches/planche-sortie-1.png`, l'envoyer.
- 22 h 25, banc de la fenêtre 2 : les 8 clips (A à D, sortir et ranger) tournent sans erreur sur 31 instants chacun. Pas d'image cette fois (la fenêtre 2 ne rendait plus de capture). Banc rangé, tour rendu.
- **22 h 27 : module poussé dans la fenêtre 1 (`52A-patin 8081 ok`), à sauver par le chef Studio.** Poussé dans le datamodel Edit pendant un Play que je n'ai pas lancé (parti vers 22 h 23, resté au menu « Lancer la partie ») : je n'ai touché ni au jeu ni au Stop, tour rendu. La version poussée servira au prochain Play.
- **22 h 59 à 23 h 01 : les 4 variantes recapturées en jeu avec le module corrigé** (fenêtre 1, vraie partie, même personnage, 4 instants figés chacune : A 0,18 / 0,30 / 0,44 + ranger 0,30 ; B 0,20 / 0,40 / 0,70 + ranger 0,32 ; C 0,22 / 0,38 / 0,54 + ranger 0,32 ; D 0,30 / 0,58 / 0,70 / 0,95). Console propre, partie arrêtée, Edit confirmé, tour rendu. Le chef Studio a sauvé le module (8081).
- Bande : `planches/planche-sortie-1.png` (plan `planches/plan-sortie-1.json`), envoyée à l'utilisateur. Anciennes captures de C et D (version ratée) : `planches/captures/anciennes/`.
- Vu sur les captures : A, B, C se lisent bien. En D l'arme est avancée, donc petite à l'écran, et la main couvre une partie des hublots pendant le geste ; le couteau reste visible. **Pas vérifié** : les gestes en mouvement (fluidité, rebond, dynamo qui tourne, coup de pompe de B) : seulement des instants figés. Rangement de D pas capturé.
- Avis donné : C ; B en second.
- 27/12, 23 h 51 : le chef Studio a filmé les 4 sorties en jeu (`planches/video-sortie.mp4`, 40 Mo, A, B, C, D à la suite, chacune deux fois, d'après lui). Envoyée à l'utilisateur. **Ni lui ni moi ne l'avons visionnée** : je n'ai vérifié que la présence du fichier et son format MP4.
- Signalé à l'utilisateur (remarque du chef Studio) : l'Azote a déjà une sortie « de l'épaule » (sa B, choisie) ; C du Patin ferait le même geste. Rien de tranché.

Choix : **C** (tombée de l'épaule). Ses mots exacts : « Je prends C » (28/12, après la bande en jeu, la vidéo et la remarque sur la ressemblance avec la sortie de l'Azote). Noté dans `choix.sortie` du module, `etape = "recharge"`.

Ancien état, 27/12, 20 h 13 : module poussé dans la fenêtre 1 (**à sauver**, chef Studio). Vérifié **par les nombres seulement** sur le banc de la fenêtre 2 (les deux fenêtres étaient en Play, l'utilisateur jouait) : les 8 clips tournent sans erreur ; départs hors de l'écran ; en D les doigts tombent sur le manche du couteau, le pouce reste au-dessus du rail. **Pas vu en image, pas essayé en jeu par moi** : sens des roulis, allure de la main retournée en D, ressort de la pompe en B. Pas de planche.

Choix : en attente.

## À signaler au chef Studio le moment venu

- Étape tir : aucun projectile, trait ni impact visible (effet).
