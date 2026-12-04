# 07 — Glace

## Composition typique
| Couche | Rôle | Timing |
|---|---|---|
| Givre au sol (décal qui grandit depuis un masque sphérique) | annonce, ancrage | avant les pics |
| Sol soulevé / fissuré | anticipation | juste avant |
| Pics / cristaux (meshes) | silhouette | sortie rapide avec **squash & stretch**, léger overshoot |
| Éclats / débris de glace | impact | au pic |
| Brume froide, particules de neige | ambiance | autour |
| Fin : **effondrement** (pas de rétrécissement), flaque, brume d'évaporation | dissipation | fin |

## Rendu / matériau
- Shader glace : rampe bleu-cyan → blanc sur les arêtes (Fresnel), normales pour les reflets, fausse profondeur (bump offset / parallax) optionnelle.
- Teinte variée par instance (hue shift léger) + échelle aléatoire contre la monotonie.
- **Limiter l'intensité HDR** : trop de bleu brillant = bouillie de bloom.
- Apparition par érosion de bas en haut (masque vertical) ou montée du mesh hors du sol.

## Meshes / textures (nos outils)
- Pics et cristaux Python (prismes facettés, UV simples), modules regroupables ; ou meshes de la bibliothèque 0_Meshes3D.
- Débris : Debris_Mesh_Proc (fragments low-poly, collision).
- Décal de givre : texture Flux/Python (voir 16_decals_sol).

## Réglages Niagara
- Mesh renderer, orientation aléatoire autour de la normale du sol, échelle par courbe (0 → 1,1 → 1).
- Synchroniser brume, neige et secousse caméra sur la séquence principale.

## Pièges
- Rétrécir les pics pour les faire disparaître = mou ; préférer chute/dissolution.
- Tout en bleu saturé = illisible.

## Nos acquis
- IceSpell_v2 « très bien ».

## Sources
- 80.lv — *Ice Spikes VFX Production: Tips and Tricks* (David Dessantis, UE4 : pics modulaires, sol décalé avant les pics, décal à masque sphérique, débris contrôlés, synchronisation) : https://80.lv/articles/ice-spikes-vfx-production-tips-and-tricks
- Real Time VFX — *Three Ice Pillars [Unity]* (échelle + hue shift aléatoires, squash & stretch, effondrement, HDR réduit) : https://realtimevfx.com/t/three-ice-pillars-unity/12906
- 80.lv — *How to Create a Snow-Based Impact VFX in UE5* (Lydia Jara : fragments simplifiés, shader glace, ondes polaires, flipbooks fumée) : https://80.lv/articles/how-to-create-a-snow-based-impact-vfx-in-ue5
