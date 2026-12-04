# 05 — Eau / liquide

## Composition typique
| Couche | Rôle |
|---|---|
| Corps d'eau (mesh : vague, colonne, cascade, ribbon) | forme et direction |
| Écume (blanc) là où l'eau rencontre l'air | lisibilité, style |
| Gouttes / éclaboussures (sprites ou petits meshes) | énergie |
| Anneaux d'ondulation au sol | ancrage, impact |
| Brume légère | transition |

## Rendu / matériau
- **2 textures N&B défilant** à vitesses/directions différentes, additionnées + normal map défilante.
- Opacité **cutout à seuil dur** (opaque ou transparent, rien entre) = rendu stylisé net.
- Couleur : lerp bleu → blanc piloté par le masque défilant et la vertex color (bas de cascade plus blanc).
- **UV déformées** volontairement pour accélérer/ralentir le flux par zones ; couture UV à l'arrière.
- Déplacement de vertex (WPO) le long des normales, piloté par la même texture.
- Couches séparées dans une map RGBA (une couche d'eau par canal, légèrement décalées) ; plusieurs bleus = profondeur.
- Dissolution avec épaisseur de bord (bruit dédié) pour une sortie propre.

## Meshes / textures (nos outils)
- Meshes Python densément subdivisés (vague, colonne, demi-tube), UV dans le sens du flux.
- Textures de bruit/écume Python ou Flux.

## Réglages Niagara
- Mesh renderer pour les corps ; ribbon pour les jets canalisés (même matériau, tiling/vitesse différents).
- Éclaboussures : vitesse initiale en cône + gravité ; alignées sur le **point d'impact**.

## Pièges
- Éclaboussures décalées de l'impact (WaterWave v2). Effet trop lent.
- Fondu de sortie brutal : prévoir l'érosion de fin.

## Nos acquis
- Water_Flux 4,0 ; Water_Splash_Flux 4,0 ; surface WPO validée (WaterWave). Couronne abandonnée.

## Sources
- The Rookies — *Stylized VFX in Unity: a RiME-inspired Waterfall* (Math Roodhuizen : 2 panners, cutout dur, UV déformées, vertex colors, WPO) : https://www.therookies.co/blog/education/stylized-vfx-in-unity-a-rime-inspired-waterfall
- 80.lv — *Making Layered Water VFX Inspired by Avatar* (Daniele Ellimah, Unreal : couches RGBA, écume, dissolution à bord, ribbon, WPO) : https://80.lv/articles/making-layered-water-vfx-inspired-by-avatar-the-last-airbender
- Simon Trümpler — *Stylized VFX in RiME* (cascades et ondulations ; géométrie + normales) : https://www.unrealengine.com/events/unreal-fest-europe-2018/stylized-vfx-in-rime
