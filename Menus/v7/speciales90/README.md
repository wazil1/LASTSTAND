# Survie 90 · Armes spéciales · 29 décembre 2026

Ouvrir [la copie jouable](../../LAST-STAND-SURVIE-90-SPECIALES.rbxl) et lancer une mission au clavier. Appuyer sur 5 pour prendre ou ranger, 6 pour changer, clic gauche pour tirer, clic droit pour viser, R pour recharger et N pour inspecter. Les touches 1 et 2 ou la molette rendent la main à l’armement classique.

## Périmètre

La copie réunit PARTICULES-V2 et [les sources de l’équipe](../../../armes-speciales/integration/README.md) au commit 64e1888. Les codes des armes restent indépendants des fiches LS. Les valeurs d’essai, la réserve infinie et l’accès en mission sont conservés. Les raccourcis de démonstration et d’invincibilité sont désactivés. Aucune modification du menu Équipement, de la boutique ou des sauvegardes joueur.

Les sept FBX donnent 202 pièces. Les couleurs proviennent des atlas échantillonnés par triangle. Les matériaux spéciaux et articulations utilisent les manifestes. Le rendu diffère du montage PBR de l’auteur. Les modèles et gants sont préparés dans le lobby. Les profils fixes du décor utilisent aussi du contenu figé pour libérer de la mémoire.

## Contrôles locaux

- Compilation de 30 scripts et relecture des 1 434 sources. Les 1 404 autres sources de la base sont identiques.
- Studio solo sur Halles puis Vegas. Tir du Patin, recharge de 4 à 5 et retour avec 1. Sur Vegas, tir des sept variantes avec décompte serveur, mains présentes, aucune pièce simplifiée et retour avec 2. Le compteur CAP63 de Halles retrouve 2 226.
- L’avertissement de type d’asset 203785492 existe aussi dans la base. Les dégâts par ennemi, la coopération, les autres cartes et les petites configurations restent à valider. Aucun essai tactile ou manette.

## Reconstruire sur ce poste

Depuis la racine de l’atelier local, utiliser Blender 4.0 en arrière-plan avec --factory-startup --python-exit-code 1 --python Menus/v7/speciales90/extraire.py puis lancer python Menus/v7/speciales90/assembler.py. La reconstruction dépend de la base locale PARTICULES-V2, de architecture90/avion148.py, coop/build.py, perf21/audit.py, LZ4 et des outils Luau. Ces dépendances locales ne sont pas toutes suivies par Git. Conserver la livraison précédente avant de changer de version.

SHA-256 de la base B0CAAD9812F0ECA92A1501F8D300D2DA72D75CAD042A3ACFA56B7F4BC5961D92

SHA-256 de la livraison 94FA13678938DE34643772D8014645695A3A4CAEAA8A22CECF37ED2184EF6DC0
