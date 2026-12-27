# Démarrer sur un PC vierge

Tout a été fait sous Windows 11, avec PowerShell 5.1 (celui livré avec Windows). Les commandes se lancent depuis le dossier `armes-speciales`.

## 1. Installer

| Logiciel | Version utilisée | Source | Pour quoi |
|---|---|---|---|
| Blender | 5.3.1 | blender.org | dessin, rendus, conversion |
| Roblox Studio | la dernière | create.roblox.com | montage et essais dans Roblox |
| Git | au choix | git-scm.com | récupérer ce dépôt |

- Installer Blender à l'emplacement proposé (`C:\Program Files\Blender Foundation\`) : les scripts `.ps1` le cherchent là et prennent le premier `blender.exe` trouvé. N'y laisser qu'une version.
- Une carte graphique NVIDIA est utilisée si elle existe (OptiX, sinon CUDA : deux façons de calculer sur la carte). Sans elle, Blender calcule sur le processeur : même résultat, plus lent.
- Les textes gravés utilisent les polices **Impact** et **Bahnschrift**, livrées avec Windows. Sans elles, le comportement n'a pas été essayé.
- Aucun Python à installer : celui de Blender suffit.
- Les scripts `.ps1` sont faits pour Windows. Rien n'a été essayé sur Mac ni sur Linux.
- PC de l'auteur : 16 Go de mémoire, carte NVIDIA. Aucun autre PC n'a été essayé.

Récupérer le dépôt :

```powershell
git clone https://github.com/wazil1/LASTSTAND.git
```

Les armes spéciales sont dans le dossier `armes-speciales`. Si ce dossier n'est pas sur la branche principale, il est sur la branche `armes-speciales` (`git switch armes-speciales`). Le fichier `.gitignore` de la racine écarte les images d'essai et les fichiers de travail.

Les mots du projet sont expliqués dans `GLOSSAIRE.md`.

## 2. Premier essai : rendre une arme

Le Patin ne demande aucun plugin. En petite qualité : 12 secondes sur le PC de l'auteur, plus sans carte graphique.

```powershell
powershell -ExecutionPolicy Bypass -File .\armes\52A-patin\rendre.ps1 -Sortie rendus\essai -Largeur 640 -Ech 8 -Vues hero
```

- L'image arrive dans `armes\52A-patin\rendus\essai\hero.png`. Compare-la à `armes\52A-patin\rendus\v2-deux-cotes\hero.png`.
- La commande affiche une ligne `ARME ... ok` puis le temps. `PAS A JOUR : hero` veut dire que l'image n'a pas été écrite.
- `OCCUPE` : un autre rendu tient le verrou `laststand-rendu`. Le script attend jusqu'à 8 minutes sans rien afficher avant de le dire. Relancer plus tard.
- Si rien ne s'affiche ou si l'image manque, lire les journaux : `%TEMP%\ls-52A-patin.txt` et `%TEMP%\ls-52A-patin-err.txt` (un couple par arme).
- L'avertissement `HIPEW initialization failed` est sans effet.
- `-Largeur` : largeur de l'image en pixels. `-Ech` : qualité, en nombre d'échantillons (8 pour un essai, 14 à 48 pour une belle image). `-Vues` : la ou les vues ; `hero` est la vue principale de l'arme.

**Plusieurs vues à la fois.** Avec `powershell -File`, une liste `hero,d1,d2` arrive collée en un seul mot : Blender rend bien les images, mais le script affiche un faux `PAS A JOUR`. Pour une liste, ouvrir une fenêtre PowerShell et taper :

```powershell
Set-ExecutionPolicy -Scope Process Bypass
```

```powershell
& .\armes\52A-patin\rendre.ps1 -Sortie rendus\essai -Largeur 640 -Ech 8 -Vues hero,d1,d2
```

La première ligne autorise les scripts pour cette fenêtre seulement. Les fiches écrivent souvent les commandes sous la forme `& .\...` : elles supposent cette ligne.

Chaque arme a son `rendre.ps1`. Les noms de vues sont dans son `README.md`.

## 3. Plugins Blender (Azote et Gyroscope seulement)

Sept plugins du catalogue officiel de Blender (`extensions.blender.org`, licence GPL) ont été installés pour le projet. Les armes finales en appellent cinq.

