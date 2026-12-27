# Montage dans Roblox Studio

**Notes brutes, copiées à la fin du montage** (27/12/2026, 17 h). Les neuf modèles sont montés, réglés et contrôlés dans la place de test de l'auteur. C'est ce qu'il y a de plus récent sur le montage, les lumières et les effets, mais ce n'est pas rangé : ces notes ont été écrites par plusieurs équipes à la fois, pour elles-mêmes. En cas de désaccord avec une autre page, la note la plus récente d'ici fait foi.

## Ouvrir en premier

- `controle/rapport.md` : le contrôle final des neuf modèles (triangles, mémoire, fluidité, écarts restants).
- `rendus/<code>/fiche.md` : l'état d'une arme dans Studio, ce qui a été regardé, les défauts, ce qui n'est pas vérifié.

Fiches présentes : `rendus/52A-patin/fiche.md`, `rendus/52C-catenaire/fiche.md`, `rendus/54B-croc/fiche.md`, `rendus/54C-azote/fiche.md`, `rendus/55C-bonbonne/fiche.md`, `rendus/57B-chalumeau/fiche.md`, `rendus/57B-chalumeau-amelioree/fiche.md`, `rendus/58A-gyroscope/fiche.md`, `rendus/58A-gyroscope-amelioree/fiche.md`.

La fiche du Gyroscope normal est courte : son état est aussi dans `controle/rapport.md`, `effets/58A-gyroscope.md` et la fin de `PLAN.md`.

Images des dossiers `rendus/<code>/` : `studio-droite`, `studio-gauche`, `studio-joueur` (captures dans la vitrine), `comparaison.png` (planche face aux images validées), `effets-*.jpg` (effets au repos allumés), `en-jeu-*.jpg` (arme tenue dans un test en jeu), `tailles.png` (essais de taille en main).

## Notes périmées, à lire avec ces corrections

