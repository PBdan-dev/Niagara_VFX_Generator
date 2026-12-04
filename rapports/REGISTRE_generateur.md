# Registre du générateur VFX (VFX_Lab)

Inventaire de tous les outils du générateur. **À mettre à jour à chaque ajout** (brique, template, matériau, mesh, texture, script, fiche).
Mise à jour automatique des tables Unreal : `python scripts/registre/dump_registre.py ns`, puis `... mat`, puis `python scripts/registre/generer_registre.py`. Les sections écrites à la main sont dans `rapports/REGISTRE_manuel.md`.

Dernière génération : 04/12/2026 16:23. Notes : barème de PB (sous 3 rejeté, 3–3,9 test, 4+ retenu).

Sommaire : 1 Briques · 2 Templates de base · 3 Complexes · 4 Matériaux maîtres · 5 Meshes 3D · 6 Textures · 7 Scripts · 8 Fiches méthodes

## 1. Briques — `/Game/VFXCreator/Templates/1_Briques/`

| Asset | Fonction | Paramètres User (défaut) | Émetteurs → rendu | Note | Aperçu |
|---|---|---|---|---|---|
| `NS_B_DarkSmoke_Pack` | fumée sombre en boucle (émetteur du pack sA). | `Color` couleur = (1, 1, 1)<br>`Density` float = 1<br>`LifeTime` float = 1<br>`Scale` float = 1 | NE_Smoke_Basic → Sprite | 3,0 | à faire |
| `NS_B_Debris_Mesh_Proc` | cailloux 3D projetés (mesh du pack sA). | `Color` couleur = (1, 1, 1)<br>`Count` entier = 16<br>`Force` float = 450<br>`LifeTime` float = 1.6<br>`Scale` float = 1 | Debris → Mesh | 3,3 | à faire |
| `NS_B_Distortion_Proc` | distorsion (réfraction 2D). | `Intensity` float = 1<br>`LifeTime` float = 1.2<br>`Rate` float = 6<br>`Scale` float = 1<br>`Size` float = 220 | Chaleur → Sprite | 2,0 (quasi invisible, à reprendre) | à faire |
| `NS_B_ElectricArc_Proc` | arc électrique entre deux points (User.StartPos/EndPos). | `Color` couleur = (0.45, 0.75, 1)<br>`EndPos` vecteur = (600, 0, 0)<br>`LifeTime` float = 0.9<br>`Scale` float = 1<br>`StartPos` vecteur = (0, 0, 0) | Arc → Ribbon<br>Arc2 → Ribbon | 3,6 | à faire |
| `NS_B_Flash_Proc` | lueur brève + lumière dynamique. | `Color` couleur = (1, 0.9, 0.7)<br>`LifeTime` float = 0.15<br>`LightIntensity` float = 150<br>`LightRadius` float = 600<br>`Scale` float = 1 | Lueur → Sprite<br>Lumiere → Light | 3,0 | à faire |
| `NS_B_GroundGlow_Flux` | halo couché au sol, pulsation réglable. | `Color` couleur = (0.5, 0.8, 1)<br>`Intensity` float = 2<br>`LifeTime` float = 4<br>`Pulse` float = 0<br>`PulseSpeed` float = 1<br>`Radius` float = 220<br>`Scale` float = 1 | Halo → Sprite | 3,0 | à faire |
| `NS_B_GroundMark_Flux` | brûlure au sol qui s'efface. | `Color` couleur = (0.015, 0.01, 0.008)<br>`Intensity` float = 1<br>`LifeTime` float = 6<br>`Pulse` float = 0<br>`PulseSpeed` float = 1<br>`Radius` float = 160<br>`Scale` float = 1 | Halo → Sprite | 2,8 (sprite couché, pas un vrai décal) | à faire |
| `NS_B_LightColumn_Proc` | colonne de lumière verticale. | `Color` couleur = (1, 0.85, 0.45)<br>`Height` float = 450<br>`LifeTime` float = 1.5<br>`Scale` float = 1<br>`Width` float = 130 | Colonne → Sprite<br>Coeur → Sprite<br>Stries → Sprite | 3,6 | à faire |
| `NS_B_Mist_Dense_NoWarmup_Flux` | brume dense (v1), gardée car utilisée par BP_VFXC_ElectricBlast. | `Color` couleur = (0.85, 0.88, 0.95)<br>`Density` float = 1<br>`Height` float = 40<br>`LifeTime` float = 9<br>`Radius` float = 400<br>`Scale` float = 1<br>`Speed` float = 1 | Brume → Sprite | 2,8 | `previews/final/Mist.gif` |
| `NS_B_Mist_Flux` | nappe de brume basse en anneau. | `Color` couleur = (0.55, 0.6, 0.68)<br>`Density` float = 1<br>`Height` float = 40<br>`LifeTime` float = 9<br>`Radius` float = 400<br>`Scale` float = 1<br>`Speed` float = 1 | Brume → Sprite | 3,6 | `previews/final/Mist.gif` |
| `NS_B_Mist_NoWarmup_Flux` | brume v2 sans préchauffage, pour les composés. | `Color` couleur = (0.55, 0.6, 0.68)<br>`Density` float = 1<br>`Height` float = 40<br>`LifeTime` float = 9<br>`Radius` float = 400<br>`Scale` float = 1<br>`Speed` float = 1 | Brume → Sprite | 3,6 | `previews/final/Mist.gif` |
| `NS_B_RingGrow_Proc` | anneau couché qui s'ouvre + écho. | `Color` couleur = (0.5, 0.8, 1)<br>`LifeTime` float = 0.6<br>`Radius` float = 250<br>`Scale` float = 1 | Anneau → Sprite<br>Echo → Sprite | 3,8 | à faire |
| `NS_B_Rising_Flux` | braises lentes qui montent. | `Color` couleur = (1, 0.8, 0.45)<br>`Density` float = 1<br>`Height` float = 250<br>`LifeTime` float = 2.5<br>`Radius` float = 120<br>`Scale` float = 1 | Montee → Sprite | 3,0 | à faire |
| `NS_B_Trail_Flux` | traînée ruban à attacher à un objet qui bouge. | `Color` couleur = (1, 0.55, 0.2)<br>`LifeTime` float = 0.5<br>`Scale` float = 1<br>`Width` float = 40 | Trainee → Ribbon | 3,4 | à faire |

## 2. Templates de base — `/Game/VFXCreator/Templates/2_Base/`

