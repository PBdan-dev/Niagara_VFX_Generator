# 16 — Décals au sol (brûlures, fissures, givre, cercles)

## Trois méthodes (du plus fiable au plus simple)
| Méthode | Avantage | Limite |
|---|---|---|
| **Decal Renderer Niagara** (matériau Deferred Decal) | vrai décal, épouse le relief, piloté par particule | DBuffer : chevauchements ne se mélangent pas ; pas mobile |
| **Mesh cube + matériau qui projette** (WorldPositionBehindTranslucency) | additif/translucide possible (fissures émissives) | étirement sur pentes fortes ; plus complexe |
| Sprite/mesh plat couché (+ depth fade) | simple, émissif facile | flotte ou traverse sur sol irrégulier (notre GroundMark_Flux 2,8) |

## Matériau de décal (Unreal)
- Domaine **Deferred Decal** ; blend Translucent ou Alpha Composite (DBuffer) ; Modulate retombe sur Translucent.
- Canaux : couleur, rugosité, normale ; la réponse du matériau récepteur (Decal Response) filtre ce qui est reçu.
- Fondu : opacité pilotée par paramètre (Dynamic Parameter en Niagara) ; « Decal Screen Size Fade » coupe les petits décals.
- Émissif (fissures de lave, runes) : passer par la méthode mesh-cube ou un plan additif superposé au décal.

## Animation typique
- Apparition : masque sphérique qui grandit (givre, brûlure) ou érosion par bruit.
- Tenue longue, puis fondu lent (2–5 s) ; jamais de disparition sèche.

## Textures (nos outils)
- Masques N&B Flux ou Python (Voronoi pour fissures, bruit pour brûlures) ; normal map dérivée de la hauteur.

## Pièges
- Sprite couché = pas un décal (audit 04/12).
- Décal trop épais (box) qui projette sur les murs et personnages.

## Sources
- Epic — *Decal Materials in Unreal Engine* : https://dev.epicgames.com/documentation/en-us/unreal-engine/decal-materials-in-unreal-engine
- Epic — Référence des renderers Niagara (Decal Renderer : Source Mode, Material, Screen Size Fade) : https://dev.epicgames.com/documentation/en-us/unreal-engine/render-module-reference-for-niagara-effects-in-unreal-engine
- Real Time VFX — *[Niagara 4.25] Particle Decals Mini Tutorial* (mesh cube + WorldPositionBehindTranslucency, orientation, masque Z, limites) : https://realtimevfx.com/t/niagara-4-25-particle-decals-mini-tutorial/13177
- 80.lv — *Ice Spikes VFX Production* (décal de givre qui grandit depuis un masque sphérique) : https://80.lv/articles/ice-spikes-vfx-production-tips-and-tricks
