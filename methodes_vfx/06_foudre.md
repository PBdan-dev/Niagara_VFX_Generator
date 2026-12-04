# 06 — Foudre / électricité

## Composition typique
| Couche | Rôle | Timing |
|---|---|---|
| Arc principal (mesh ou ribbon/beam) | forme | 0,05–0,2 s, re-tirage rapide |
| Arcs secondaires décalés dans le temps | richesse | en grappe |
| Flash + lumière (ou sprite additif si budget serré) | punch | 1–3 frames |
| Étincelles | énergie | 0,2–0,5 s |
| Onde de choc / distorsion (sphère qui grandit) | impact | courte |
| Brûlure sol (décal) | ancrage | persiste |

## Rendu / matériau
- **Texture d'éclair qui défile en U** le long du mesh, pilotée par Dynamic Parameter.
- Jitter/déformation du beam pour animer l'arc.
- Flipbook dessiné (sprite étiré entre 2 points) pour un style cartoon.
- Cœur blanc, halo coloré ; une frappe plus courte paraît plus puissante.

## Meshes / textures (nos outils)
- Meshes d'arc Python : polyligne fractale + balayage en croix (2 plans à 90°) → lisible sous tous les angles ; UV U le long de l'arc.
- Flipbooks d'éclair Python (Lightning_Proc) ou Flux.

## Réglages Niagara
- Beam/ribbon entre 2 points (User params Start/End) ou mesh orienté.
- Re-spawn à haute fréquence avec seed différente = scintillement.
- Variante directionnelle : particules attirées vers le point d'impact.

## Pièges
- Arc unique plan = disparaît de profil → croix de plans ou mesh tubulaire.
- Rythme trop régulier : varier délai et durée.

## Nos acquis
- Strike_Baked 4,5 ; Lightning_Proc 4,25 ; Lightning_Continuous_Flux 3,75 (boucle). LightningCage 3,5.

## Sources
- Real Time VFX — *Discharge Strike, VFX Breakdown* (UE4 + Houdini : meshes balayés en croix, U défilant par Dynamic Parameter, grappes décalées, lumière, distorsion, timing) : https://realtimevfx.com/t/discharge-strike-vfx-breakdown/10878
- 80.lv — *Learn How to Create Electrocuting Lightning VFX with UE5's Niagara* (beams depuis un squelette, jitter ; détail en vidéo) : https://80.lv/articles/learn-how-to-create-electrocuting-lightning-vfx-with-ue5-s-niagara
- Defold — *Lightning VFX* (sprite flipbook 12 images étiré entre 2 points) : https://defold.com/2024/03/14/Lightning-VFX/