| Asset | Fonction | Paramètres User (défaut) | Émetteurs → rendu | Note | Aperçu |
|---|---|---|---|---|---|
| `NS_T_Ambient_Flux` | ambiance feuilles + lucioles. | `Color` couleur = (1, 1, 1)<br>`LifeTime` float = 4<br>`Scale` float = 1 | Feuilles → Sprite<br>Lucioles → Sprite | 3,3 | `previews/final/Ambient.png` |
| `NS_T_Aura_Flux` | aura autour d'un personnage. | `Color` couleur = (1, 1, 1)<br>`LifeTime` float = 1<br>`Scale` float = 1 | dust_sq → Sprite<br>ground → Mesh<br>Wisps → Sprite | 4,2 | `previews/final/Aura.png` |
| `NS_T_Beam_Flux` | rayon. | `Color` couleur = (0.35, 0.7, 1)<br>`LifeTime` float = 1<br>`Scale` float = 1 | Faisceau → Ribbon<br>Source → Sprite<br>Impact → Sprite | 3,6 | `previews/final/Beam.png` |
| `NS_T_Dust_Flux` | poussière de pas. | `Color` couleur = (1, 1, 1)<br>`LifeTime` float = 0.8<br>`Scale` float = 1 | Nuages → Sprite | 3,6 | `previews/final/Dust.png` |
| `NS_T_Explosion_Flux` | explosion stylisée. | `Additive` bool = -1<br>`Color` couleur = (1, 1, 1)<br>`Emissiveness Overall` float = 33<br>`LifeTime` float = 1.2<br>`Scale` float = 1 | Shockwave → Mesh<br>Puffs → Sprite<br>Glow → Sprite<br>Flash → Sprite<br>Sparks → Sprite | 4,0 | `previews/final/Explosion.png` |
| `NS_T_Fire_Candle_Baked` | bougie / petite flamme unique (fluide cuit). | `Color` couleur = (1, 1, 1)<br>`LifeTime` float = 1<br>`Scale` float = 1 | NE_Smoke_Basic → Sprite<br>Flamme0 → Sprite<br>Braises → Sprite | 3,5 | `previews/final/bareme/NS_T_Fire_Candle_Baked.gif` |
| `NS_T_Fire_Multi_Baked` | 3 flammes cuites ; gardé car utilisé par BP_VFXC_Campfire et BP_VFXC_FireExplosion. | `Color` couleur = (1, 1, 1)<br>`LifeTime` float = 1<br>`Scale` float = 1 | NE_Smoke_Basic → Sprite<br>Flamme0 → Sprite<br>Flamme1 → Sprite<br>Flamme2 → Sprite<br>Braises → Sprite | — | `previews/final/Fire.png` |
| `NS_T_Fire_Pack` | feu (sort, feu de camp) : flamme du pack, la V1 préférée de PB. | `Color` couleur = (1, 1, 1)<br>`LifeTime` float = 1<br>`Scale` float = 1 | NE_Flame_Basic_001 → Sprite<br>NE_Smoke_Basic → Sprite | 3,5 | `previews/final/bareme/NS_T_Fire_Pack.gif` |
| `NS_T_Heal_Pack` | sort de soin. | `Color` couleur = (1, 1, 1)<br>`Color_Smoke` couleur = (0.55, 2, 0.15)<br>`Color_Sparks1` couleur = (3.3, 30, 0)<br>`Color_Sparks2` couleur = (4.4, 20, 0)<br>`Color_Spiral1` couleur = (1.1, 5, 0)<br>`LifeTime` float = 1.5<br>`Scale` float = 1<br>`Scale_All` float = 1<br>`Scale_Smoke` float = 1<br>`Scale_Sparks1` float = 1<br>`Scale_Sparks2` float = 1<br>`Scale_Spiral1` float = 1<br>`Shape_Smoke` float = 1<br>`Shape_Sparks1` float = 1<br>`Shape_Sparks2` float = 1<br>`Velocity_Smoke` float = 1<br>`Velocity_Sparks1` float = 1<br>`Velocity_Sparks2` float = 1<br>`Velocity_Spiral1` float = 1 | Sparks1 → Sprite<br>Sparks2 → Sprite<br>Smoke → Sprite<br>Spiral1 → Mesh | 3,8 | `previews/final/Heal.png` |
| `NS_T_Impact_Flux` | impact de coup. | `Color` couleur = (1, 1, 1)<br>`LifeTime` float = 0.2<br>`Scale` float = 1 | Impact_Glow → Sprite<br>Impact_Chromatic_Flare → Sprite<br>Impact_Flare_Purple → Sprite<br>Impact_Line → Sprite<br>Impact_Sparks_Stretched_1 → Sprite<br>Impact_Sparks_Stretched_2 → Sprite | 4,3 | `previews/final/Impact.png` |
| `NS_T_LevelUp_Pack` | montée de niveau. | `Color` couleur = (1, 1, 1)<br>`Color_Arrow` couleur = (30, 9.1, 0)<br>`Color_Ray` couleur = (10, 3, 0)<br>`Color_Sparks1` couleur = (1e+02, 30, 0)<br>`Color_Sparks2` couleur = (1e+02, 30, 0)<br>`Color_Wave` couleur = (1e+02, 30, 0)<br>`LifeTime` float = 1.5<br>`Scale` float = 1<br>`Scale_All` float = 1<br>`Scale_Arrow` float = 1<br>`Scale_Ray` float = 1<br>`Scale_Sparks1` float = 1<br>`Scale_Sparks2` float = 1<br>`Scale_Wave` float = 1<br>`Shape_Ray` float = 1<br>`Shape_Sparks1` float = 1<br>`Shape_Sparks2` float = 1<br>`Velocity_Ray` float = 1<br>`Velocity_Sparks1` float = 1<br>`Velocity_Sparks2` float = 1 | Sparks1 → Sprite<br>Sparks2 → Sprite<br>Ray → Sprite<br>Arrow → Sprite<br>Wave → Mesh | 4,1 | `previews/final/LevelUp.png` |
| `NS_T_Lightning_Continuous_Flux` | éclair continu qui boucle (zigzag, stroboscope) ; version corrigée depuis le 03/12 au soir, l'ancienne est dans `A_Supprimer/`. | `Color` couleur = (0.45, 0.7, 1)<br>`LifeTime` float = 0.9<br>`Scale` float = 1 | Arc → Ribbon<br>Arc2 → Ribbon<br>Branches → Sprite<br>FlashHaut → Sprite<br>FlashImpact → Sprite<br>AnneauSol → Sprite<br>Etincelles → Sprite | 3,75 | `previews/final/bareme/NS_T_Lightning_Continuous_Flux.gif` |
| `NS_T_Lightning_Proc` | éclair retenu (départ et impact nets), forme pilotable. | `Color` couleur = (0.45, 0.7, 1)<br>`LifeTime` float = 0.9<br>`Scale` float = 1 | FlashHaut → Sprite<br>FlashImpact → Sprite<br>AnneauSol → Sprite<br>Etincelles → Sprite<br>Tronc → Ribbon<br>Halo → Ribbon<br>Branches4 → Ribbon | 4,25 | `previews/final/bareme/NS_T_Lightning_Proc.gif` |
| `NS_T_Lightning_Strike_Baked` | coup de foudre cuit + impact. | `Color` couleur = (0.45, 0.7, 1)<br>`LifeTime` float = 0.9<br>`Scale` float = 1 | FlashHaut → Sprite<br>FlashImpact → Sprite<br>AnneauSol → Sprite<br>Etincelles → Sprite<br>Flipbook → Sprite | 4,5 | `previews/final/bareme/NS_T_Lightning_Strike_Baked.gif` |
| `NS_T_MagicCircle_Flux` | cercle magique au sol. | `Color` couleur = (1, 1, 1)<br>`LifeTime` float = 2<br>`Scale` float = 1 | Cercle → Sprite<br>Particules → Sprite | — | `previews/composes/MagicCircle.png` |
| `NS_T_Pickup_Flux` | objet à ramasser. | `Color` couleur = (1, 1, 1)<br>`LifeTime` float = 1<br>`Scale` float = 1 | Etoile → Sprite<br>Lueur → Sprite<br>Etincelles → Sprite | 3,7 | `previews/final/Pickup.png` |
| `NS_T_Portal_Flux` | portail. | `Color` couleur = (1, 1, 1)<br>`LifeTime` float = 1<br>`Scale` float = 1 | Spirale → Sprite<br>Coeur → Sprite<br>Aspiration → Sprite | 3,8 | `previews/final/Portal.png` |
| `NS_T_Projectile_Flux` | projectile avec traînée. | `Color` couleur = (1, 1, 1)<br>`LifeTime` float = 2<br>`Scale` float = 1 | NE_Bolt → Sprite<br>NE_Bolt001 → Sprite | 4,2 | `previews/final/Projectile.png` |
| `NS_T_Shield_Flux` | bouclier. | `Color` couleur = (1, 1, 1)<br>`LifeTime` float = 1<br>`Scale` float = 1 | Bulle → Sprite | 3,6 (sprite face caméra) | `previews/final/Shield.png` |
| `NS_T_Shockwave_Flux` | onde de choc au sol. | `Additive` bool = -1<br>`Color` couleur = (1, 1, 1)<br>`Emissiveness Overall` float = 33<br>`LifeTime` float = 0.8<br>`Scale` float = 1 | Shockwave → Mesh | 4,0 | `previews/final/Shockwave.png` |
| `NS_T_Slash_Flux` | trace de coup d'épée. | `Color` couleur = (1, 1, 1)<br>`LifeTime` float = 0.2<br>`Scale` float = 1 | Slash_Edge → Mesh<br>Sparks → Sprite | 4,3 | `previews/final/Slash.png` |
| `NS_T_Smoke_Flux` | bouffee de fumée. | `Color` couleur = (1, 1, 1)<br>`LifeTime` float = 1.2<br>`Scale` float = 1 | Puffs → Sprite | 4,2 | `previews/final/Smoke.png` |
| `NS_T_Sparks_Flux` | gerbe d'étincelles. | `Color` couleur = (1, 0.45, 0.12)<br>`LifeTime` float = 0.7<br>`Scale` float = 1 | Impact_Sparks_Stretched_1 → Sprite<br>Impact_Sparks_Stretched_2 → Sprite | 4,0 | `previews/final/Sparks.png` |
| `NS_T_Water_Flux` | éclaboussure d'eau (membrane, gouttes, rides). | `Color` couleur = (0.15, 0.48, 1)<br>`LifeTime` float = 1<br>`Scale` float = 1<br>`SplashVr` float = 260<br>`SplashVz` float = 430<br>`TearTime` float = 0.3 | Bruine → Sprite<br>Onde → Sprite<br>Onde2 → Sprite<br>Reflet → Sprite<br>Membrane0 → Ribbon<br>Membrane1 → Ribbon<br>Gouttelettes → Sprite<br>Rides → Sprite<br>Flaque → Sprite | 4,0 | `previews/final/bareme/NS_T_Water_Flux.gif` |
| `NS_T_Water_Splash_Flux` | gros plouf (ex-A2, réglage de NS_T_Water_Flux), utilisé par BP_VFXC_WaterImpact. | `Color` couleur = (0.15, 0.48, 1)<br>`LifeTime` float = 1<br>`Scale` float = 1.5<br>`SplashVr` float = 300<br>`SplashVz` float = 560<br>`TearTime` float = 0.42 | Bruine → Sprite<br>Onde → Sprite<br>Onde2 → Sprite<br>Reflet → Sprite<br>Membrane0 → Ribbon<br>Membrane1 → Ribbon<br>Gouttelettes → Sprite<br>Rides → Sprite<br>Flaque → Sprite | 4,0 | `previews/final/bareme/NS_T_Water_Splash_Flux.gif` |

