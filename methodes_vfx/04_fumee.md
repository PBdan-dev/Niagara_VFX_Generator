# 04 — Fumée stylisée

## Composition typique
| Couche | Rôle |
|---|---|
| Bouffées principales (flipbook ou sphères) | volume, silhouette |
| Filaments / volutes fines | détail, bord |
| Voile bas au sol (depth fade) | ancrage |
| (option) particules sombres | contraste sur fond clair |

## Rendu / matériau
- Texture N&B : cellules inversées + warps successifs → filaments ; forme douce (paraboloïde) × bruit ; Slope Blur pour des bords transparents.
- **Atlas 2×2** de 4 variantes de bouffées, choix aléatoire à l'apparition (pas de SubUV : atlas dédié, cf. pièges projet).
- Cel : seuil de luminance → 2–3 paliers (lumière / ombre), normales dérivées de la hauteur (HeightToNormal) pour un éclairage stylisé.
- Fumée en **sphères masquées par bruit** + Fresnel qui fond en fin de vie (alternative bon marché).
- Érosion pilotée par la vie : la bouffée se déchire au lieu de baisser en alpha.
- Depth fade obligatoire.

## Meshes / textures (nos outils)
- Flipbook cuit Python/Flux (Smoke_Flux, DarkSmoke). Pas de sim temps réel.
- Option avancée (hors périmètre actuel) : VAT de mesh fumée cuit depuis Houdini.

## Réglages Niagara
- Taille qui grossit (ease-out), rotation lente, Drag, vitesse vers le haut décroissante.
- Couleur : rampe de durée de vie ; MI_Smoke_Flux ignore la couleur particule → passer par la rampe du matériau.

## Pièges
- Bords nets d'atlas visibles → marge noire dans chaque case.
- Fumée claire additive invisible sur fond clair.
- Répétition d'une seule variante.

## Nos acquis
- Smoke_Flux 4,2 (retenu) ; DarkSmoke_Pack (ne jamais enregistrer NS_B_DarkSmoke_Pack).

## Sources
- Real Time VFX — *Stylized Smoke Texture (Substance Designer Breakdown)* (MarinaVFX, 2025 : filaments, 4 variantes 2×2, Slope Blur, Histogram Scan) : https://realtimevfx.com/t/stylized-smoke-texture-substance-designer-breakdown/30038
- Real Time VFX — *Dmitry Kurbanau VFX Sketchbook* (fumée toon Substance : Vector Morph pour l'enroulement, HeightToNormal) : https://realtimevfx.com/t/toon-smoke-unity-vfx-with-substance/11387
- 80.lv — *Creating a Campfire VFX in UE4* (fumée stylisée = sphères masquées par bruit + Fresnel) : https://80.lv/articles/creating-a-campfire-vfx-in-ue4
- Epic Developer Community — *Procedural Stylized Smoke* (flipbook Houdini stylisé, VAT dans Unreal) : https://forums.unrealengine.com/t/community-tutorial-procedural-stylized-smoke/593751
