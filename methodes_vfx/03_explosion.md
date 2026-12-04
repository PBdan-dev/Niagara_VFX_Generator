# 03 — Explosion

## Composition typique (ordre d'apparition)
| # | Couche | Timing |
|---|---|---|
| 1 | (option) charge / anticipation : rétraction, lueur | 0,1–0,3 s avant |
| 2 | Flash (1 particule, très brève) + lumière | 1–3 frames |
| 3 | Boule de feu / formes principales (sphères, étoiles, mesh) | pic 0,1–0,3 s |
| 4 | Onde de choc (anneau mesh au sol ou sphère) | expansion rapide, fondu |
| 5 | Étincelles / débris (durées de vie **variées**) | 0,3–1 s |
| 6 | Fumée (persiste plus longtemps que tout le reste) | 1–3 s, ralentit |
| 7 | Décal sol brûlé | persiste |

## Rendu / matériau
- Uber-matériau unique : tiling/offset, masque, distorsion, dissolve, piloté par Dynamic Parameter.
- Anneau d'onde : masque qui s'érode quand l'alpha baisse en gardant des bords doux.
- Contraste de mouvement : un élément rétrécit pendant que les autres grossissent.
- Sphères de lumière : Fresnel simple. Fumée éclairée de l'intérieur : TwoSidedSign / rampe pilotée par la vie.
- Particules **sombres** dans le nuage pour le contraste (et la lecture sur fond clair).

## Meshes / textures
- Sphère/demi-sphère Python à UV polaires pour la boule ; anneau plat pour l'onde ; débris = Debris_Mesh_Proc.
- Fumée : flipbook cuit (Smoke_Flux) ou sphères masquées par bruit.

## Réglages Niagara
- La plupart des couches sont très courtes : **le timing de chaque composant est critique**.
- Courbes de taille (ease-out) ; Drag fort sur fumée et étincelles.
- Bounds fixes ; Effect Type adapté (les packs coupent hors champ).

## Pièges
- Durées de vie uniformes = mécanique. Fumée qui disparaît avec le flash = explosion « creuse ».
- Bords durs à l'érosion de l'anneau (erreur fréquente au premier essai).
- 18 composants ne sont pas un objectif : chacun doit servir le rythme.

## Nos acquis
- NS_C_Explosion 4,25 (retenu). Brique Flash_Proc, Debris_Mesh_Proc, Smoke_Flux.

## Sources
- Real Time VFX — *Stylized Frag Launcher Explosion (Overwatch inspiration), breakdown* (18 composants, timing critique, anneau à érosion douce, fumée persistante) : https://realtimevfx.com/t/stylized-frag-launcher-explosion-overwatch-inspiration/1894
- 80.lv — *Creating League of Legends-Inspired Explosion VFX with UE5* (Laura Legras : 4 phases, uber-shader, Fresnel, contraste d'échelle, Niagara) : https://80.lv/articles/creating-league-of-legends-inspired-explosion-vfx-with-ue5
- 80.lv — *CrocoWarrior VFX Breakdown* (flash 1 particule, onde cylindre dentelé, cailloux avec gravité) : https://80.lv/articles/004adk-crocowarrior-vfx-breakdown