| Identifiant | Nom | Version utilisée | Appelé par |
|---|---|---|---|
| `boltfactory` | BoltFactory | 0.7.1 | Azote |
| `extra_mesh_objects` | Extra Mesh Objects | 0.4.1 | Azote, Gyroscope |
| `extra_curve_objectes` | Extra Curve Objects | 0.2.0 | Gyroscope |
| `cell_fracture` | Cell Fracture | 0.2.1 | Gyroscope |
| `mecanica_blender` | Mecanica | 1.23.0 | Azote, Gyroscope |
| `tech_cables` | Tech Cables | 1.5.2 | aucune arme finale |
| `mat_baker` | Mat-Baker | 1.2.0 | aucune arme finale |

Le plus simple : dans Blender, `Edit > Preferences > Get Extensions`, autoriser l'accès en ligne, chercher chaque nom et cliquer sur `Install`.

En ligne de commande (forme donnée par `blender --command extension install --help` ; pas réessayée telle quelle sur un PC vierge) :

```powershell
& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" --online-mode --command extension install --sync --enable boltfactory,extra_mesh_objects,extra_curve_objectes,cell_fracture,mecanica_blender
```

Sans ces plugins, l'Azote et le Gyroscope s'arrêtent avec `plugin absent : <nom>`. `outils/plugins.py` les active tout seul à chaque rendu.

## 4. Modifier une arme

1. Lire `armes/<code>/README.md` et `FINI.md`.
2. Changer `arme.py` (ou un module de `commun/`), rendre en petit, regarder l'image.
3. Rendre les vues validées en grand et les comparer aux images de `rendus/`.
4. Si la forme a changé, la conversion Roblox de cette arme est à refaire (étape 5).

## 5. Refaire la conversion vers Roblox

La méthode complète est dans `roblox/CONVERSION.md`, les outils dans `roblox/outils/README.md`. **Cette suite de commandes n'a pas été relancée depuis une copie du dépôt** : elle résume ce que les outils attendent. Dans une fenêtre PowerShell, pour le Patin :

```powershell
Set-ExecutionPolicy -Scope Process Bypass
$b = "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"
# Version légère (environ 20 s, sans carte graphique)
& $b -b --factory-startup --python roblox\outils\alleger.py -- roblox\52A-patin
# Dépliage des UV : donner TOUS les atlas de l'arme (liste dans roblox\52A-patin\README.md)
& .\roblox\outils\deplier.ps1 -Dossier roblox\52A-patin -Atlas bobines,couronne,crosse,dessus,induit,lueur,moteur,patin,poignee,rail
# Cuisson des images, assemblage et comparaison (long : plusieurs minutes par atlas).
# -Lots : les atlas à cuire, séparés par des virgules ; « a+b » cuit a et b dans le même passage
& .\roblox\outils\finir.ps1 -Dossier roblox\52A-patin -Lots "rail+dessus,crosse+poignee,bobines+couronne,induit+moteur,patin+lueur"
# Fichiers pour Roblox : modèle .fbx, fiche, images nommées
& $b -b --factory-startup --python-exit-code 1 --python roblox\import\manifeste.py -- roblox\52A-patin
```

Le regroupement des atlas dans `-Lots` est un exemple : la mémoire de la carte graphique décide de ce qui tient dans un passage.

Les fichiers de travail (`leger.blend`, `uv/`, `textures/`, `roblox.blend`) sont recréés dans `roblox/<code>/`. Ils ne sont pas dans le dépôt.

**Attention :** `manifeste.py` change le nom des images qui ont changé. Les images déjà envoyées sur Roblox ne se remplacent pas : chaque image changée est un nouvel envoi.

## 6. Monter une arme dans Roblox Studio

1. Lire `roblox/ACCES-ROBLOX.md` : les fichiers déjà envoyés sont privés et liés au compte de l'auteur.
2. Suivre `roblox/import/README.md` : place de test neuve, import du `.fbx`, envoi des images, `Montage.monter`, `Montage.verifier`.
3. Effets : `roblox/effets/README.md`.
4. Mettre une arme dans le jeu : `DANS-LE-JEU.md`.

Ne jamais travailler dans la place du jeu : toujours une place de test.
