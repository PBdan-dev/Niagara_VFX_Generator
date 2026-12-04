# 12 — Impact

## Composition typique
| # | Couche | Timing |
|---|---|---|
| 0 | Temps calme / micro-anticipation | juste avant |
| 1 | Flash (1 particule) + lumière | 1–3 frames |
| 2 | Forme d'impact (étoile, éclat directionnel) | 0,05–0,15 s |
| 3 | Onde(s) de choc (anneau mesh, particules polaires) | 0,1–0,3 s |
| 4 | Étincelles / éclats directionnels (sens du coup) | 0,2–0,5 s |
| 5 | Matière selon la surface (poussière, éclats de roche, gouttes) | 0,3–1 s |
| 6 | Fissures / décal au sol | persiste |

## Rendu / matériau
- Forme d'impact **anguleuse et directionnelle**, pas un rond parfait.
- Sphère découpée + meshes lumineux dans les fissures (« lumière qui filtre »).
- Réutiliser la texture du muzzle flash pour les étincelles.
- Post-process ponctuel (flou radial, aberration) et secousse caméra : hors NS, à signaler au gameplay.

## Meshes / textures
- Flash_Proc (flash + lumière), Debris_Mesh_Proc, anneau mesh Python, textures étoile/éclat Python ou Flux.

## Réglages Niagara
- Burst unique ; User param Direction (vecteur) pour orienter éclats et étincelles.
- Spawn en coordonnées polaires pour les ondes.

## Pièges
- Impact « rond » sans direction = mou.
- Tout au même instant : décaler les couches de quelques frames.
- Impact qui masque la cible ou le viseur.

## Nos acquis
- Flash_Proc 3,0 ; Strike_Baked 4,5 (impact de foudre).

## Sources
- 80.lv — *Trail & Impact VFX Production* (fissures, énergie, rochers, poussière, ondes, temps calme avant le coup) : https://80.lv/articles/trail-impact-vfx-production
- 80.lv — *Creating Stylized Combat VFX in The Legend of Zelda Style* (sphère découpée + lumière dans les fissures, étincelles réutilisées) : https://80.lv/articles/creating-stylized-combat-vfx-in-the-zelda-style/
- Real Time VFX — *Groundbreaking lava attack* (retour : impact plus anguleux et directionnel) : https://realtimevfx.com/t/groundbreaking-lava-attack-vfx-breakdown/17186
- Game Developer — *VFX as game design tools* (forme, timing, échelle, contraste) : https://gamedeveloper.com/design/vfx-as-game-design-tools-the-ludology-of-vfx-in-god-of-war-ragnarok-and-halo-infinite
