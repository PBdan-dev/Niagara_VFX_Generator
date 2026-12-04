# 14 — Soin / buff

## Composition typique
| Couche | Rôle |
|---|---|
| Cercle au sol (motif, tuiles, runes) | zone, ancrage |
| Cœur pulsant / colonne douce | source |
| Courbes lumineuses ascendantes (ribbons en spirale) | élévation |
| Symboles (croix, feuilles) qui montent **lentement** | lecture « soin » |
| Étincelles douces | finition |

## Rendu / matériau
- Rythme **lent et doux** : un rythme rapide paraît menaçant. Symboles plus grands, moins nombreux, durée plus longue.
- Couleurs : vert/jaune/blanc ou bleu → jaune ; palette commune pour tous les buffs du jeu.
- Contraste optionnel : assombrir légèrement la cible (≤ 50 %) pour faire ressortir la lumière.
- Tuiles au sol animées par sinus (vague qui traverse le motif).

## Meshes / textures
- Disque/cylindre ouvert Python ; symboles Python (vectoriel) ou Flux ; ribbons en spirale (Trail_Flux).

## Réglages Niagara
- Boucle ; vitesse ascendante faible + Drag ; taille ease-in/ease-out ; spirale par Vortex Force ou orbite.

## Pièges
- Trop d'éléments rapides = effet agressif. Croix trop petites = illisibles.

## Nos acquis
- Soin : complexe à convertir en NS (liste « à faire »).

## Sources
- Real Time VFX — *Anton Lindgren: Sketch #25 Heal* (tuiles animées par sinus, courbes ascendantes, retours sur le rythme et la taille des croix, assombrissement 50 %) : https://realtimevfx.com/t/anton-lindgren-sketch-25-heal/9704
- Game Developer — *VFX as game design tools* (palette commune par famille d'effets) : https://gamedeveloper.com/design/vfx-as-game-design-tools-the-ludology-of-vfx-in-god-of-war-ragnarok-and-halo-infinite
- Limite : peu de breakdowns techniques détaillés trouvés pour ce type ; compléter par l'inspection des NS de soin des packs.