## 3. Complexes — `/Game/VFXCreator/Templates/3_Complexes/`

| Asset | Fonction | Paramètres User (défaut) | Émetteurs → rendu | Note | Aperçu |
|---|---|---|---|---|---|
| `NS_C_Explosion` | explosion complète en un seul NS, 11 émetteurs (03/12, voir `2026-12-03_complexes_NS.md`). | `Additive` bool = -1<br>`Color` couleur = (1, 0.55, 0.2)<br>`Count` entier = 16<br>`Density` float = 1<br>`Emissiveness Overall` float = 33<br>`Force` float = 450<br>`Intensity` float = 1<br>`LifeTime` float = 1.2<br>`LightIntensity` float = 150<br>`LightRadius` float = 600<br>`Radius` float = 250<br>`Rate` float = 6<br>`Scale` float = 1<br>`Size` float = 220 | Flash → Sprite<br>FlashLight → Light<br>Fireball → Sprite<br>Glow → Sprite<br>Ring → Sprite<br>Distortion → Sprite<br>Shockwave → Mesh<br>SmokeLight → Sprite<br>SmokeDark → Sprite<br>Debris → Mesh<br>Sparks → Sprite | 4,25 | `previews/final/bareme/NS_C_Explosion.gif` |
| `NS_T_MagicCircle_Pack` | référence complexe (cible visuelle du cercle magique). | `Color` couleur = (1, 1, 1)<br>`Color_Circle` couleur = (3.4, 8.7, 10)<br>`Color_Smoke` couleur = (0.52, 0.83, 1)<br>`Color_Sparks1` couleur = (17, 39, 50)<br>`Color_Sparks2` couleur = (4.1, 8.7, 10)<br>`Color_Spiral1` couleur = (4.8, 8.3, 10)<br>`LifeTime` float = 2<br>`Scale` float = 1<br>`Scale_All` float = 1<br>`Scale_Circle` float = 1<br>`Scale_Smoke` float = 1<br>`Scale_Sparks1` float = 1<br>`Scale_Sparks2` float = 1<br>`Scale_Spiral1` float = 1<br>`Shape_Smoke` float = 1<br>`Shape_Sparks1` float = 1<br>`Shape_Sparks2` float = 1<br>`Velocity_Smoke` float = 1<br>`Velocity_Sparks1` float = 1<br>`Velocity_Sparks2` float = 1<br>`Velocity_Spiral1` float = 1 | Sparks1 → Sprite<br>Sparks2 → Sprite<br>Smoke → Sprite<br>Spiral1 → Mesh<br>Circle → Mesh | référence | `previews/composes/MagicCircle.png` |

Effets complexes en cours dans d'autres dossiers (Test/) : voir les rapports du jour ; ils entrent ici quand ils passent dans `3_Complexes/`.

## 4. Matériaux

### 4a. Matériaux maîtres du générateur — `/Game/VFXCreator/Templates/0_Materiaux/`

Voir `rapports/REGISTRE_manuel.md` (rempli au fur et à mesure du chantier B).

### 4b. Matériaux existants — `/Game/VFXCreator/Materials/` (relevé Unreal)

