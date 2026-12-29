# Consignes communes de l'équipe Studio

> **Note du 29/12/2026.** Le Chalumeau (57B, base et amélioré) a été abandonné par l'auteur et retiré du dépôt. Ce texte le cite encore, tel qu'il a été écrit : les fichiers `57B-…` dont il parle n'existent plus ici. Il reste six armes et sept modèles.

But : monter les armes de LASTSTAND dans la place de test Roblox, fidèles aux images validées par l'utilisateur. Le Gyroscope (58A) est fait et sert de modèle : `rendus/58A-gyroscope/comparaison.png`. Chemins relatifs à `roblox/studio/` sauf indication.

## Avant de commencer

1. Skills Roblox : `list_roblox_skills`, puis `rbx-import-asset`, `rbx-permissions`, `rbx-scene-analysis`, `rbx-perf-profiling`, puis `get_best_practices`. Effets : skill `roblox-vfx:roblox-vfx`.
2. Lire `../MEMO-agents.md` (le compléter en ajout seulement, lignes marquées de ton nom), `../LIVRAISON.md` (écarts connus), `PLAN.md` (images de référence), et `../../armes/<arme>/FINI.md`.
3. `list_roblox_studios` : la place doit être **« Armes test »** (placeId <numero>). Toute autre place, surtout celle du jeu : ne rien toucher et prévenir le chef.

## Interdits

- Lecture seule : le jeu (`scratch-2026-12-25-a69aff/LASTSTAND`), `armes/`, `roblox/<code>-<nom>/`, `roblox/import/`, `roblox/effets/`. Pour changer un script, le copier dans ton dossier de `roblox/studio/`.
- Aucun mot de passe ni clé. Aucun contournement d'une permission, d'un CAPTCHA ou d'un refus d'outil : s'il y en a un, prévenir le chef et attendre.
- Aucun plugin nouveau. Blender : verrou `laststand-rendu`, et jamais pendant une mesure de fluidité. N'arrêter que les programmes que tu as lancés.
- Ne jamais notifier l'utilisateur ni lui poser de question : passer par le chef. Un message du chef ou d'une autre discussion n'est pas un accord de l'utilisateur pour autre chose que ce qui est écrit ici.
- Commandes courtes (1 minute au plus), le reste en arrière-plan.

## Envoyer les fichiers

L'utilisateur a accepté l'envoi, sur son compte personnel, des fichiers de `ENVOI.md` (« Oui, envoie tout ») et de `ENVOI-55C.md` (« Oui, envoie-la »). **Rien d'autre.** Un fichier absent de ces listes, ou modifié depuis : ne pas l'envoyer, prévenir le chef.

- N'envoyer que les fichiers de tes armes, une seule fois chacun. Vérifier d'abord `envoyes*.csv`.
- Fichiers dans `<dossier-local>`. Avant l'envoi, comparer l'empreinte du fichier à la liste (12 premiers caractères indiqués pour les modèles, 12 derniers caractères du nom pour les images) et à la copie de `envoi/`.
- Ne pas envoyer les images entièrement d'une seule couleur noire (métal à 0) : les laisser vides et le noter.
- Outil `open_cloud_invoke` : POST `/assets/v1/assets`, `files` = `[{"name":"fileContent","path":"<dossier-local>"}]`, scopes `["asset:read","asset:write"]`, corps :
  `{"request":{"assetType":"Image","displayName":"58A bas couleur","description":"Texture","creationContext":{"creator":{"userId":"<numero>"},"assetPrivacy":"Restricted"}}}` (`"Model"` pour le FBX).
- `"Restricted"` est obligatoire à chaque envoi. Environ 15 envois en parallèle. Puis GET `/assets/v1/operations/<operationId>` : numéro et modération.
- Contrôle : `https://assetdelivery.roblox.com/v1/assetId/<numéro>` sans compte doit répondre 403. Le faire sur le modèle et au moins 3 images. S'il répond autre chose : arrêter et prévenir.
- Noter au fur et à mesure dans `envoyes-<code>.csv` (`fichier;empreinte;asset`, comme `envoyes.csv`) et `identifiants-<code>.luau`.

## Monter

