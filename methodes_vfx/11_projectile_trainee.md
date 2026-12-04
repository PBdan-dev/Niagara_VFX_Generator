# 11 — Projectile + traînée

## Composition typique
| Phase | Couches |
|---|---|
| Départ (muzzle) | flash bref, quelques particules qui disparaissent instantanément |
| Vol | cœur (sprite + **mesh** pour la vue de dessus), halo, traînée ribbon, particules secondaires qui restent derrière |
| Fin | 1 particule « résiduelle » ≤ 1 s ; l'impact est un **NS séparé** (règle projet) |

## Rendu / matériau
- Traînée : ribbon avec texture qui défile, tiling par distance ; cœur + voile (2 ribbons) pour l'élan.
- Traînée complexe : cylindre en rotation à texture défilante plutôt qu'un ribbon plat.
- Étincelles étirées par la vitesse (alignement vélocité) = vitesse ; points ronds = magie.
- Hiérarchie : la majorité des particules disparaît en ~0,25 s, quelques-unes restent 1 s.

## Meshes / textures
- Cœur : sphère/étoile mesh ; traînée : Trail_Flux ; textures défilantes Python (stries floues, bruit étiré).

## Réglages Niagara
- Ribbon renderer : Facing Mode, **UV Tiling Distance**, tessellation ; spawn par distance parcourue (pas par temps) pour une traînée continue.
- Meshes : orientation sur vélocité, Inherit Velocity pour les particules secondaires.
- Spawn Rate élevé + Life Cycle Mode System (tutoriel Epic ribbon).

## Pièges
- Ribbon plat vu de face = trait fin : ajouter un 2e ribbon tourné à 90° ou un cylindre.
- Projectiles simultanés qui se superposent ; visibilité sur tous les fonds.
- Trop de couches transparentes = coût.

## Nos acquis
- Trail_Flux 3,4. Boule de feu / météorite : complexes à convertir en NS.

## Sources
- 80.lv — *Creating Projectiles in Unity* (ErbGameArt : départ instantané, ~0,25 s, cylindre en rotation, lisibilité, perf) : https://80.lv/articles/creating-projectiles-in-unity
- 80.lv — *Trail & Impact VFX Production* (cœur + voile, flux aligné sur le mouvement, étincelles étirées vs points) : https://80.lv/articles/trail-impact-vfx-production
- Epic — *How to Create a Ribbon Effect in Niagara* : https://dev.epicgames.com/documentation/unreal-engine/how-to-create-a-ribbon-effect-in-niagara-for-unreal-engine?lang=en-US
- Epic — Référence des renderers Niagara (ribbon : Facing Mode, UV Tiling Distance, Tessellation) : https://dev.epicgames.com/documentation/en-us/unreal-engine/render-module-reference-for-niagara-effects-in-unreal-engine