| Matériau | Blend | Usage Niagara | Paramètres exposés |
|---|---|---|---|
| `M_VFXC_BeamCylinder` | Translucent Unlit | mesh | Emissive (Scalar), Bruit (Texture) |
| `M_VFXC_BenchDark` | Opaque Unlit | — | aucun |
| `M_VFXC_BenchDarkLit` | Opaque DefaultLit | — | aucun |
| `M_VFXC_DebrisLit` | Opaque DefaultLit | sprite/mesh | aucun |
| `M_VFXC_Distortion` | Translucent Unlit | sprite/mesh | NoiseSpeed (Scalar), Strength (Scalar), Noise (Texture) |
| `M_VFXC_DustSoft` | Translucent Unlit | sprite | Bruit1 (Texture), Bruit2 (Texture) |
| `M_VFXC_Erosion` | Translucent Unlit | sprite | Hardness (Scalar), Shade_Threshold (Scalar), Shade_Hardness (Scalar), Shade_Dark (Scalar), Texture (Texture) |
| `M_VFXC_FireToonMesh` | Translucent Unlit | mesh | Emissive (Scalar), Bruit (Texture) |
| `M_VFXC_FireToonSprite` | Translucent Unlit | sprite | Emissive (Scalar), Bruit (Texture), Texture (Texture) |
| `M_VFXC_FlashCel` | Translucent Unlit | sprite | Emissive (Scalar) |
| `M_VFXC_FlashCelCold` | Translucent Unlit | sprite | Emissive (Scalar) |
| `M_VFXC_FlashCelIce_v2` | Translucent Unlit | sprite | Emissive (Scalar) |
| `M_VFXC_FlipbookAdditif` | Additive Unlit | sprite/ruban | Texture (Texture) |
| `M_VFXC_FlipbookGradient` | Translucent Unlit | sprite/mesh/ruban | Seuil_Milieu (Scalar), Seuil_Coeur (Scalar), Emissive (Scalar), Couleur_Bord (Vector), Couleur_Milieu (Vector), Couleur_Coeur (Vector), Texture (Texture) |
| `M_VFXC_FlipbookPoison` | Translucent Unlit | sprite | Glow (Scalar), Texture (Texture) |
| `M_VFXC_FlipbookTranslucide` | Translucent Unlit | sprite/ruban | Emissive (Scalar), Texture (Texture) |
| `M_VFXC_FrostGround` | Translucent Unlit | mesh | Emissive (Scalar), Bruit1 (Texture), Bruit2 (Texture) |
| `M_VFXC_FrostGround_v2` | Translucent Unlit | mesh | Emissive (Scalar), Bruit1 (Texture), Bruit2 (Texture) |
| `M_VFXC_IceCrystal` | Opaque Unlit | mesh | Emissive (Scalar) |
| `M_VFXC_IceCrystal_v2` | Opaque Unlit | mesh | Emissive (Scalar), Fissure1 (Texture), Fissure2 (Texture) |
| `M_VFXC_Mist` | Translucent Unlit | sprite/mesh | NoiseSpeed (Scalar), NoiseAmount (Scalar), NoiseTiling (Scalar), CameraFadeNear (Scalar), CameraFadeFar (Scalar), DepthFadeDistance (Scalar), Noise (Texture), Texture (Texture) |
| `M_VFXC_Panner` | Translucent Unlit | sprite/mesh/ruban | PanU (Scalar), PanV (Scalar), Wave (Scalar), WaveFreq (Scalar), FresnelExp (Scalar), FresnelWeight (Scalar), Intensity (Scalar), Texture (Texture) |
| `M_VFXC_SandFunnel` | Translucent Unlit | mesh | Emissive (Scalar), Bruit1 (Texture), Bruit2 (Texture) |
| `M_VFXC_SandFunnel_v2` | Translucent Unlit | mesh | Emissive (Scalar), Tex1 (Texture), Tex2 (Texture), Tex3 (Texture) |
| `M_VFXC_SlashSwoosh` | Translucent Unlit | sprite/mesh | Trainee (Scalar), Emissive (Scalar), Couleur_Bord (Vector), Couleur_Coeur (Vector), Texture (Texture) |
| `M_VFXC_SoftShadow` | Translucent Unlit | sprite/mesh | aucun |
| `M_VFXC_WaveSurface` | Translucent Unlit | mesh | Texture (Texture) |

Instances `MI_*` : dans le même dossier (et `Materials/Nuit`, `Materials/V2`) ; chacune pointe vers un de ces maîtres ou vers un matériau de pack.

## 5. Meshes 3D

- Bibliothèque `/Game/VFXCreator/Templates/0_Meshes3D/<Type>/` (73 meshes `SM_VFX_<Forme>_<Usage>_<Détail>`) : inventaire complet, triangles, taille, pivot et usage dans **`inventaire/meshes3d.md`** ; planche `previews/meshes3d/Planche_Meshes3D.png`.
- Meshes générés en Python (`.obj`) : `meshes/` (SM_BeamCylinder, SM_FrostDisc, SM_IceCrystal_A, SM_IceCrystal_B, SM_IceCrystal_C, SM_IceShard, SM_Rock_A, SM_Rock_B, SM_SlashArch, SM_SlashCrescent, SM_SlashCrescent_Large, SM_SlashCrescent_Wide, SM_TornadoFunnel, SM_VFXM_VATTest_Grid, SM_WaveGrid). Import : `StaticMeshTools.import_file` (attention miroir Y et V inversé).

## 6. Textures

- Dans Unreal : `/Game/VFXCreator/Textures/<Thème>/` (Bibliotheque, Feu, Lot34, Nuit, V2, Poison, Mist…).
- Bibliothèque de flipbooks procéduraux : `textures/bibliotheque/` (0 atlas ; usage et réglages dans `README.md`, notes dans `JUGEMENT.md`, import dans `IMPORT.md`). Générateur : `textures/bibliotheque/scripts/` ou `scripts/generer_lot1.py`.
- Textures Flux et procédurales par thème : `textures/<thème>/` (aura, feu, impact, mist, poison, projectile, sable, shockwave, slash, smoke, sparks, vague, v2, lot34, nuit).

## 7. Scripts

Résumé = première ligne du script. Les scripts `scripts/unreal/` les plus anciens gardent les anciens chemins (traces, à ne pas relancer tels quels).

**Python hors moteur (textures, meshes .obj, planches, GIF)** — `scripts/`

