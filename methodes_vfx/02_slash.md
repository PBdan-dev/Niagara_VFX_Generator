# 02 — Slash / coup d'arme

## Composition typique
| Couche | Rôle | Timing |
|---|---|---|
| Mesh croissant principal (arc) | silhouette du coup | 0,1–0,3 s, apparaît au moment où le coup prend de la force |
| Voile secondaire (mesh plus large, plus doux) | momentum | légèrement décalé, fond plus lentement |
| Lueur / halo additif | cache les tranches, punch | très court |
| Étincelles étirées le long de l'arc | vitesse | 0,2–0,5 s |
| Éclaboussures / débris (atlas 4 sprites) | matière (sang, venin, feu) | après le pic |
| Impact (si contact) | voir fiche Impact | — |

## Rendu / matériau
- Mesh anneau/croissant avec **masque alpha** couvrant le centre ; texture de bruit qui **défile en U** = mouvement du slash.
- Détail de lame = 2 textures multipliées ; rampe de couleur + glow + bloom.
- Flux du matériau **aligné sur le sens et l'amplitude** du mouvement.
- Bords : alpha doux (masque × dégradé de bord), jamais d'aplat dur visible de biais.
- Dissolution des éclaboussures par carte de dissolve.
- Fusionner 2 traînées (cœur + voile) pour contrôler l'élan.

## Meshes / textures (nos outils)
- Croissant Python à **UV propres** : U le long de l'arc, V du rayon intérieur vers l'extérieur (les lattices déforment les UV ; une courbe génère le meilleur résultat).
- Ou mesh croissant repris des packs (Slash_Flux, bibliothèque 0_Meshes3D).
- Textures : stries défilantes, masque d'érosion, atlas d'éclaboussures (Flux ou Python).

## Réglages Niagara
- Mesh renderer, orientation fixe dans le repère du personnage ; User params : angle d'arc, miroir, durée, échelle.
- Dynamic Parameter : progression du défilement U et seuil d'érosion par particule.
- Durée totale courte (0,2–0,6 s) : la brièveté cache les défauts de plans.

## Pièges
- Plans plats visibles de profil → fondu tramé de tranche + halo (leçon Hack_And_Slash).
- Empiler des émetteurs sans logique (FireSlash v3 = 0) : chaque couche doit avoir un rôle du tableau.
- Lame blanche non voulue : vérifier la rampe.

## Nos acquis
- Slash_Flux (mesh croissant pack). NS_C_FireSlash_Single 3,5–4 ; variante Ribbon en cours.

## Sources
- 80.lv — *Creating Stylized Combat VFX in The Legend of Zelda Style* (Soenke Seidel : bandes courbes à alpha défilant, RGB = 3 masques, flow map, réutilisation) : https://80.lv/articles/creating-stylized-combat-vfx-in-the-zelda-style/
- Real Time VFX — *Venom Slash (breakdown)* (anneau + masque alpha, bruit défilant, 2 textures multipliées, atlas 4 éclaboussures) : https://realtimevfx.com/t/venom-slash-breakdown-of-the-effect-included/18903
- Real Time VFX — *Cyberslash* (comparaison de 4 méthodes de modélisation du mesh de slash et effet sur les UV) : https://realtimevfx.com/t/cyberslash-a-cyberpunk-project/24818
- 80.lv — *Trail & Impact VFX Production* (Guillermo Rossell, UE4 : ancrages sur l'arme, cœur + voile, phases) : https://80.lv/articles/trail-impact-vfx-production
