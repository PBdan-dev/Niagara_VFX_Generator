# 13 — Portail / téléportation

## Composition typique
**Portail (boucle)** : disque/vortex central (mesh plat à matériau en spirale) + anneau de bord lumineux + étincelles en orbite (tore) + anneau intérieur qui « déborde » + fond noir translucide (profondeur) + lumière.
**Téléport (ponctuel)** : anticipation (particules aspirées), colonne/flash, dissolution du personnage (voir 18), réapparition inverse.

## Rendu / matériau
- Vortex : UV polaires (angle, rayon) ; défilement de l'angle + torsion selon le rayon ; érosion par bruit.
- Shader **noir translucide** derrière le disque = profondeur.
- Distorsion légère au bord (voir 17).
- Dynamic Parameter : décalage UV, intensité de distorsion, seuil de dissolution.

## Meshes / textures
- Disque Python à UV polaires ; tore Python ; textures spirale/bruit Python.

## Réglages Niagara
- Étincelles : Shape Location **tore**, **Vortex Force** + Drag (flux souple autour du tore), taille par courbe.
- Anneau intérieur : sprites 2–5, vie 0,5–1,5 s, Add Velocity en cône.
- Bounds fixes, GPU si beaucoup de particules.

## Pièges
- Disque plat vu de profil = trait : bord épais (tore) + lueur, ou limiter l'angle de vue.
- Spirale qui tourne trop vite = hypnotique, illisible.

## Nos acquis
- Teleport_v2 « bien, propre ». Portail : complexe à convertir en NS.

## Sources
- Epic (UEFN) — *Mystic Portal 1: Create Spark Particles* (tore, Vortex Force, Drag, bounds fixes) : https://dev.epicgames.com/documentation/en-us/fortnite/mystic-portal-1-create-spark-particles-in-unreal-editor-for-fortnite
- Epic (UEFN) — *Mystic Portal 2: Create Inner Portal Ring* : https://dev.epicgames.com/documentation/fortnite/mystic-portal-2-create-inner-portal-ring-in-unreal-editor-for-fortnite
- Real Time VFX — *[UE5.5 Niagara FX] Energy Portal, Custom Shaders & Flipbook Particles* (Dynamic Parameters UV/distorsion/dissolve, shader noir translucide) : https://realtimevfx.com/t/ue5-5-niagara-fx-energy-portal-custom-shaders-flipbook-particles/29023
