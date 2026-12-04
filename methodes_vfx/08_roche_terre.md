# 08 — Roche / terre (débris, éclats, pics qui surgissent)

## Composition typique
| Couche | Rôle | Timing |
|---|---|---|
| Anticipation : fissures au sol, cailloux qui tremblent/lévitent | « lutte » avant la sortie | 0,2–0,5 s |
| Fissures lumineuses (décal émissif) | lisibilité | apparaissent avec l'impact |
| Pics / blocs qui surgissent (meshes) | silhouette | sortie rapide, overshoot, puis tenue |
| Éclats anguleux au sol | matière | au pic |
| Débris avec gravité (rebond, rétrécissement en fin de vie) | poids | 0,5–1,5 s |
| Poussière (persiste plus longtemps, une partie se dépose au sol) | ancrage | 1–2 s |
| Onde de choc (anneau ou cylindre dentelé) | impact | très courte |

## Rendu / matériau
- Roche stylisée : shading plat à 2–3 paliers, arêtes claires, texture peinte ; pas de sphère parfaite.
- Fissures : texture d'impact inversée/contrastée sur l'émissif, intensité pilotée par l'alpha.
- Formes **anguleuses** pour la roche, opposées aux anneaux ronds de l'impact.
- Décaler d'1–2 frames certaines apparitions.

## Meshes / textures (nos outils)
- Pics/blocs Python (prismes irréguliers, bevel) ou meshes de la bibliothèque 0_Meshes3D ; fragments = Debris_Mesh_Proc.
- Pas de fracture Houdini : fragments pré-modélisés + apparition par montée hors du sol (masque de profondeur / mesh qui sort du sol).
- Fissures et décal sol : Flux (masque N&B) ou Python (Voronoi).

## Réglages Niagara
- Débris : vitesse initiale + **accélération** ajoutée (gravité seule = débris qui flottent), collision avec rebond, taille → 0 en fin de vie.
- Poussière : durée de vie variée, Drag fort.

## Pièges
- Débris qui flottent (gravité trop faible, pas d'accélération).
- Poussière illisible qui ressemble à de la fumée : la poser au sol, couleur terre.
- Pas d'anticipation = sortie sans poids.

## Nos acquis
- Debris_Mesh_Proc 3,3 (collision). GroundMark_Flux 2,8 (sprite couché, à remplacer par un vrai décal).

## Sources
- Real Time VFX — *Earth projectile* (retours : roche compactée, accélération + rétrécissement des débris, poussière au sol, anticipation de « lutte ») : https://realtimevfx.com/t/earth-projectile/7204
- 80.lv — *CrocoWarrior VFX Breakdown* (impact au sol avec overshoot, cailloux avec gravité, fissures lumineuses, onde dentelée) : https://80.lv/articles/004adk-crocowarrior-vfx-breakdown
- Real Time VFX — *Groundbreaking lava attack [VFX Breakdown]* (éclats anguleux vs anneaux ronds, décalage d'1–2 frames) : https://realtimevfx.com/t/groundbreaking-lava-attack-vfx-breakdown/17186
- 80.lv — *Creating Earth Slam Attack VFX in Unity* (fissures, masque de profondeur, rocher qui émerge ; détail en vidéo) : https://80.lv/articles/creating-earth-slam-attack-vfx-in-unity
