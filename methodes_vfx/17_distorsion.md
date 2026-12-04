# 17 — Distorsion (chaleur, onde de choc, portail)

## Usages
- Chaleur au-dessus d'un feu ; onde de choc d'explosion/impact (sphère ou anneau qui grandit) ; bord de portail ; aura d'énergie.

## Rendu / matériau
- Matériau Translucent, réfraction pilotée par une **normal map** (texture défilante) × masque doux (SphereMask ou dégradé radial).
- **Refraction Mode** : *Pixel Normal Offset* pour grandes surfaces planes (sans normal map : aucun effet ; ~2,0 = léger) ; *Index of Refraction* pour petits objets courbes.
- Intensité pilotée par Dynamic Parameter / courbe de vie (ex. 1,1 → 1,0 = s'éteint).
- Alternative stylisée moins chère : distorsion des **UV** des autres couches (flow map 2 canaux), sans lire le frame buffer.

## Meshes / textures
- Sphère ou anneau Python pour les ondes ; normal maps Python (dérivées d'un bruit) ou Flux.

## Réglages Niagara
- Sprite/mesh dédié, taille qui grandit vite, vie courte (onde) ou boucle lente (chaleur).

## Pièges
- La réfraction screen-space dépend de la qualité de rendu : prévoir une version sans distorsion sur les réglages bas.
- Distorsion trop forte = effet « verre » ; garder discret.
- Coût : grands sprites plein écran.

## Nos acquis
- Distortion_Proc 2,0 (à améliorer).

## Sources
- Epic — *Refraction Using Pixel Normal Offset* : https://dev.epicgames.com/documentation/en-us/unreal-engine/refraction-using-pixel-normal-offset-in-unreal-engine
- Abhishta Gatya — *Mesh Local Distortion Effect in UE5* (normale bruitée × SphereMask, Custom Stencil, coût/qualité) : https://abhishtagatya.github.io/posts/mesh-local-distortion-effect-in-ue5
- 80.lv — *Creating a Campfire VFX in UE4* (distorsion chaleur : normal map + masque doux + réfraction, courbe 1,1 → 1) : https://80.lv/articles/creating-a-campfire-vfx-in-ue4
- 80.lv — *Creating Stylized Combat VFX in The Legend of Zelda Style* (flow map 2 canaux pour tirer les pixels) : https://80.lv/articles/creating-stylized-combat-vfx-in-the-zelda-style/