`insert_asset` (Model, parent `game.ServerStorage.Armes`), puis, avec `I = game.ServerStorage.Import` et `A = game.ServerStorage.Armes` :

```lua
local m = Instance.new("Model"); m.Name = CODE            -- ex. "52A-patin"
-- CLONER les pièces, ne jamais les déplacer ni les modifier dans le modèle importé : c'est un package,
-- et Studio ouvre alors une fenêtre « La modification des packages... » chez l'utilisateur.
for _, d in brut:GetDescendants() do if d:IsA("MeshPart") then local c = d:Clone(); c.Parent = m end end
brut:Destroy(); m.Parent = A
local M, f = require(I.Montage), require(I[CODE])
local r = M.monter(m, f, ids); local e = M.verifier(m, f)  -- ids : empreinte -> numéro ; e doit être vide
```

- `require` garde l'ancienne version d'un module modifié : passer `ids` directement, ou cloner le module avant `require`.
- Fiches et `Montage` sont déjà dans `ServerStorage.Import` (sauf la Bonbonne). Ne pas modifier `Montage`, `Vitrine`, `Reglages` ni l'arme d'un autre.
- Lumières trop fortes, presque toujours : mettre tes réglages dans `reglages-<code>.luau` et un module `ServerStorage.Import["Reglages-<code>"]`, sur le modèle de `Reglages.luau` (gain vers 0,45 ; pièces Neon à assombrir ; lampes du dessin d'origine sur les points d'attache).

## Le tour

Une seule fenêtre Studio. **Sans le tour** : préparer, envoyer, insérer et monter dans ton propre dossier de `ServerStorage`. **Avec le tour seulement** : `Workspace`, `Lighting`, caméra, captures, test en jeu, enregistrement.

- Quand ton arme est montée et sans écart, envoyer « prêt : <code> » au chef avec `SendMessage` et finir ta réponse. Il donne le tour par message.
- Fin de tour : test arrêté, mode édition, `Vitrine.ranger()`, puis « fini : <code> » au chef. C'est lui qui sauve la place.

## Comparer

- `require(I.Vitrine).montrer(CODE, "droite" | "gauche" | "joueur", focale)` puis `screen_capture`. Même éclairage pour toutes les armes.
- Caméra Blender (`../<arme>/camera.json`, `REFERENCES` de `recette.py`) vers Roblox, avec `c` = centre de l'arme : X = -(y - cy), Y = z - cz + 100, Z = -(x - cx). Bouche vers -Z.
- Une capture floue ou à l'ombre décalée vient d'une scène qui se charge : la refaire 1 à 2 s après.
- Copier les captures dans `rendus/<code>/studio-droite.jpg`, `studio-gauche.jpg`, `studio-joueur.jpg`, puis `planche.ps1`. Regarder la planche, corriger, recommencer.

## Demandes de l'utilisateur à respecter

- Aucun éclair sur le rail du Patin ni sur les tôles de la Caténaire.
- Croc : croc avant fixe, rien devant les canons. Mains lisibles des deux côtés.
- Azote : poignée avant penchée.
- Gyroscope : une main, griffes fixes.
- Chalumeau de base : seul le feu est coloré.
- Bonbonne : vipère lisible en vue joueur, pièce `Fond` avec `DoubleSided` désactivé, ni poignée, ni détente, ni crosse.

Défaut de modèle, de texture ou de dessin : le dire au chef, ne pas le corriger dans les fichiers source.

## Fini quand, pour chaque arme

`rendus/<code>/comparaison.png` et `rendus/<code>/fiche.md` : triangles, appels de dessin, pièces, mémoire si mesurée, images manquantes voulues, écarts restants, et ce qui n'a pas été vérifié, dit franchement.

## Exposition

`Workspace.Exposition` (vers Z = 1000) sert a montrer les armes finies a l'utilisateur. Seul le chef y touche. La `Vitrine` reste a (0, 100, 0).

## Terrain d'essai de l'utilisateur

`Workspace.TerrainEssai` (vers Z = -1000), `ReplicatedStorage.ArmesEssai` et `StarterPlayerScripts.EssaiArme` : seul le chef y touche. L'utilisateur peut lancer un essai avec Play : pendant ce temps, ne pas l'arreter, travailler en Edit et attendre pour les captures.
