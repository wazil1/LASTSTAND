# Outils Blender communs

| Fichier | Rôle |
|---|---|
| `plugins.py` | fonctions qui appellent les plugins Blender : `boulon_vrai`, `ecrou_vrai`, `engrenage`, `ressort_vrai`, `casser`, `cables_vivants`, `moteur`, `roulement`, `cuire_textures` |

Utilisé par l'Azote (`armes/54C-azote/arme.py`) et le Gyroscope (`armes/58A-gyroscope/crosses.py`, `interieurs.py`, `pistolets.py`), qui le chargent par un chemin relatif : ne pas déplacer ce dossier.

Chaque fonction active son plugin toute seule et s'arrête avec `plugin absent : <nom>` s'il n'est pas installé. Installation : `../DEMARRER.md`, partie 3.
