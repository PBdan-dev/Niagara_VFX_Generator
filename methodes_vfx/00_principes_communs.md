# 00 — Principes communs à tous les VFX

À lire avant toute fiche de type. Vérifié le 04/12/2026.

## Structure temporelle (toujours)
- **Anticipation → pic → dissipation** (« buildup, climax, aftermath ») pour chaque émetteur, pas seulement pour l'effet entier.
- Pic court et franc ; dissipation plus lente que l'apparition (laisser lire la taille finale).
- Décaler d'1–2 frames certains éléments pour casser la perfection mécanique.
- Varier les durées de vie : une durée uniforme se voit.

## Lisibilité
- Silhouette distincte par effet ; palette commune par famille d'effets ; contraste avec le décor.
- Valeur : cœur clair/chaud, bords sombres/saturés. Le blanc au centre, jamais sur le bord.
- Ce qui compte, c'est le choix des éléments : « 70 % du VFX, c'est décider quels seront les éléments ».

## Rendu stylisé (boîte à outils)
- **Érosion / seuil** sur texture N&B : `saturate((tex - seuil) / douceur)` ou nœud SmoothStep **dans le matériau** (pas dans un script Niagara : refusé).
- **Seuils en paliers** (texture d'érosion à valeurs plates) = aspect dessiné main.
- **Rampe de couleur** pilotée par la même valeur que l'érosion, avec un seuil différent pour l'émissif et l'opacité.
- **Panner** : 2 textures à vitesses/directions différentes, multipliées ou additionnées, contre la répétition.
- **Distorsion UV** par une texture de bruit défilante, moins chère qu'un flipbook.
- **Temps quantifié** (floor(time × fps)/fps) pour un rendu « 12 images/s ».
- **Paramètres dynamiques** (Dynamic Parameter) pour piloter érosion, décalage UV, intensité par particule.
- **Texture empaquetée** : 1 masque par canal (R émission, G érosion, B distorsion, A forme).
- **Depth fade** sur tout ce qui touche le sol.

## Règles du projet rappelées
- Pas de simulation temps réel : tout est cuit (flipbook, mesh, texture).
- Billboard = s'écrase vu de dessus → colonnes/troncs/anneaux en **mesh**.
- Plans plats vus de biais : cacher la tranche par alpha en dégradé + lueur + durée courte.
- Additifs invisibles sur fond clair : prévoir une couche alpha-blend sombre.
- Un seul NS_* par effet.

## Sources
- GDC 2017 — *Visual Effects Bootcamp: Artistic Principles of VFX* (Chamberlain, Blizzard ; Keyser, Riot) : https://gdcvault.com/play/1023943/Visual-Effects-Bootcamp-Artistic-Principles
- Riot Games — Art Education, Visual Effects (principes et ressources) : https://www.riotgames.com/en/artedu/visual-effects
- Antonio Gil Herrera — *VFX as game design tools* (God of War Ragnarök, Halo Infinite : forme, couleur, timing, échelle) : https://gamedeveloper.com/design/vfx-as-game-design-tools-the-ludology-of-vfx-in-god-of-war-ragnarok-and-halo-infinite
- Simon Trümpler — *Stylized VFX in RiME* (Unreal Fest Europe 2018) : https://www.unrealengine.com/events/unreal-fest-europe-2018/stylized-vfx-in-rime — vidéo via https://realtimevfx.com/t/talk-video-stylized-vfx-in-rime/2503
- Epic — Référence des renderers Niagara : https://dev.epicgames.com/documentation/en-us/unreal-engine/render-module-reference-for-niagara-effects-in-unreal-engine
