# État des armes spéciales

Relevé du 27 décembre 2026, 17 h, **à la fin du montage dans Roblox Studio**. Les neuf modèles sont montés, réglés et contrôlés dans la place de test de l'auteur. Aucune arme n'est dans le jeu. À mettre à jour à chaque changement.

Sources les plus fraîches : `roblox/studio/controle/rapport.md` (contrôle final) et `roblox/studio/rendus/<code>/fiche.md` (une fiche par arme).

## Les quatre niveaux

| Niveau | Sens |
|---|---|
| **Validé** | l'auteur du projet a vu l'image et a dit oui |
| **Vérifié dans Blender** | modèle Roblox comparé aux images validées, mais rendu dans Blender |
| **Vu dans Studio** | regardé par l'équipe dans Roblox Studio, face aux images validées |
| **Proposition** | idée écrite ou programmée, jamais acceptée |

## Arme par arme

Les neuf dessins Blender sont **validés** par l'auteur. Les neuf modèles Roblox sont vérifiés dans Blender, montés dans Studio sans écart de structure, et **vus dans Studio** sur trois vues (droite, gauche, joueur).

| Arme | Aspect dans Studio, face aux images validées | Écart principal |
|---|---|---|
| 52A Patin | proche | ampoule moins pleine, éclairs fins |
| 52C Caténaire | proche | éclairs fins |
| 54B Croc | proche | métal clair ; main presque invisible en vue joueur ; « HALLES N°3 » peu lisible |
| 54C Azote | droite et gauche proches | vue joueur trop blanche (givre brûlé) |
| 55C Bonbonne | proche | lumière verte qui traverse le chargeur en vue joueur (lampe du module d'effets) |
| 57B Chalumeau | proche | métal corrigé à la fin, aspect pas revérifié après ce réglage |
| 57B Chalumeau amélioré | proche | même remarque |
| 58A Gyroscope | très proche | il manque une petite lampe rouge près du voyant |
| 58A Gyroscope amélioré | proche | même lampe absente ; tube rose vif en vue joueur |

- « Sans écart de structure » : `Montage.verifier` rend une liste vide (pièces, tailles, pivots, points d'attache), relancé sur les neuf après les essais en jeu. Cela ne dit rien de l'aspect.
- « Vu dans Studio » : regardé par l'équipe. L'auteur n'a pas validé ces vues une à une.
- Les comparaisons dans Blender ont été **vues** par l'auteur, pas validées une à une.
- Détail des écarts : `roblox/ECARTS-CONNUS.md` (relevés dans Blender) et les fiches de `roblox/studio/rendus/` (relevés dans Studio).

## Effets de tir

- Les effets des neuf modèles tournent dans la place de test : lueurs au repos, tir, et les « idées » de chaque arme (options du tir).
- **Choix de l'auteur, le 27/12/2026 : garder le tir avec toutes les idées, sur les neuf modèles.** Il a choisi sur des planches de captures (`roblox/studio/rendus/en-jeu/tirs-1.png` et `tirs-2.png`). Noté par l'équipe à la fin de `roblox/studio/PLAN.md` ; `roblox/studio/effets/Branchement.luau` porte `choisi = true` partout.
- Ce choix porte sur l'aspect. Cadences et nombres de coups sont ceux de la démonstration, pas des chiffres de jeu.
- La flamme du Chalumeau et l'ouverture de ses volets avaient été validées en image avant Studio.
- Sept armes ont été tenues et tirées dans l'essai jouable de la place de test (`roblox/import/EssaiArme.client.luau`). Les deux versions améliorées n'ont pas de capture en jeu.

## Mesures faites

Sur le PC de l'auteur seulement. Le compteur plafonne à 60 images par seconde (limite de l'écran) : la marge n'est pas connue. Tout est dans `roblox/studio/controle/rapport.md`.

| Mesure | Résultat |
|---|---|
| Fluidité, arme seule, mode édition | 59 ou 60 images par seconde pour les neuf modèles |
| Fluidité en jeu, arme en main, tir en continu | Croc 59, Azote 60, Patin 60. Les six autres : pas mesurées en jeu |
| Appels de dessin, arme seule | de 17 (Azote) à 212 (Caténaire) et 183 (Patin) : les éclairs coûtent cher |
| Ombres | environ 250 appels de dessin en plus par arme, sur les trois mesurées en jeu |
| Mémoire des textures, plafond calculé | de 75,8 Mo (Chalumeau) à 190,2 Mo (Croc) par arme ; 1 299 Mo pour les neuf. Surestimé |
| Mémoire réelle | toute la place de test est restée sous 110 Mo de textures. Pas séparable par arme |
| Triangles | seuls les deux Chalumeaux tiennent sous les 30 000 visés (Patin : 57 272) |

## Ce qui n'a jamais été fait

- Aucune arme dans le vrai jeu : ni prise en main avec des bras, ni munitions, ni dégâts, ni sons.
- Aucune mesure sur téléphone, ni avec plusieurs joueurs, des zombies et le terrain chargé.
- Aucune mémoire réelle arme par arme.
- Aucun essai d'accès aux fichiers Roblox avec un autre compte que celui de l'auteur (`roblox/ACCES-ROBLOX.md`).
- La chaîne de conversion (`roblox/outils/`) n'a pas été relancée en entier depuis une copie de ce dépôt.

## Ce qui reste à faire

1. **Mettre les armes dans le jeu**, sur une copie : prise en main en première personne, tir, munitions, rechargement, dégâts, sons. Tout est détaillé dans `DANS-LE-JEU.md`. Il manque un fichier modèle Roblox tout monté (`.rbxm`) par arme : les armes montées sont dans la place de test de l'auteur.
2. **Corriger les écarts relevés** : lampe rouge du voyant des Gyroscopes (essai et valeurs dans le rapport de contrôle), lumière verte de la Bonbonne (`Shadows = true` sur `Lueur_Gueule`, coût pas mesuré), vue joueur trop blanche de l'Azote.
3. **Alléger** : sept modèles sur neuf dépassent les 30 000 triangles. Prévoir une version plus légère pour les armes des autres joueurs. Si la mémoire gêne, passer des images de 1024 à 512 (nouveaux envois sur Roblox).
4. **Mesurer** sur téléphone et dans le vrai jeu, en surveillant les ombres.
5. **Régler les chiffres de jeu** : dégâts, munitions, cadence, portée.
6. **Décisions en attente de l'auteur** :
   - la 8ᵉ arme (il en voulait 8, il en a choisi 7 sur 24) ;
   - Patin et Caténaire portent le même numéro (52) et le même élément, Croc et Azote aussi (54) : à différencier et renuméroter ;
   - une flamme plus bleue ou plus longue pour le Chalumeau amélioré (proposée, sans réponse) ;
   - la taille des armes en main (0,3 à l'essai ; la Bonbonne paraît petite).
