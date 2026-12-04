# 15 — Poison / acide

## Composition typique
| Couche | Rôle |
|---|---|
| Flaque / sol toxique (mesh plat ou décal, depth fade) | zone |
| Brume basse (2 textures défilantes) | ambiance, volume |
| Bulles qui gonflent et éclatent (flipbook cuit) | lecture « liquide toxique » |
| Gouttes / éclaboussures | énergie |
| Fumée colorée (explosion libérant le poison) | événement |
| Crâne / symbole (option) | lecture immédiate |

## Rendu / matériau
- Texture fumée **4 canaux** : R émission, G dissolution, B distorsion UV, A masque.
- Sol et brume : 2 textures défilant à vitesses différentes, multipliées, lerp de couleurs.
- **Depth fade** contre la coupure dure avec le sol.
- Couleurs : vert-jaune acide + violet sombre ; tons jaunâtres = « toxique » ; garder une valeur sombre pour la lecture.
- Textures stylisées : bruit + seuil (Threshold/Bevel) pour un rendu net.

## Meshes / textures (nos outils)
- Bulles : flipbook Python (sphère qui gonfle puis anneau d'éclatement) ; flaque : disque Python bruité.
- Crâne : Flux → sim cuite (méthode validée PoisonSkull, 4/5).

## Réglages Niagara
- Bulles : spawn sur surface de la flaque, vie courte, SubUV via atlas dédié.
- Brume : sprites larges, rotation lente, vitesse quasi nulle.

## Pièges
- Dissipation trop brusque ; reflets sur coutures UV ; coupure dure au sol.

## Nos acquis
- PoisonSkull 4 (crâne Flux → sim cuite).

## Sources
- Real Time VFX — *Theo Droulez: Sketch #25 DOT* (poison : texture 4 canaux, 2 textures défilantes multipliées, depth fade, retours) : https://realtimevfx.com/t/theo-droulez-sketch-25-dot/9841
- 80.lv — *Creating Poison Projectile VFX in Houdini, Unity & Unreal Engine* (Pawel Margacz : textures Substance, Perlin, Warp, Threshold/Bevel pour le stylisé) : https://80.lv/articles/creating-poison-projectile-vfx-in-houdini-unity-unreal-engine
- Limite : pas trouvé de breakdown détaillé de bulles d'acide stylisées ; méthode bulles = déduction (flipbook cuit), à valider par prototype.
