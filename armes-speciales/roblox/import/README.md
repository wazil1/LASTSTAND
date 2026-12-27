# Mettre une arme dans Roblox Studio

Lire d'abord `../ACCES-ROBLOX.md` : les fichiers déjà envoyés sont privés et liés au compte de l'auteur.

## Fichiers

| Fichier | Rôle |
|---|---|
| `<code>/` | un dossier par modèle : `.fbx`, `manifeste.json`, `manifeste.luau` |
| `images/` | les 299 images, nommées par les fiches |
| `Montage.luau` | **le script de montage** : matières, transparence, points d'attache, articulations ; `monter` puis `verifier` |
| `Reglages.luau` | réglages de lumière trouvés à l'œil dans Studio. Ne contient que le Gyroscope : les autres armes restent à régler |
| `Vitrine.luau` | même éclairage et même cadrage pour toutes les armes, pour les comparer aux images validées |
| `identifiants.luau` | numéro Roblox de chaque image, par empreinte. Tous à 0 : à remplir après tes envois |
| `essai-lumiere.luau` | essai à lancer dans une place vide : montre comment Roblox traite la lumière, sans rien envoyer |
| `EssaiArme.client.luau` | place de test seulement : tient une arme en vue du joueur (E : arme suivante, F : inspecter). Attend les armes dans `ReplicatedStorage.ArmesEssai` et les effets dans `ReplicatedStorage.Effets`. Taille en main (0,3) à valider. Voir `../../DANS-LE-JEU.md` |
| `total.json` | nombre et poids des images, par arme |
| `manifeste.py` | fabrique tout ce dossier depuis `../<code>/` (dernière étape de la conversion) |
| `IMPORT-ETAPES.md` | la première marche à suivre, écrite avant le montage : limites, coûts, ce que fait `Montage.luau` |

## Marche à suivre

La marche réellement suivie par l'équipe, avec les outils d'un assistant IA, est dans `../studio/CONSIGNES.md`. Ce qui suit est la même chose, dite pour quelqu'un qui le fait à la main. Exemple avec le Gyroscope.

1. **Place de test neuve**, jamais la place du jeu. La publier en privé : sans cela, Studio ne donne aucune permission d'envoi. Y créer deux dossiers : `ServerStorage.Import` et `ServerStorage.Armes`.
2. **Importer le modèle** : `58A-gyroscope/58A-gyroscope.fbx`, par l'import 3D de Studio. « Scale Unit » sur Stud, « Import Only As Model » activé, « Merge Meshes » désactivé. « Upload to Roblox » est actif par défaut : le modèle part sur ton compte. S'il arrive 100 fois trop grand, voir `../PIEGES-CONNUS.md` (« Taille x100 »).
3. **Envoyer les images** nommées par `58A-gyroscope/manifeste.json` (elles sont dans `images/`), puis noter chaque numéro dans `identifiants.luau`, en face de l'empreinte de l'image. L'équipe l'a fait par l'interface Open Cloud de Roblox (`../studio/CONSIGNES.md`, « Envoyer les fichiers »). À la main, Studio sait importer plusieurs images à la fois par son gestionnaire de fichiers (Asset Manager) : non essayé ici. Les images de métal entièrement noires n'ont pas été envoyées exprès (`54B_glace_metal`, `58A_courant_metal`, `58A_disque_metal`) : les laisser vides.
4. **Ranger les modules** dans `ServerStorage.Import`, en ModuleScript : `Montage` (contenu de `Montage.luau`), `identifiants`, `Reglages`, `Vitrine`, et la fiche de l'arme, **nommée par son code** : `58A-gyroscope` (contenu de `58A-gyroscope/manifeste.luau`).
5. **Monter**, dans la barre de commande de Studio. `brut` est le modèle tel qu'il vient d'être importé :

```lua
local I, A = game.ServerStorage.Import, game.ServerStorage.Armes
local CODE = "58A-gyroscope"
local brut = workspace[CODE]                    -- à adapter : le modèle importé, là où Studio l'a posé et sous le nom qu'il lui a donné
local m = Instance.new("Model"); m.Name = CODE
-- cloner les pièces : ne jamais modifier le modèle importé lui-même, c'est un package
for _, d in brut:GetDescendants() do if d:IsA("MeshPart") then d:Clone().Parent = m end end
brut:Destroy(); m.Parent = A
local M, fiche = require(I.Montage:Clone()), require(I[CODE]:Clone())
M.monter(m, fiche, require(I.identifiants:Clone()))
print(M.verifier(m, fiche))                     -- doit être vide
```

   Si `monter` refuse la forme (« écart » de quelques pour cent) alors que le fichier est bon, le modèle est arrivé tourné : `../PIEGES-CONNUS.md`, lignes « modèle tourné », donne la correction à faire sur les clones avant `monter`.
6. **Régler la lumière** : `require(I.Reglages).appliquer(m, fiche)`, après `monter`. Réglages des autres armes : `../studio/README.md`.
7. **Comparer** : `require(I.Vitrine).montrer("58A-gyroscope", "droite", 47.75)`, puis une capture d'écran. Le troisième nombre est la focale de la caméra Blender de l'image validée : valeur `focale` de `../58A-gyroscope/camera.json`. Côtés possibles : `droite`, `gauche`, `joueur`.
8. **Tenir l'arme en vue du joueur** : copier les armes montées dans `ReplicatedStorage.ArmesEssai`, les modules de `../effets/` dans `ReplicatedStorage.Effets`, et `EssaiArme.client.luau` en LocalScript nommé `EssaiArme` dans `StarterPlayer.StarterPlayerScripts`. Cette version ne branche que les effets du Gyroscope. `../studio/effets/EssaiArme-branche.client.luau` les branche pour toutes les armes, mais n'avait pas encore tourné en jeu.

Sans aucun numéro d'image, l'arme se monte en gris : place, taille et mécanismes se vérifient déjà.

## Ce qui a été appris dans Studio

- Le modèle inséré arrive parfois tourné d'un angle quelconque autour de Y, et `Montage` ne corrige que les quarts de tour. Avant `monter`, appliquer à tous les clones la même rotation inverse : `local q = premièrePièce.CFrame.Rotation`, puis pour chaque pièce `x.CFrame = q:Inverse() * x.CFrame` (formule notée par l'équipe, vérifiée par elle sur la Caténaire).
- Cloner les pièces du modèle importé dans un nouveau `Model` au lieu de les modifier sur place : le modèle importé est un package.
- Sous `Racine`, une liaison peut porter le même nom qu'un point d'attache : chercher avec `IsA("Attachment")`.
- La teinte de lumière (`EmissiveTint`) est lue en linéaire : `Montage.luau` ne la convertit pas.
- `require` garde l'ancienne version d'un module modifié : cloner le module avant `require`.
- Les lumières sortent presque toujours trop fortes : gain vers 0,45 dans `Reglages.luau`.
