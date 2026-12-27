# Travail en cours dans Roblox Studio

**État brut, copié pendant le travail** (27/12/2026). C'est ce qu'il y a de plus récent sur le montage, les lumières et les effets, mais ce n'est pas rangé : ces notes ont été écrites par plusieurs équipes à la fois, pour elles-mêmes. En cas de désaccord avec une autre page, la note la plus récente d'ici fait foi.

## Ouvrir en premier

`rendus/<code>/fiche.md` : l'état d'une arme dans Studio, ce qui a été regardé, les défauts, ce qui n'est pas vérifié.

Fiches présentes : `rendus/52A-patin/fiche.md`, `rendus/52C-catenaire/fiche.md`, `rendus/54B-croc/fiche.md`, `rendus/54C-azote/fiche.md`, `rendus/55C-bonbonne/fiche.md`.

Armes sans fiche à cette date : l'équipe ne les avait pas encore regardées, sauf le Gyroscope normal, dont l'état est réparti entre `controle/rapport.md`, `effets/58A-gyroscope.md` et la fin de `PLAN.md`.

Images des dossiers `rendus/<code>/` : `studio-droite`, `studio-gauche`, `studio-joueur` (captures dans la vitrine), `comparaison.png` (planche face aux images validées), `effets-*.jpg` (effets au repos allumés), `en-jeu-*.jpg` (arme tenue dans un test en jeu), `tailles.png` (essais de taille en main).

## Notes périmées, à lire avec ces corrections

- `PLAN.md` commence par un état ancien (« rien n'est envoyé ») : ses mises à jour datées, plus bas, le remplacent.
- `PLAN.md` dit de se servir de `roblox/studio/Montage.luau` : c'est ce fichier-là, corrigé, qui est rangé dans `../import/Montage.luau`.
- `controle/rapport.md` date d'avant les derniers montages : les fiches par arme sont plus récentes.
- `effets/58A-gyroscope.md` cite `modules/58A-gyroscope.luau` : c'est `../effets/58A-gyroscope.luau`. La taille diffère de quelques octets parce que les numéros Roblox des images y sont vidés.
- `effets/BRANCHER.md` dit « aucune image faite » pour les effets hors Gyroscope : des `effets-*.jpg` ont été faits ensuite pour le Patin et la Caténaire.
- Noms d'avant le rangement : `MEMO-agents.md` est devenu `../PIEGES-CONNUS.md`, `LIVRAISON.md` est devenu `../ECARTS-CONNUS.md`, `roblox/LISEZ-MOI.md` est devenu `../CONVERSION.md`.
- `scratch-2026-12-25-a69aff/LASTSTAND` est le dossier du jeu sur le PC de l'auteur.

## Contenu

| Fichier | Rôle |
|---|---|
| `CONSIGNES.md` | consignes données aux équipes qui montaient les armes : marche à suivre réelle dans Studio |
| `ENVOI-55C.md` | même liste pour la Bonbonne |
| `ENVOI.md` | liste de ce qui a été envoyé sur Roblox, et pourquoi |
| `PLAN.md` | plan du montage, avec ses mises à jour datées |
| `controle/` | contrôles croisés : `rapport.md`, caméras de la Bonbonne |
| `effets/` | essais des effets dans Studio : `BRANCHER.md` (options de chaque arme, touches), `Branchement.luau`, `EssaiArme-branche.client.luau`, `58A-gyroscope.md`, images du tir du Gyroscope |
| `elec/` | Patin et Caténaire : caméras, mesure de fluidité (`Fluidite.luau`) |
| `froid/` | Croc et Azote : réglages de lumière, caméras |
| `gravite-feu/` | Gyroscope et Chalumeau : caméras, vues joueur d'origine du Chalumeau |
| `reglages-52A-patin.luau` | réglages de lumière trouvés dans Studio pour cette arme |
| `reglages-52C-catenaire.luau` | réglages de lumière trouvés dans Studio pour cette arme |
| `reglages-57B-chalumeau-amelioree.luau` | réglages de lumière trouvés dans Studio pour cette arme |
| `reglages-57B-chalumeau.luau` | réglages de lumière trouvés dans Studio pour cette arme |
| `reglages-58A-gyroscope-amelioree.luau` | réglages de lumière trouvés dans Studio pour cette arme |
| `rendus/` | **une fiche de contrôle par arme** (`fiche.md`), captures Studio (`studio-droite`, `studio-gauche`, `studio-joueur`) et planche `comparaison.png` face aux images validées |

## À savoir pour lire ces notes

- `<numero>` remplace un numéro Roblox (modèle, image, compte, place) et `<dossier-local>` un dossier du PC de l'auteur : ils ne sont pas publiés. Voir `../ACCES-ROBLOX.md`.
- Les notes citent des fichiers qui ne sont pas ici : listes d'envoi (`envoyes-*.csv`, `identifiants-*.luau`), scripts `.ps1` propres au PC de l'auteur, place de test (`LASTSTAND-armes-test.rbxlx`), dossier `envoi/`.
- Elles nomment des équipes (`chef-studio`, `studio-froid`, `studio-elec`, `studio-effets`, `studio-controle`, `roblox-armes`) : ce sont des discussions d'assistant IA qui se partageaient le travail ; `<discussion>` remplace leur identifiant. « Le chef » est celle qui pilotait Studio. « Je », « moi », « ma lampe » : l'équipe qui a écrit la note. « Le tour » : le moment où une équipe avait seule la fenêtre de Studio.
- `open_cloud_invoke`, `insert_asset`, `screen_capture`, `list_roblox_skills`, `SendMessage` et les noms en `rbx-` sont des outils de l'assistant IA branché sur Roblox Studio. À la main : import 3D et gestionnaire de fichiers de Studio, capture d'écran.
- `Workspace.Exposition`, `Workspace.TerrainEssai` et la `Vitrine` sont des décors de la place de test de l'auteur.
- `ServerStorage.Armes`, `ServerStorage.Effets`, `ServerStorage.Import` sont des dossiers de la place de test de l'auteur.
- Les réglages de lumière sont répartis : `../import/Reglages.luau` (Gyroscope), `reglages-<code>.luau` ici, et `froid/` pour le Croc et l'Azote. Aucun pour la Bonbonne à cette date.
- Les fichiers rangés ailleurs ne sont pas répétés ici : `Montage.luau`, `Reglages.luau`, `Vitrine.luau`, `EssaiArme.client.luau` sont dans `../import/`, les modules d'effets dans `../effets/`.