- `PLAN.md` commence par un état ancien (« rien n'est envoyé ») : ses mises à jour datées, plus bas, le remplacent. La fin du fichier donne l'état final et les choix de l'auteur.
- `PLAN.md` dit de se servir de `roblox/studio/Montage.luau` : c'est ce fichier-là, corrigé, qui est rangé dans `../import/Montage.luau`.
- **Tirs** : `effets/BRANCHER.md`, `effets/58A-gyroscope-amelioree.md` et l'en-tête de `effets/Branchement.luau` disent encore que seul le Gyroscope normal est choisi, ou que les tirs sont des propositions. C'est dépassé : l'auteur a ensuite gardé le tir avec les idées sur les neuf modèles (fin de `PLAN.md`), et la table de `Branchement.luau` porte `choisi = true` partout.
- Les fiches par arme disent « vrai jeu pas vérifié » : depuis, sept armes ont été tenues et tirées dans l'essai jouable (`rendus/en-jeu/`), mais pas les deux versions améliorées. Le vrai jeu LAST STAND, lui, n'a jamais reçu ces armes.
- `effets/58A-gyroscope.md` cite `modules/58A-gyroscope.luau` : c'est `../effets/58A-gyroscope.luau`. La taille diffère de quelques octets parce que les numéros Roblox des images y sont vidés.
- Noms d'avant le rangement : `MEMO-agents.md` est devenu `../PIEGES-CONNUS.md`, `LIVRAISON.md` est devenu `../ECARTS-CONNUS.md`, `roblox/LISEZ-MOI.md` est devenu `../CONVERSION.md`.
- `scratch-2026-12-25-a69aff/LASTSTAND` est le dossier du jeu sur le PC de l'auteur.

## Contenu

| Fichier | Rôle |
|---|---|
| `CONSIGNES.md` | consignes données aux équipes qui montaient les armes : marche à suivre réelle dans Studio |
| `ENVOI-55C.md` | même liste pour la Bonbonne |
| `ENVOI.md` | liste de ce qui a été envoyé sur Roblox, et pourquoi |
| `PLAN.md` | plan du montage, avec ses mises à jour datées |
| `controle/` | contrôle final : `rapport.md` (triangles, mémoire, fluidité, écarts restants), images d'appui, caméras de la Bonbonne |
| `effets/` | effets dans Studio : `Branchement.luau` (relie chaque arme à son module, idées allumées), `BRANCHER.md` (options de chaque arme, touches), une fiche par arme (`<code>.md`), `images/` (repos, tir sans et avec les idées), `EssaiArme-branche.client.luau`, `Labo.luau` et `retouches.luau` (outils d'essai) |
| `elec/` | Patin et Caténaire : caméras, mesure de fluidité (`Fluidite.luau`) |
| `froid/` | Croc et Azote : réglages de lumière, caméras |
| `gravite-feu/` | Gyroscope et Chalumeau : caméras, vues joueur d'origine du Chalumeau |
| `reglages-52A-patin.luau` | réglages de lumière trouvés dans Studio pour cette arme |
| `reglages-52C-catenaire.luau` | réglages de lumière trouvés dans Studio pour cette arme |
| `reglages-55C-bonbonne.luau` | réglages de lumière trouvés dans Studio pour cette arme |
| `reglages-57B-chalumeau-amelioree.luau` | réglages de lumière trouvés dans Studio pour cette arme |
| `reglages-57B-chalumeau.luau` | réglages de lumière trouvés dans Studio pour cette arme |
| `reglages-58A-gyroscope-amelioree.luau` | réglages de lumière trouvés dans Studio pour cette arme |
| `rendus/` | **une fiche de contrôle par arme** (`fiche.md`), captures Studio (`studio-droite`, `studio-gauche`, `studio-joueur`), planche `comparaison.png` face aux images validées, et `en-jeu/` : armes tenues et tirs dans l'essai jouable (`tirs-1.png`, `tirs-2.png` : les planches montrées à l'auteur pour choisir les tirs) |

## À savoir pour lire ces notes

- `<numero>` remplace un numéro Roblox (modèle, image, compte, place) et `<dossier-local>` un dossier du PC de l'auteur : ils ne sont pas publiés. Voir `../ACCES-ROBLOX.md`.
- Les notes citent des fichiers qui ne sont pas ici : listes d'envoi (`envoyes-*.csv`, `identifiants-*.luau`), scripts `.ps1` propres au PC de l'auteur, place de test (`LASTSTAND-armes-test.rbxlx`), dossier `envoi/`.
- Elles nomment des équipes (`chef-studio`, `studio-froid`, `studio-elec`, `studio-effets`, `studio-controle`, `roblox-armes`) : ce sont des discussions d'assistant IA qui se partageaient le travail ; `<discussion>` remplace leur identifiant. « Le chef » est celle qui pilotait Studio. « Je », « moi », « ma lampe » : l'équipe qui a écrit la note. « Le tour » : le moment où une équipe avait seule la fenêtre de Studio.
- `open_cloud_invoke`, `insert_asset`, `screen_capture`, `list_roblox_skills`, `SendMessage` et les noms en `rbx-` sont des outils de l'assistant IA branché sur Roblox Studio. À la main : import 3D et gestionnaire de fichiers de Studio, capture d'écran.
- `Workspace.Exposition`, `Workspace.TerrainEssai` et la `Vitrine` sont des décors de la place de test de l'auteur.
- `ServerStorage.Armes`, `ServerStorage.Effets`, `ServerStorage.Import` sont des dossiers de la place de test de l'auteur.
- Les réglages de lumière sont répartis : `../import/Reglages.luau` (Gyroscope), `reglages-<code>.luau` ici, et `froid/` pour le Croc et l'Azote.
- Les fichiers rangés ailleurs ne sont pas répétés ici : `Montage.luau`, `Reglages.luau`, `Vitrine.luau`, `EssaiArme.client.luau` sont dans `../import/`, les modules d'effets dans `../effets/`.