| Script | Rôle |
|---|---|
| `adoucir_masque.py` | Creuse et adoucit le centre d'un masque (la texture du pack a un centre sombre). |
| `apercu_sequence.py` | Apercu rapide d'une sequence de captures : une grille numerotee. |
| `arche_obj.py` | FireSlash v3, charge 2 : croissant VERTICAL en arche (mur de feu dressé), pur Python -> .obj. |
| `atlas_rgba.py` | Convertit un atlas gris (L) en RGBA : RGB = A = masque (le materiau lit le masque dans l'alpha). |
| `bareme_planches.py` | Planches et GIF du barème des effets retenus (2026-12-03), à partir des captures VFX_Lab/Saved/<pfx>_<j>.txt. |
| `briques_sorties.py` | Sorties des briques : GIF par brique, GIF debris 2D/3D cote a cote, planche Briques.png. |
| `cuire_atlas.py` | Cuisson d'un flipbook a partir de captures sur fond sombre (piste B). |
| `cylindre_obj.py` | Exercice 02, Teleport v2 : SM_BeamCylinder, cylindre ouvert (rayon 50, hauteur 100, 48 x 16), normales sortantes lisses, |
| `decoder_captures.py` | Decode les captures base64 (VFX_Lab/Saved/vfx_cap_N.txt) en PNG dans previews/. |
| `deposer_flux_lots34.py` | Depose les 12 demandes Flux des lots 3 et 4 (mode texte, 3 images chacune). |
| `deposer_flux_v2.py` | Depose les demandes Flux des reprises v2 (mode texte). |
| `dragon_flipbook.py` | NS_C_FireSlash, niveau 3 : tête de dragon en feu stylisé, cuite en flipbook 8x8 (cellules 256 px, atlas 2048²). |
| `dragon_toon_texture.py` | FireSlash v2 : tête de dragon en feu cel-shadé (ComfyUI/Flux 20261203-202500-dragon-flame-toon_01 et _04) -> textures pour M_VFXC_FireToonSp |
| `feu_fluide.py` | Feu v4B : simulation de fluide 2D (Stable Fluids : advection semi-lagrangienne, projection de pression, |
| `feu_fluide_v5.py` | Feu v5B : une seule flamme, pointe entiere. Variante de feu_fluide.py (v4B), qui reste intacte. |
| `feu_langues.py` | Feu v4A : texture procedurale de langues de flamme, flipbook boucle 4 x 4 (16 images, cellules 256 px). |
| `fissures_sol.py` | Masque de fissures au sol pour l'exercice 03 (pics de terre). |
| `flipbook_procedural.py` | Fabrique un flipbook (atlas SubUV) a partir d'un seul masque Flux. |
| `foudre_dbm.py` | Foudre v4B : simulation physique de claquage dielectrique (Dielectric Breakdown Model), cuite en flipbook. |
| `fumee_toon_b.py` | FireSlash v3 : variante de la fumée cel (T_SmokeToon_B_4x4) : R = 1 partout dans la silhouette, pour qu'avec une teinte |
| `gif_cote_a_cote.py` | GIF leger : plusieurs sequences de captures cote a cote, recadrees, avec un titre par colonne. |
| `glace_obj.py` | Exercice 02, IceSpell : meshes en pur Python -> .obj (axes Unreal X avant, Y droite, Z haut, cm), facettes à plat. |
| `lire_audit.py` | Met en forme la sortie JSON de audit_briques_0412.py (fichier passe en argument). |
| `maj_chemins_rapports.py` | Met a jour, dans les rapports Markdown, les chemins des NS deplaces dans Pack/ et Flux/. |
| `meshes3d_gen_script.py` | Genere le script Unreal (execute_tool_script) de duplication des meshes de meshes3d_liste.py. |
| `meshes3d_inventaire.py` | Inventaire de /Game/VFXCreator/Templates/0_Meshes3D (04/12). |
| `meshes3d_liste.py` | Selection de la bibliotheque Meshes3D (04/12) : (type, nom_copie, source, usage). |
| `meshes3d_noms.py` | Renommage demande par PB (04/12, 15 h 25) : libelle uniforme SM_VFX_<Forme>_<Usage>_<Detail>, sans suffixe de pack. |
| `nettoyer_flamme.py` | Nettoie le fond d'une image generee et fond le bas de la forme vers le noir. |
| `planche.py` | Planche generique : une ligne par effet, une colonne par instant. |
| `planche_ab.py` | Planche 2x2 A contre B : lignes = exemples, colonnes = pistes ; chaque case = bande de moments (vue de cote) |
| `planche_compare_impact_v2.py` | Planche annotee v2 : une camera par candidat, temps ralenti. |
| `planche_composes.py` | Planche des composes : une ligne par compose, quelques captures successives (Simulate, numeros de capture). |
| `planche_crop.py` | Planche recadree sur l'effet (centre de l'image) : une ligne par prefixe, captures VFX_Lab/Saved/<pfx>_<j>.txt. |
| `planche_meshes3d.py` | Planche des vignettes de meshes (VFX_Lab/Saved/m3d/*.txt, base64 PNG) -> previews/meshes3d/. |
| `planche_original_vs_claude.py` | Planches lisibles "original / version Claude" (base C, NS_Sword_Impact). |
| `planche_seq.py` | Planche de sequences de captures (VFX_Lab/Saved/<pfx>_<j>.txt, base64) : une ligne par prefixe. |
| `planche_verif.py` | Planche des captures de verification apres rangement (VFX_Lab/Saved/verif_<i>.txt, base64) -> previews/final/Verif_rangement_composes.png |
| `planche_versions.py` | Planche de comparaison de versions : une ligne par version, des moments en vue de cote + une vue 3/4. |
| `planche_waterimpact_ab.py` | Planche avant/apres de BP_VFXC_WaterImpact (B2 -> A2) a partir de VFX_Lab/Saved/wi_<av/ap>_<j>_<SIDE/TOP>.txt. |
| `planches_lot34.py` | Planches individuelles des 12 types (lots 3 et 4) et planche recapitulative. |
| `planches_v2.py` | Planches finales des reprises v2 : une par type, trois lignes titrees. |
| `poison_fluide.py` | NS_C_PoisonSkull : simulation 2D Stable Fluids hors ligne (Python), cuite en flipbook 8x8. |
| `preparer_brume.py` | Masque de brume tres doux a partir d'un nuage Flux. |
| `preparer_lot34.py` | Prepare les masques Flux retenus pour les lots 3 et 4. |
| `preparer_masques.py` | Prepare des masques VFX a partir d'images generees (blanc sur noir). |
| `preparer_sprite.py` | Prepare une image generee (blanc sur noir) en masque de sprite. |
| `preparer_trait_slash.py` | Prepare un trait de pinceau (blanc sur noir) en masque de slash. |
| `preparer_v2.py` | Prepare les masques Flux retenus pour les reprises v2 (textures/v2/). |
| `rangement_docs.py` | Apres le rangement du 2026-12-03 : remplace les anciens chemins par les nouveaux dans rapports/versions_retenues.md |
| `rangement_plan.py` | Plan de rangement de /Game/VFXCreator (2026-12-03, demande de PB). |
| `recap_nuit.py` | Recap visuel de la nuit du 2026-12-03 : une vignette par planche, avec titre et verdict. |
| `recap_v2.py` | Planche recapitulative des reprises v2 : une vignette par version, avec la decision. |
| `rendre_raccordable.py` | Rend une bande raccordable horizontalement (fondu) et regle son contraste. |
| `roche_peinte_tile.py` | Roche peinte Flux -> texture de detail raccordable en niveaux de gris + normal map douce (exercice 03). |
| `sable_grain_texture.py` | Exercice 02, SandTornado v2 : texture de sable procédurale, raccordable dans les deux sens (512 x 512). |
| `sequence_video.py` | Planche titree, GIF et MP4 a partir d'une sequence de captures. |
| `swoosh_obj.py` | NS_C_FireSlash : lame du slash, croissant en bande (pur Python -> .obj), même courbe que les flammes. |
| `sync_glace_v1.py` | Reporte dans glace_build.py / glace_assets.py les réglages finaux de NS_C_IceSpell (03/12). |
| `sync_teleport_v1.py` | Reporte dans teleport_build.py les réglages finaux de NS_C_Teleport (03/12) : tout en M_VFXC_FlashCelCold (lisible sur fond clair), |
| `sync_tornade_v1.py` | Reporte dans tornade_build.py / tornade_assets.py les réglages finaux de NS_C_SandTornado (03/12, 22:55). |
| `textures_briques_nuit.py` | Textures des briques de la nuit du 2026-12-03 (gris, RGB = A = masque, 512 px). |
| `toon_formes_textures.py` | FireSlash v3 : formes cel-shadées pour M_VFXC_FireToonSprite (convention : R = niveau, A = silhouette). |
| `tornade_obj.py` | Exercice 02, SandTornado : meshes en pur Python -> .obj (axes Unreal X avant, Y droite, Z haut, cm). |
| `vague_grille_obj.py` | Vague v2 (variante 2, surface continue) : plan quadrillé 64 x 32 en pur Python -> meshes/SM_WaveGrid.obj. |
| `vague_texture.py` | NS_C_WaterWave : texture d'eau stylisee tuilable (512 x 512), lue par M_VFXC_Panner (opacite = R, couleur = RGB x couleur de particule). |
| `volume_masque.py` | Donne du volume a un masque plat : coeur lumineux, bords plus sombres. |
| `zoom_cercle.py` | Planche zoomee du cercle magique : meme instant, trois cameras. |

**Construction dans Unreal (collés dans execute_tool_script)** — `scripts/unreal/`

| Script | Rôle |
|---|---|
| `audit_briques_0412.py` | Audit 04/12 (LECTURE SEULE) : pour chaque brique/template, variables User, emetteurs, modules actifs, renderers (materiau, mesh). |
| `bake_eau_build.py` | Script pour execute_tool_script : simulation dense d'eclaboussure a cuire (piste B, nuit 2026-12-03). |
| `briques_lib.py` | Bibliotheque collee en tete des scripts execute_tool_script pour les briques NS_B_*. |
| `briques_nuit_build.py` | Script execute_tool_script : briques manquantes (nuit du 2026-12-03), d'apres le bilan des cas complexes. |
| `cage_etape1.py` | Script execute_tool_script (2026-12-03, exercice 01) : NS_C_LightningCage, etape 1. |
| `capture_banc.py` | NOTE 03/12 : apres usage, remettre maxUndilatedFrameTime a 0.4 (valeur par defaut) sur le niveau temporaire, |
| `capture_compose.py` | NOTE 03/12 : apres usage, remettre maxUndilatedFrameTime a 0.4 (valeur par defaut) sur le niveau temporaire, |
| `capture_eau_ab.py` | NOTE 03/12 : apres usage, remettre maxUndilatedFrameTime a 0.4 (valeur par defaut) sur le niveau temporaire, |
| `capture_explosion_ns_c.py` | Script execute_tool_script (2026-12-03) : captures en Simulate d'une liste d'effets d'explosion, un par un, sur le banc |
| `capture_feu_v5.py` | Script execute_tool_script : captures des 5 feux (v1 Pack, v1 Flux, Pack v2, v4B, v5B) en Simulate, sur le |
| `capture_inspection_packs.py` | Inspection des slashs de packs (04/12), LECTURE SEULE sur les packs : chaque mesh de slash posé seul dans le niveau temporaire |
| `capture_slash_brief2.py` | Captures du brief 2 (slash unique, 3 murs). Script inline pour execute_tool_script. |
| `capture_slash_brief4.py` | Captures du brief 4 (slash unique). Script inline pour execute_tool_script. |
| `capture_slash_ribbon.py` | Captures du test « ruban continu » (04/12). Dérivé de capture_slash_brief4.py. |
| `capture_waterimpact_ab.py` | Script execute_tool_script : avant/apres de BP_VFXC_WaterImpact (B2 -> A2), 2026-12-03. |
| `cas_complexes.py` | Script pour ProgrammaticToolset.execute_tool_script : 4 cas complexes dans /Game/VFXCreator/Composed/. |
| `chemins.py` | Chemins standard de /Game/VFXCreator apres le rangement du 2026-12-03 (a copier en tete des scripts Unreal). |
| `composes_nuit.py` | Script execute_tool_script : 5 composes de la nuit du 2026-12-03 dans /Game/VFXCreator/Composed/. |
| `constructeur_flux_lot34.py` | Script pour ProgrammaticToolset.execute_tool_script (copie dans l'argument "script"). |
| `constructeur_v2.py` | Script pour ProgrammaticToolset.execute_tool_script : constructeur des reprises v2. |
| `eau_b_build.py` | Script pour execute_tool_script : NS legers de la piste B (eau). Copie de NS_Water_A1/A2, sans la membrane, |
| `eau_membrane.py` | Genere le script execute_tool_script de l'eau procedurale (piste A) : python eau_membrane.py > sortie |
| `eau_v4_build.py` | Script pour execute_tool_script : eau procedurale v4 (piste A). Copie de NS_T_Water_v3 sans couronne, |
| `electricblast_graphe.py` | Script pour ProgrammaticToolset.execute_tool_script : graphe de /Game/VFXCreator/Composed/BP_VFXC_ElectricBlast. |
| `exo03_import_assets.py` | Exercice 03 : import des assets (rejouable : ne reimporte pas ce qui existe). |
| `exo03_materiaux.py` | Exercice 03 : texture de fissures "cel" + instances des maitres (ne modifie pas les maitres). |
| `exo03_planche_assets.py` | Exercice 03 : instance de roche du maitre M_VFXM_SolidCel + captures des pics poses dans le niveau ouvert (acteurs temporaires retires a la  |
| `feu_toon_materiaux.py` | Script execute_tool_script (2026-12-03, exercice 02, FireSlash v2) : matériaux de feu « toon » (cel-shading), d'après references/slash_feu_r |
| `feu_v4a_build.py` | Script execute_tool_script : feu v4A procedural (temps reel leger). |
| `feu_v4b_build.py` | Script execute_tool_script : feu v4B (simulation de fluide 2D cuite en flipbook boucle 8 x 8, scripts/feu_fluide.py). |
| `feu_v5b_build.py` | Script execute_tool_script : feu v5B = une seule flamme, pointe entiere (scripts/feu_fluide_v5.py, essai 7). |
| `fireball_graphe_v2.py` | Script pour ProgrammaticToolset.execute_tool_script (a coller dans l'argument "script"). |
| `fireball_graphe_v4.py` | Script pour ProgrammaticToolset.execute_tool_script (a coller dans l'argument "script"). |
| `fireslash_build.py` | Script execute_tool_script (2026-12-03, exercice 02) : NS_C_FireSlash, slash de feu à 3 niveaux (User.Charge 1/2/3). |
| `fireslash_swoosh.py` | Script execute_tool_script (2026-12-03, exercice 02) : NS_C_FireSlash, ETAPE 3 : lame du slash. |
| `fireslash_v2_build.py` | Script execute_tool_script (2026-12-03, exercice 02) : NS_C_FireSlash_v2, slash de feu cel-shadé d'après references/slash_feu_reference.md. |
| `fireslash_v3_assets.py` | Script execute_tool_script (2026-12-03, exercice 02, FireSlash v3) : assets nouveaux de la v3. |
| `fireslash_v3_build.py` | Script execute_tool_script (2026-12-03, exercice 02) : NS_C_FireSlash_v3, slash de feu cel-shadé d'après references/slash_feu_reference.md. |
| `foudre_v4a_build.py` | Script execute_tool_script : foudre v4A procedurale (nuit 2026-12-03). |
| `foudre_v4b_build.py` | Script execute_tool_script : foudre v4B (simulation de claquage dielectrique cuite, scripts/foudre_dbm.py). |
| `glace_assets.py` | Script execute_tool_script (2026-12-03, exercice 02, IceSpell) : assets du sort de glace. |
| `glace_build.py` | Script execute_tool_script (2026-12-03, exercice 02) : NS_C_IceSpell, sort de glace (une fois, ~2,8 s). |
| `lancer_ue.py` | Lance un script execute_tool_script depuis un fichier, avec des remplacements optionnels. |
| `meshes3d_capture_scene.py` | Bibliotheque Meshes3D (04/12), LECTURE SEULE sur les packs : chaque mesh pose seul dans le niveau temporaire (/Temp/Untitled_1), |
| `meshes3d_stats.py` | Bibliotheque Meshes3D (04/12), LECTURE SEULE : triangles, bornes et slots des static meshes des packs (hors decors de demo). |
| `meshes3d_vignettes.py` | Bibliotheque Meshes3D (04/12), LECTURE SEULE : vignette (thumbnail) de chaque static mesh de pack -> VFX_Lab/Saved/m3d/<chemin>.txt |
| `ns_c_ajout_emetteur.py` | Script execute_tool_script (2026-12-03) : ajoute UN emetteur copie d'un NS source dans Templates/3_Complexes/NS_C_Explosion, |
| `ns_c_timing.py` | Script execute_tool_script (2026-12-03) : timing de NS_C_Explosion. |
| `poison_build.py` | Script execute_tool_script (2026-12-03, exercice 01) : NS_C_PoisonSkull. |
| `slash_arcfrac_mat.py` | Brief 4, étape 3 : entrée ArcFrac dans les nœuds A (M_VFXC_SlashArc) et B (M_VFXC_SlashFlame). |
| `slash_finition.py` | Script execute_tool_script (2026-12-04, brief 4 « finition » du slash unique) : réécrit les expressions des modules |
| `slash_light_k.py` | Brief 3, étape 4 : règle l'échelle de la lumière de Haze (K), refresh, compile, capture TQ aux images JS, enregistre. |
| `slash_ribbon_edgefade.py` | Script execute_tool_script (04/12, test ruban, piste A) : EdgeFade tramé dans M_VFXC_SlashRibbon. |
| `slash_ribbon_glow_emitter.py` | Script execute_tool_script (04/12, test ruban, piste B) : émetteur RibbonGlow dans NS_C_FireSlash_Ribbon. |
| `slash_ribbon_glow_mat.py` | Script execute_tool_script (04/12, test ruban, piste B) : M_VFXC_SlashRibbonGlow = copie de M_VFXC_SlashRibbon (avec EdgeFade) |
| `slash_ribbon_mat.py` | Script execute_tool_script (04/12, test « ruban continu ») : M_VFXC_SlashRibbon = copie de M_VFXC_SlashFlame |
| `slash_ribbon_mi.py` | Script execute_tool_script (04/12, test « ruban continu ») : instances MI_SlashRibbon_Main / _Back de M_VFXC_SlashRibbon. |
| `slash_ribbon_ns.py` | Script execute_tool_script (04/12, test « ruban continu ») : NS_C_FireSlash_Ribbon (copie de NS_C_FireSlash_Single, original non touché). |
| `slash_ribbon_v2.py` | Script execute_tool_script (04/12, ruban v2) : |
| `slash_unique_build.py` | Script execute_tool_script (2026-12-04, slash de feu unique, brief 1/3) : NS_C_FireSlash_Single, émetteur ArcBody seul. |
| `slash_unique_fx.py` | Script execute_tool_script (2026-12-04, brief 3/3 du slash unique) : particules, brume, lumière dans NS_C_FireSlash_Single. |
| `teleport_build.py` | Script execute_tool_script (2026-12-03, exercice 02) : NS_C_Teleport (une fois, ~2,4 s). |
| `tornade_assets.py` | Script execute_tool_script (2026-12-03, exercice 02, SandTornado) : assets de la tornade de sable. |
| `tornade_build.py` | Script execute_tool_script (2026-12-03, exercice 02) : NS_C_SandTornado, tornade de sable en boucle infinie. |
| `vague_build.py` | Script execute_tool_script (2026-12-03, exercice 01) : NS_C_WaterWave, profil analytique procedural (sans Blender). |
| `vague_couches.py` | Script execute_tool_script (2026-12-03, exercice 01) : couches d'appoint de NS_C_WaterWave, textures de la bibliotheque. |
| `vague_v2_couches.py` | Script execute_tool_script (2026-12-03, exercice 02) : NS_C_WaterWave_v2, couches d'impact en plus : OndeSol (écume plate qui s'étale), Gout |
| `vague_v2_materiau.py` | Script execute_tool_script (2026-12-03, exercice 02, vague v2 variante 2) : M_VFXC_WaveSurface. |
| `verif_composes_simulate.py` | Script execute_tool_script : verification apres rangement (2026-12-03). Place les 13 BP retenus |
| `waterimpact_a2.py` | Script execute_tool_script (2026-12-03, demande de PB via le coordinateur) : BP_VFXC_WaterImpact passe du plouf |

**Contrôle et client MCP** — `scripts/controle/`

| Script | Rôle |
|---|---|
| `banc_ue.py` | Script execute DANS Unreal (execute_tool_script). Ne pas lancer avec python. |
| `controle.py` | Passe de controle qualite d'un effet Niagara (banc reproductible). |
| `creer_fond.py` | Cree une seule fois le materiau de fond du banc et ses instances sombre / claire. |
| `essai_cadre.py` | Essai : prise large de face a t=1.4, boite detectee (mise au point du cadrage). |
| `essai_frames.py` | Essai : mode frames (chrono, determinisme, amorce). |
| `essai_prep.py` | Essai : mode prep de banc_ue.py sur un NS (mise au point du banc). |
| `essai_reset.py` | Essai : un seul acteur ; changer warmupTime de l'asset relance-t-il l'instance ? |
| `mcp_ue.py` | Petit client du serveur MCP d'Unreal (VFX_Lab, port 8001), sans dependance. |
| `sonde.py` | Sonde : liste les acteurs du niveau courant et chronometre une capture. |

**Registre** — `scripts/registre/`

| Script | Rôle |
|---|---|
| `dump_registre.py` | Relevé (LECTURE SEULE) pour le registre du générateur : NS de Templates (User params, émetteurs, renderers) |
| `generer_registre.py` | Génère rapports/REGISTRE_generateur.md à partir des relevés Unreal (out/dump_ns.json, out/dump_mat.json) |

**Slash de feu (fil slash)** — `scripts/slash_feu_unique/`

| Script | Rôle |
|---|---|
| `controle_b2b.py` | Planche de contrôle du brief 2b : python controle_b2b.py <prefixe> <sortie.png> [j1 j2 ...] |
| `mesure_hauteur.py` | Mesure approximative de la hauteur des flammes sur une capture de profil (vue PRO). |
| `mesure_hauteur_ribbon.py` | (Copie pour le test ruban, 04/12 : sans masque de boîte filaire, les captures sont faites avec ShowFlag.Volumes 0.) |
| `mesure_profil_loin.py` | Hauteur de profil (04/12, ruban v2) sur capture quasi orthographique : caméra à 3000 cm, z = 75, tangage 0, FOV horizontal 90°. |
| `mesure_ribbon_v2.py` | Mesures ruban v2 (04/12) : python mesure_ribbon_v2.py <pfx> [j ...] |
| `planche_brief1.py` | Brief 1 du slash unique : décode les captures VFX_Lab/Saved/slu_<vue>_<j>.txt (j = image à 30 i/s, t = j/30), |
| `planche_brief2.py` | Brief 2 du slash unique (3 murs) : décode les captures VFX_Lab/Saved/slu_<vue>_<j>.txt (j = image à 30 i/s, t = j/30), |
| `planche_brief2b.py` | Brief 2b du slash unique (murs plus présents) : décode les captures VFX_Lab/Saved/slu_<vue>_<j>.txt (j = image à 30 i/s, t = j/30), |
| `planche_brief2c.py` | Brief 2c du slash unique (langues pointues) : décode les captures VFX_Lab/Saved/slu_<vue>_<j>.txt (j = image à 30 i/s, t = j/30), |
| `planche_brief2d.py` | Brief 2d du slash unique (atlas de langues cel) : décode les captures VFX_Lab/Saved/slu_<vue>_<j>.txt (j = image à 30 i/s, t = j/30), |
| `planche_brief3.py` | Brief 3/3 du slash unique (murs + pétales, braises, fumée, brume et lumière) : décode les captures VFX_Lab/Saved/<PFX>_<vue>_<j>.txt (t = j/ |
| `planche_final.py` | Brief 4 (finition) du slash unique : jeu final dans Test/Slash_Unique/captures_final/ (planche 8 instants, GIF 3 vues, GIF seed 7, |
| `planche_ribbon.py` | Test « ruban continu » (04/12) : planches et GIF dans Test/Slash_Unique/captures_ribbon/. |
| `planche_ribbon_v2.py` | Ruban v2 (04/12) : planches et GIF dans Test/Slash_Unique/captures_ribbon_v2/. |
| `slash_ribbon_glow.hlsl` | — |
| `slash_ribbon_mesh.py` | — |
| `slash_ribbon_nodeC.hlsl` | — |
| `slash_toon_flames.py` | Flammes cel en langues pointues (bruit étiré, montant, recourbé vers l'arrière), cuites en atlas. |
| `slash_unique_assets.py` | Slash de feu unique : génère les textures et meshes pour Unreal (numpy + Pillow). |
| `slash_unique_materials.hlsl` | — |
| `vue_controle.py` | Assemble des captures (vue, image) en une ligne : python vue_controle.py <prefixe> <sortie relative à Test/Slash_Unique> VUE:j [VUE:j ...] |

**Bibliothèque de textures** — `textures/bibliotheque/scripts/`

| Script | Rôle |
|---|---|
| `bande.py` | Bande de controle : 8 images reparties de chaque atlas, une ligne par atlas, couleurs d'apercu. |
| `controle.py` | Compose un ou plusieurs atlas sur fond sombre pour les regarder (ecrit dans _controle/). |
| `doc.py` | Ecrit README.md (usage et reglages de chaque texture) et import_lot1.csv (parametres d'import Unreal). |
| `generer_lot1.py` | Bibliotheque VFX, lot 1 : fumees, feu, explosion, eau, etincelles, poussiere. |
| `notes.py` | Notes du lot 1 selon le bareme de PB, adapte a une texture seule (pas encore vue dans Unreal). |
| `outils.py` | Outils communs de la bibliotheque de textures VFX (lot 1). |
| `planche.py` | Planche recapitulative du lot 1 : GIF anime de tous les flipbooks + PNG fixe + page HTML. |

Hors Python : Blender non utilisé (règle de PB) ; ComfyUI/Flux via le skill `local-pc-spc-comfyui-images` (dépôts : `scripts/deposer_flux_*.py`) ; lanceurs `scripts/lanceurs/*.bat`.

## 8. Fiches méthodes

`methodes_vfx/INDEX.md` : 18 fiches par type (feu cel, slash, explosion, fumée, eau, foudre, glace, roche, vent, magie/bouclier, projectile, impact, portail, soin, poison, décals, distorsion, dissolution) + principes communs. À lire à l'étape 2 du process.

---

# Registre — sections tenues à la main

## Matériaux maîtres du générateur (chantier B, `/Game/VFXCreator/Templates/0_Materiaux/`)

Règles : ne jamais modifier un maître pour un effet ; créer une instance `MI_...` et régler ses paramètres. Tous sont **unlit** (stylisé, lisible sur le banc) et suivent la même convention Niagara : **Particle Color RGB = teinte** (au-dessus de 1 = plus lumineux / flash), **Particle Color A = vie** (1 = plein, 0 = disparu, par érosion ou effritement). Aucun ne lit de DynParam (ses défauts valent 1 hors Niagara, piège rencontré le 04/12). Scripts de construction : `scripts/materiaux/mXX_*.py`, lancés par `python scripts/materiaux/lancer.py <script>` ; captures par `scripts/materiaux/capture_materiaux.py` dans `previews/materiaux/`.

| # | Maître | Rôle | Paramètres exposés (défaut) | Instances | Capture | État |
|---|---|---|---|---|---|---|
| 5 | `M_VFXM_SolidCel` | Mesh solide cel : roche, glace, cristal. Opaque masqué, meshes Niagara. Éclairage simulé en 3 paliers, arêtes claires (contour en palier), dessus clair, détail de bruit qui casse les paliers, couleur de sommets optionnelle, effritement par Particle Color A. | `Lumiere_Direction` (-0,25 ; -0,8 ; 0,55) ; `Couleur_Ombre/Milieu/Lumiere/Arete` (brun roche) ; `Seuil_Ombre` 0,42 (0,2–0,6) ; `Seuil_Lumiere` 0,68 (0,5–0,85) ; `Douceur_Paliers` 0,03 (0,005–0,2) ; `Detail` (T_VFX_Noise_1), `Detail_Force` 0,22 (0–0,5), `Detail_Tuilage` 2 ; `Arete_Largeur` 3 (1,5–6) ; `Arete_Force` 0,8 (0–1) ; `Dessus_Clair` 0,15 (0–0,6) ; `Utiliser_CouleurSommets` 0 (0/1) ; `Emissive` 1 | `MI_VFXM_SolidCel_Roche_Test`, `_Glace`, `_Cristal` | `previews/materiaux/M05_SolidCel_05.png` | fait 04/12 |
| 2 | `M_VFXM_SpriteCel` | Sprite, plan ou décal en paliers cel (fissures, lueurs, marques). Translucide, sprites + meshes + rubans. Champ = Texture.R × Texture.A ; 3 paliers bord/milieu/cœur, contour coloré, tramage écran optionnel, bord net ou doux. | `Texture` (T_Ring_Soft) ; `Couleur_Bord/Milieu/Coeur/Contour` (feu) ; `Seuil_Contour` 0,08 ; `Seuil_Milieu` 0,35 ; `Seuil_Coeur` 0,7 ; `Contour_Largeur` 0,05 (0–0,2) ; `Contour_Force` 0 (0/1) ; `Douceur_Bord` 0,01 (0,005 = cel ; 0,3–0,6 = lueur) ; `Opacite` 1 ; `Trame_Active` 0 (0/1), `Trame_Echelle` 90, `Trame_Largeur` 0,25 ; `Emissive` 1 | `MI_VFXM_SpriteCel_Lueur_Test` (T_VFX_Glow_1), `_Fissure` (T_VFX_GroundCrack_Radial), `_Trame` | `previews/materiaux/M02_SpriteCel_02.png` | fait 04/12 |
| 13 | `M_VFXM_VAT` | Lecture de VAT de position en World Position Offset (meshes Niagara ou statiques). Convention : index du sommet en UV1.x (ou UV0.x si `Index_UV1` = faux), (i+0,5)/N ; texture 1 colonne par sommet × 1 ligne par image, RGB = décalage remappé par les bornes ; linéaire, Nearest, sans mips. Ombrage cel calculé sur la forme déformée. | `VAT_Position` (texture) ; `Index_UV1` (switch, vrai) ; `Nombre_Images` 32 ; `Images_Par_Seconde` 24 ; `Mode_Temps` 0 (0 = temps du monde, 1 = âge de la particule) ; `Image_Debut` 0 ; `Boucle` 1 ; `Interpoler` 1 ; `Bornes_Min` -40 / `Bornes_Max` 40 (cm) ; `Echelle_Offset` 1 (100 si données en mètres) ; `Inverser_YZ` 0 (1 pour Houdini/Blender Y-up) ; `Couleur`, `Couleur_Ombre`, `Lumiere_Direction`, `Seuil_Ombre` 0,45, `Ombrage` 1, `Opacite` 1, `Emissive` 1 | `MI_VFXM_VAT_Test` (UV0) ; données de test `/Game/VFXCreator/Test/Materiaux/SM_VFXM_VATTest_Grid` + `T_VFXM_VATTest_Pos` (générées par `scripts/materiaux/vat_test_gen.py`) | `previews/materiaux/M13_VAT.png`, `M13_VAT_02.png` (2 instants) | fait 04/12 ; normales VAT non lues (v1) |
| 4 | `M_VFXM_MeshErosion` | Mesh translucide à érosion (slash, tornade, onde, dôme). Motif qui défile + bruit d'érosion qui défile autrement + masque fixe UV0 ; érosion = `Erosion` + (1 − Particle Color A) ; fondu selon l'angle de vue, fondu des bords U et V ; 2 tons. Repris de M_VFXC_Panner + M_VFXC_Erosion (non modifiés). | `Texture_Motif`, `Texture_Bruit` (T_VFX_Noise_1), `Texture_Masque` (blanc) ; `Tuilage_U/V` 1 ; `Vitesse_U` -0,6, `Vitesse_V` 0 ; `Motif_Force` 0,6 ; `Bruit_Tuilage` 1,7, `Bruit_Vitesse_U/V` -0,25 / 0,12, `Bruit_Force` 0,5 ; `Erosion` 0 (0–1) ; `Douceur` 0,08 (0,01 = cel) ; `Angle_Seuil` 0,1, `Angle_Douceur` 0,35, `Angle_Force` 1 ; `Bord_V` 0,15, `Bord_U` 0,05 ; `Seuil_Coeur` 0,2 ; `Couleur_Bord/Coeur` (feu) ; `Opacite` 1 ; `Emissive` 2 | `MI_VFXM_MeshErosion_Test` (Erosion 0,35), `_Vent` | `previews/materiaux/M04_MeshErosion_02.png` | fait 04/12 |
| 1, 3, 6–12 | — | sprite doux, flipbook, ruban, rayon, bouclier, distorsion, décal, dissolution, eau | | | | prévus |

