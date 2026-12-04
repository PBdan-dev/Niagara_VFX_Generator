# Arborescence de /Game/VFXCreator (VFX_Lab), rangement du 2026-12-03

## Règle permanente (PB, 03/12)

**Toute nouvelle brique, template ou effet composé se crée directement dans `Templates/`, dans le bon sous-dossier (`1_Briques`, `2_Base`, `3_Complexes`). Tout test qui produit un résultat à partir des templates va dans `Test/`.**

Les scripts suivent cette règle : les chemins standard sont dans `scripts/unreal/chemins.py`. Les scripts plus anciens de `scripts/unreal/` gardent les anciens chemins (`Bricks/`, `Templates/Flux/`, `Composed/`…) : ce sont des traces historiques, à ne pas relancer tels quels.

## Convention de nom

`NS_<B|T>_<Type>[_<Variante>]_<Méthode>`
- `B` = brique, `T` = template.
- Méthode :
  - `_Pack` : adapté d'un pack ;
  - `_Flux` : textures Flux + structure Niagara ;
  - `_Baked` : simulation calculée hors moteur, cuite en flipbook ;
  - `_Proc` : Niagara procédural pur, sans texture générée.
- Méthodes combinées : on garde la dominante (cas notés dans `rapports/versions_retenues.md`).
- Pas de numéro de version dans `Templates/`.
- Blueprints composés : `BP_VFXC_<Nom>`, sans suffixe.
- Les variantes et réglages de `Test/` gardent leur nom d'origine (`NS_<Type>_<Méthode>_Ice_01`, `NS_Water_A1_Petite`…).

## Arborescence finale

```
/Game/VFXCreator/
├── Templates/
│   ├── 1_Briques/      14  briques Niagara à une fonction
│   ├── 2_Base/         25  templates de base (un effet complet simple)
│   └── 3_Complexes/     2  NS_C_Explosion + 1 référence Pack complexe (les 12 BP_VFXC_* sont dans Test/Composes_BP)
├── Test/               16  résultats produits à partir des templates
├── Sources_Cuisson/     4  simulations lourdes, à cuire, interdites en jeu
├── A_Supprimer/       165  non retenu, sous-dossiers d'origine gardés (+ dossiers vides)
├── Materials/          40  matériaux utilisés par les assets gardés (support, en place)
├── Textures/           32  textures utilisées par les assets gardés (support, en place)
├── EffectTypes/        29  types d'effet (support, en place)
└── Maps/                7  niveaux de travail (support, en place)
```

## Rôle des dossiers

| Dossier | Rôle |
|---|---|
| `Templates/1_Briques/` | Briques de base : une seule fonction (flash, traînée, brume, débris…), réglages communs `User.Color` / `User.Scale` + 1 ou 2 propres. On les combine dans les composés. |
| `Templates/2_Base/` | Templates de base : un effet complet et simple par type (impact, slash, feu, eau…). Ce sont les versions retenues par PB. |
| `Templates/3_Complexes/` | Effets complexes livrés : un seul NS `NS_C_<Nom>` par effet, qui assemble en émetteurs briques et templates (convention du 03/12), et références Pack complexes gardées comme cible visuelle. |
| `Test/` | Résultats produits à partir des templates : variantes de couleur (glace), réglages prêts à l'emploi, démonstrations. |
| `Sources_Cuisson/` | Simulations Niagara lourdes (balistique, FLIP). Elles servent uniquement à produire des flipbooks cuits (geyser, fontaine). **Interdites en jeu.** |
| `A_Supprimer/` | Tout ce qui n'est pas retenu, sous son dossier d'origine (`A_Supprimer/Templates/Flux/…`, `A_Supprimer/Tests/…`). Rien n'est supprimé : PB décide. |
| `Materials/`, `Textures/` | Matériaux et textures encore utilisés par un asset gardé ou par une carte. Ceux qui ne servaient qu'à des assets de `A_Supprimer` y sont partis aussi (54). |
| `EffectTypes/`, `Maps/` | Support, inchangés. |

## Assets retenus et leur usage

### `Templates/1_Briques/` (14)

- `NS_B_DarkSmoke_Pack` : fumée sombre en boucle (émetteur du pack sA).
- `NS_B_Debris_Mesh_Proc` : cailloux 3D projetés (mesh du pack sA).
- `NS_B_Distortion_Proc` : distorsion (réfraction 2D).
- `NS_B_ElectricArc_Proc` : arc électrique entre deux points (User.StartPos/EndPos).
- `NS_B_Flash_Proc` : lueur brève + lumière dynamique.
- `NS_B_GroundGlow_Flux` : halo couché au sol, pulsation réglable.
- `NS_B_GroundMark_Flux` : brûlure au sol qui s'efface.
- `NS_B_LightColumn_Proc` : colonne de lumière verticale.
- `NS_B_Mist_Dense_NoWarmup_Flux` : brume dense (v1), gardée car utilisée par BP_VFXC_ElectricBlast.
- `NS_B_Mist_Flux` : nappe de brume basse en anneau.
- `NS_B_Mist_NoWarmup_Flux` : brume v2 sans préchauffage, pour les composés.
- `NS_B_RingGrow_Proc` : anneau couché qui s'ouvre + écho.
- `NS_B_Rising_Flux` : braises lentes qui montent.
- `NS_B_Trail_Flux` : traînée ruban à attacher à un objet qui bouge.

### `Templates/2_Base/` (25)

- `NS_T_Ambient_Flux` : ambiance feuilles + lucioles.
- `NS_T_Aura_Flux` : aura autour d'un personnage.
- `NS_T_Beam_Flux` : rayon.
- `NS_T_Dust_Flux` : poussière de pas.
- `NS_T_Explosion_Flux` : explosion stylisée.
- `NS_T_Fire_Candle_Baked` : bougie / petite flamme unique (fluide cuit).
- `NS_T_Fire_Multi_Baked` : 3 flammes cuites ; gardé car utilisé par BP_VFXC_Campfire et BP_VFXC_FireExplosion.
- `NS_T_Fire_Pack` : feu (sort, feu de camp) : flamme du pack, la V1 préférée de PB.
- `NS_T_Heal_Pack` : sort de soin.
- `NS_T_Impact_Flux` : impact de coup.
- `NS_T_LevelUp_Pack` : montée de niveau.
- `NS_T_Lightning_Continuous_Flux` : éclair continu qui boucle (zigzag, stroboscope) ; version corrigée depuis le 03/12 au soir, l'ancienne est dans `A_Supprimer/`.
- `NS_T_Lightning_Proc` : éclair retenu (départ et impact nets), forme pilotable.
- `NS_T_Lightning_Strike_Baked` : coup de foudre cuit + impact.
- `NS_T_MagicCircle_Flux` : cercle magique au sol.
- `NS_T_Pickup_Flux` : objet à ramasser.
- `NS_T_Portal_Flux` : portail.
- `NS_T_Projectile_Flux` : projectile avec traînée.
- `NS_T_Shield_Flux` : bouclier.
- `NS_T_Shockwave_Flux` : onde de choc au sol.
- `NS_T_Slash_Flux` : trace de coup d'épée.
- `NS_T_Smoke_Flux` : bouffee de fumée.
- `NS_T_Sparks_Flux` : gerbe d'étincelles.
- `NS_T_Water_Flux` : éclaboussure d'eau (membrane, gouttes, rides).
- `NS_T_Water_Splash_Flux` : gros plouf (ex-A2, réglage de NS_T_Water_Flux), utilisé par BP_VFXC_WaterImpact.

### `Templates/3_Complexes/` (2)

- `NS_C_Explosion` : explosion complète en un seul NS, 11 émetteurs (03/12, voir `2026-12-03_complexes_NS.md`).
- `NS_T_MagicCircle_Pack` : référence complexe (cible visuelle du cercle magique).

### `Test/Composes_BP/` (12, anciens composés Blueprint, rangés le 03/12)

- `BP_VFXC_Campfire` : effet composé.
- `BP_VFXC_ChainLightning` : effet composé.
- `BP_VFXC_ElectricBlast` : effet composé.
- `BP_VFXC_FireExplosion` : effet composé.
- `BP_VFXC_FireSlash` : effet composé.
- `BP_VFXC_Fireball` : effet composé.
- `BP_VFXC_HealSpell` : effet composé.
- `BP_VFXC_MagicCircle` : effet composé.
- `BP_VFXC_Meteor` : effet composé.
- `BP_VFXC_PortalOpen` : effet composé.
- `BP_VFXC_Summon` : effet composé.
- `BP_VFXC_WaterImpact` : effet composé.

### `Test/` (16)

- `BP_Test_TrailDemo` : démonstration de la traînée.
- `NS_Ambient_Flux_Ice_01` : variante glace du template Ambient.
- `NS_Aura_Flux_Ice_01` : variante glace du template Aura.
- `NS_Dust_Flux_Ice_01` : variante glace du template Dust.
- `NS_Explosion_Flux_Ice_01` : variante glace du template Explosion.
- `NS_Heal_Pack_Ice_01` : variante glace du soin.
- `NS_Impact_Flux_Ice_01` : variante glace du template Impact.
- `NS_MagicCircle_Flux_Ice_02` : variante glace du cercle magique.
- `NS_Pickup_Flux_Ice_01` : variante glace du template Pickup.
- `NS_Portal_Flux_Ice_01` : variante glace du template Portal.
- `NS_Projectile_Flux_Ice_01` : variante glace du template Projectile.
- `NS_Shield_Flux_Ice_01` : variante glace du template Shield.
- `NS_Shockwave_Flux_Ice_01` : variante glace du template Shockwave.
- `NS_Slash_Flux_Ice_01` : variante glace du template Slash.
- `NS_Smoke_Flux_Ice_01` : variante glace du template Smoke.
- `NS_Water_A1_Petite` : réglage petite éclaboussure de NS_T_Water_Flux.

### `Sources_Cuisson/` (4)

- `NS_Bake_Water` : simulation balistique lourde, sert seulement à cuire des flipbooks (geyser, fontaine).
- `NS_Bake_Water_B1` : simulation balistique lourde, sert seulement à cuire des flipbooks (geyser, fontaine).
- `NS_Bake_Water_B2` : simulation balistique lourde, sert seulement à cuire des flipbooks (geyser, fontaine).
- `NS_Fluid_B1_Sim` : essai Niagara Fluids (FLIP), source de cuisson.

## Ancien nom → nouveau nom

| Ancien nom | Nouveau nom | Usage |
|---|---|---|
| `Bricks/NS_B_Flash` | `Templates/1_Briques/NS_B_Flash_Proc` | lueur brève + lumière dynamique |
| `Bricks/NS_B_ElectricArc` | `Templates/1_Briques/NS_B_ElectricArc_Proc` | arc électrique entre deux points (User.StartPos/EndPos) |
| `Bricks/NS_B_Trail` | `Templates/1_Briques/NS_B_Trail_Flux` | traînée ruban à attacher à un objet qui bouge |
| `Bricks/NS_T_Mist_v2` | `Templates/1_Briques/NS_B_Mist_Flux` | nappe de brume basse en anneau |
| `Bricks/NS_T_Mist_v2_SansPrechauffage` | `Templates/1_Briques/NS_B_Mist_NoWarmup_Flux` | brume v2 sans préchauffage, pour les composés |
| `Bricks/NS_T_Mist_SansPrechauffage` | `Templates/1_Briques/NS_B_Mist_Dense_NoWarmup_Flux` | brume dense (v1), gardée car utilisée par BP_VFXC_ElectricBlast |
| `Bricks/NS_B_Debris_Mesh` | `Templates/1_Briques/NS_B_Debris_Mesh_Proc` | cailloux 3D projetés (mesh du pack sA) |
| `Bricks/NS_B_GroundMark_v2` | `Templates/1_Briques/NS_B_GroundMark_Flux` | brûlure au sol qui s'efface |
| `Bricks/NS_B_Distortion` | `Templates/1_Briques/NS_B_Distortion_Proc` | distorsion (réfraction 2D) |
| `Bricks/NS_B_Rising` | `Templates/1_Briques/NS_B_Rising_Flux` | braises lentes qui montent |
| `Bricks/NS_B_GroundGlow` | `Templates/1_Briques/NS_B_GroundGlow_Flux` | halo couché au sol, pulsation réglable |
| `Bricks/NS_B_RingGrow` | `Templates/1_Briques/NS_B_RingGrow_Proc` | anneau couché qui s'ouvre + écho |
| `Bricks/NS_B_LightColumn` | `Templates/1_Briques/NS_B_LightColumn_Proc` | colonne de lumière verticale |
| `Bricks/NS_B_DarkSmoke` | `Templates/1_Briques/NS_B_DarkSmoke_Pack` | fumée sombre en boucle (émetteur du pack sA) |
| `Templates/Flux/NS_T_Impact_Flux_v2` | `Templates/2_Base/NS_T_Impact_Flux` | impact de coup |
| `Templates/Flux/NS_T_Slash_Flux` | `Templates/2_Base/NS_T_Slash_Flux` | trace de coup d'épée |
| `Templates/Flux/NS_T_Projectile_Flux` | `Templates/2_Base/NS_T_Projectile_Flux` | projectile avec traînée |
| `Templates/Flux/NS_T_Shockwave_Flux` | `Templates/2_Base/NS_T_Shockwave_Flux` | onde de choc au sol |
| `Templates/Flux/NS_T_Smoke_Flux` | `Templates/2_Base/NS_T_Smoke_Flux` | bouffee de fumée |
| `Templates/Flux/NS_T_Explosion_Flux` | `Templates/2_Base/NS_T_Explosion_Flux` | explosion stylisée |
| `Templates/Flux/NS_T_Sparks_Flux_v2` | `Templates/2_Base/NS_T_Sparks_Flux` | gerbe d'étincelles |
| `Templates/Flux/NS_T_Aura_Flux` | `Templates/2_Base/NS_T_Aura_Flux` | aura autour d'un personnage |
| `Templates/Pack/NS_T_Fire` | `Templates/2_Base/NS_T_Fire_Pack` | feu (sort, feu de camp) : flamme du pack, la V1 préférée de PB |
| `Templates/Pack/NS_T_Fire_v5B` | `Templates/2_Base/NS_T_Fire_Candle_Baked` | bougie / petite flamme unique (fluide cuit) |
| `Templates/Pack/NS_T_Fire_v4B` | `Templates/2_Base/NS_T_Fire_Multi_Baked` | 3 flammes cuites ; gardé car utilisé par BP_VFXC_Campfire et BP_VFXC_FireExplosion |
| `Templates/Pack/NS_T_Heal` | `Templates/2_Base/NS_T_Heal_Pack` | sort de soin |
| `Templates/Flux/NS_T_Shield_Flux` | `Templates/2_Base/NS_T_Shield_Flux` | bouclier |
| `Templates/Flux/NS_T_Lightning_v4A` | `Templates/2_Base/NS_T_Lightning_Proc` | éclair retenu (départ et impact nets), forme pilotable |
| `Templates/Flux/NS_T_Lightning_v4B` | `Templates/2_Base/NS_T_Lightning_Strike_Baked` | coup de foudre cuit + impact |
| `Templates/Flux/NS_T_Lightning_v3` | `A_Supprimer/NS_T_Lightning_Continuous_Flux` (03/12 soir) | ancien éclair continu, ne bouclait pas |
| `Test/NS_Lightning_Continuous_Boucle` | `Templates/2_Base/NS_T_Lightning_Continuous_Flux` (03/12 soir, déplacé et renommé par PB) | éclair continu qui boucle |
| `Templates/Flux/NS_T_Beam_v2` | `Templates/2_Base/NS_T_Beam_Flux` | rayon |
| `Templates/Flux/NS_T_MagicCircle_v2` | `Templates/2_Base/NS_T_MagicCircle_Flux` | cercle magique au sol |
| `Templates/Flux/NS_T_Portal_Flux` | `Templates/2_Base/NS_T_Portal_Flux` | portail |
| `Templates/Flux/NS_T_Pickup_Flux` | `Templates/2_Base/NS_T_Pickup_Flux` | objet à ramasser |
| `Templates/Pack/NS_T_LevelUp_v3` | `Templates/2_Base/NS_T_LevelUp_Pack` | montée de niveau |
| `Templates/Flux/NS_T_Dust_Flux` | `Templates/2_Base/NS_T_Dust_Flux` | poussière de pas |
| `Templates/Flux/NS_T_Water_v4` | `Templates/2_Base/NS_T_Water_Flux` | éclaboussure d'eau (membrane, gouttes, rides) |
| `Templates/Flux/NS_T_Ambient_Flux` | `Templates/2_Base/NS_T_Ambient_Flux` | ambiance feuilles + lucioles |
| `Templates/Pack/NS_T_MagicCircle` | `Templates/3_Complexes/NS_T_MagicCircle_Pack` | référence complexe (cible visuelle du cercle magique) |
| `Composed/BP_VFXC_Campfire` | `Test/Composes_BP/BP_VFXC_Campfire` | effet composé |
| `Composed/BP_VFXC_ChainLightning` | `Test/Composes_BP/BP_VFXC_ChainLightning` | effet composé |
| `Composed/BP_VFXC_ElectricBlast` | `Test/Composes_BP/BP_VFXC_ElectricBlast` | effet composé |
| `Composed/BP_VFXC_FireExplosion` | `Test/Composes_BP/BP_VFXC_FireExplosion` | effet composé |
| `Composed/BP_VFXC_FireSlash` | `Test/Composes_BP/BP_VFXC_FireSlash` | effet composé |
| `Composed/BP_VFXC_Fireball` | `Test/Composes_BP/BP_VFXC_Fireball` | effet composé |
| `Composed/BP_VFXC_HealSpell` | `Test/Composes_BP/BP_VFXC_HealSpell` | effet composé |
| `Composed/BP_VFXC_MagicCircle` | `Test/Composes_BP/BP_VFXC_MagicCircle` | effet composé |
| `Composed/BP_VFXC_Meteor` | `Test/Composes_BP/BP_VFXC_Meteor` | effet composé |
| `Composed/BP_VFXC_PortalOpen` | `Test/Composes_BP/BP_VFXC_PortalOpen` | effet composé |
| `Composed/BP_VFXC_Summon` | `Test/Composes_BP/BP_VFXC_Summon` | effet composé |
| `Composed/BP_VFXC_WaterImpact` | `Test/Composes_BP/BP_VFXC_WaterImpact` | effet composé |
| `Generated/Flux/NS_Ambient_Flux_Ice_01` | `Test/NS_Ambient_Flux_Ice_01` | variante glace du template Ambient |
| `Generated/Flux/NS_Aura_Flux_Ice_01` | `Test/NS_Aura_Flux_Ice_01` | variante glace du template Aura |
| `Generated/Flux/NS_Dust_Flux_Ice_01` | `Test/NS_Dust_Flux_Ice_01` | variante glace du template Dust |
| `Generated/Flux/NS_Explosion_Flux_Ice_01` | `Test/NS_Explosion_Flux_Ice_01` | variante glace du template Explosion |
| `Generated/Flux/NS_Pickup_Flux_Ice_01` | `Test/NS_Pickup_Flux_Ice_01` | variante glace du template Pickup |
| `Generated/Flux/NS_Portal_Flux_Ice_01` | `Test/NS_Portal_Flux_Ice_01` | variante glace du template Portal |
| `Generated/Flux/NS_Projectile_Flux_Ice_01` | `Test/NS_Projectile_Flux_Ice_01` | variante glace du template Projectile |
| `Generated/Flux/NS_Shield_Flux_Ice_01` | `Test/NS_Shield_Flux_Ice_01` | variante glace du template Shield |
| `Generated/Flux/NS_Shockwave_Flux_Ice_01` | `Test/NS_Shockwave_Flux_Ice_01` | variante glace du template Shockwave |
| `Generated/Flux/NS_Slash_Flux_Ice_01` | `Test/NS_Slash_Flux_Ice_01` | variante glace du template Slash |
| `Generated/Flux/NS_Smoke_Flux_Ice_01` | `Test/NS_Smoke_Flux_Ice_01` | variante glace du template Smoke |
| `Generated/Flux/NS_Impact_Flux_Ice_01` | `Test/NS_Impact_Flux_Ice_01` | variante glace du template Impact |
| `Generated/Flux/NS_MagicCircle_Flux_Ice_02` | `Test/NS_MagicCircle_Flux_Ice_02` | variante glace du cercle magique |
| `Generated/Pack/NS_Heal_Pack_Ice_01` | `Test/NS_Heal_Pack_Ice_01` | variante glace du soin |
| `Generated/Water/NS_Water_A1_Petite` | `Test/NS_Water_A1_Petite` | réglage petite éclaboussure de NS_T_Water_Flux |
| `Generated/Water/NS_Water_A2_Plouf` | `Templates/2_Base/NS_T_Water_Splash_Flux` (ex-`NS_Water_A2_Plouf`) | réglage gros plouf de NS_T_Water_Flux |
| `Generated/Water/NS_Water_B2_Plouf` | `A_Supprimer/Generated/Water/NS_Water_B2_Plouf` (via `Test/`, le 03/12) | plouf cuit, écarté par PB ; plus utilisé |
| `Tests/BP_Test_TrailDemo` | `Test/BP_Test_TrailDemo` | démonstration de la traînée |
| `Bake/NS_Bake_Water` | `Sources_Cuisson/NS_Bake_Water` | simulation balistique lourde, sert seulement à cuire des flipbooks (geyser, fontaine) |
| `Bake/NS_Bake_Water_B1` | `Sources_Cuisson/NS_Bake_Water_B1` | simulation balistique lourde, sert seulement à cuire des flipbooks (geyser, fontaine) |
| `Bake/NS_Bake_Water_B2` | `Sources_Cuisson/NS_Bake_Water_B2` | simulation balistique lourde, sert seulement à cuire des flipbooks (geyser, fontaine) |
| `Generated/Water/Fluids/NS_Fluid_B1_Sim` | `Sources_Cuisson/NS_Fluid_B1_Sim` | essai Niagara Fluids (FLIP), source de cuisson |

## Parti dans A_Supprimer (sous-dossiers d'origine gardes)

- Racine (03/12 soir) : `NS_T_Lightning_Continuous_Flux` (ancien éclair continu, remplacé par la version qui boucle, même nom, dans `Templates/2_Base/`).

- `Bricks/` (3) : `NS_B_Debris_Sprite`, `NS_B_GroundMark`, `NS_T_Mist`
- `Composed/` (1) : `BP_VFXC_Fireball_v4_avant_etincelles_v2`
- `Generated/Flux/` (7) : `NS_Beam_Flux_Ice_01`, `NS_Fire_Flux_Ice_01`, `NS_Impact_Flux_01`, `NS_Lightning_Flux_Ice_01`, `NS_MagicCircle_Flux_Ice_01`, `NS_Sparks_Flux_Ice_01`, `NS_Water_Flux_Ice_01`
- `Generated/Pack/` (3) : `NS_Impact_Ice_01`, `NS_Impact_Ice_02`, `NS_LevelUp_Pack_Ice_01`
- `Generated/Water/` (1) : `NS_Water_B1_Petite`
- `Materials/` (14) : `MI_Aura_Pack`, `MI_Beam_Flux`, `MI_Fire_Flux`, `MI_GroundMark_Flux`, `MI_Heal_Flux`, `MI_Impact_Flux_03`, `MI_LevelUp_Flux`, `MI_Lightning_Flux`, `MI_Mist_Pack`, `MI_Slash_Flux_01`, `MI_Slash_Flux_04`, `MI_Slash_Flux_04M`, `MI_Slash_Flux_04M_v2`, `MI_Smoke_Pack`
- `Materials/Nuit/` (3) : `MI_Fire_v4A_Langues`, `MI_Lightning_v4B_Flipbook_8x4`, `MI_Water_B1_Flipbook_8x8`
- `Materials/V2/` (9) : `MI_V2_FireTongue_Flux`, `MI_V2_Fire_Flipbook_4x4`, `MI_V2_HealColumn`, `MI_V2_LevelColumn`, `MI_V2_LevelShard_Flux`, `MI_V2_LightningStrip_Flux`, `MI_V2_WaterCrown_Flipbook_4x4`, `MI_V2_WaterCrown_Flux`, `MI_V3_WaterCylinder`
- `Templates/Flux/` (14) : `NS_T_Beam_Flux`, `NS_T_Fire_Flux`, `NS_T_Heal_Flux`, `NS_T_Heal_v2`, `NS_T_Impact_Flux`, `NS_T_LevelUp_Flux`, `NS_T_LevelUp_v2`, `NS_T_Lightning_Flux`, `NS_T_Lightning_v2`, `NS_T_MagicCircle_Flux`, `NS_T_Sparks_Flux`, `NS_T_Water_Flux`, `NS_T_Water_v2`, `NS_T_Water_v3`
- `Templates/Pack/` (15) : `NS_T_Aura`, `NS_T_Explosion`, `NS_T_Fire_v2`, `NS_T_Fire_v4A`, `NS_T_Impact`, `NS_T_Impact_A_BasicHit_old`, `NS_T_LevelUp`, `NS_T_Lightning`, `NS_T_Pickup`, `NS_T_Portal`, `NS_T_Projectile`, `NS_T_Shockwave`, `NS_T_Slash`, `NS_T_Smoke`, `NS_T_Sparks`
- `Tests/` (24) : `BP_Test_IsValidDSL`, `NS_B_GroundMark_essai1`, `NS_T_Smoke_invisible_old`, `NS_T_Sparks_invisible_old`, `NS_Test_AddEmitter`, `NS_Test_Capabilities`, `NS_Test_Explosion_Base`, `NS_Test_Glow_Additif`, `NS_Test_Impact_Flux_03_Brut`, `NS_Test_Membrane`, `NS_Test_MeshProbe`, `NS_Test_Mist_Pack`, `NS_Test_Onde_BoundsDyn`, `NS_Test_Onde_SansET`, `NS_Test_Projectile_Base_B`, `NS_Test_Projectile_Flux_Copie`, `NS_Test_Projectile_Ice_v1`, `NS_Test_Slash_Base_B`, `NS_Test_Slash_Flux_01`, `NS_Test_Slash_Flux_04M`, `NS_Test_Slash_Ice_v1`, `NS_Test_Smoke_MatFlux`, `NS_Test_Smoke_Temoin`, `NS_Test_Sparks_SansUpdateAge`
- `Textures/Impact/` (3) : `T_Impact_Flux_01`, `T_Impact_Flux_02`, `T_Impact_Flux_03`
- `Textures/Lot34/` (4) : `T_Fire_Flux`, `T_Heal_Flux`, `T_LevelUp_Flux`, `T_Lightning_Flux`
- `Textures/Mist/` (1) : `T_Mist_Cloud_Flux`
- `Textures/Nuit/` (8) : `T_Fire_v4A_Langues_4x4`, `T_Fire_v4B_8x8`, `T_Fire_v5B_8x8`, `T_Water_B1_Flipbook_8x8`, `T_Water_B1_Flipbook_8x8_RGBA`, `T_Water_B1_Flipbook_8x8_v2`, `T_Water_B2_Flipbook_8x8`, `T_Water_B2_Flipbook_8x8_RGBA`
- `Textures/Projectile/` (1) : `T_Projectile_Flux_Tete`
- `Textures/Shockwave/` (1) : `T_Shockwave_Flux`
- `Textures/Slash/` (4) : `T_Slash_Flux_01`, `T_Slash_Flux_04`, `T_Slash_Flux_04_Miroir`, `T_Slash_Flux_04_Miroir_v2`
- `Textures/V2/` (6) : `T_FireTongue_Flux`, `T_Fire_Flipbook_4x4`, `T_LevelShard_Flux`, `T_LightningStrip_Flux`, `T_WaterCrown_Flipbook_4x4`, `T_WaterCrown_Flux`
- `_Redirecteurs/` (26) : `NS_Ambient_Flux_Ice_01_redir`, `NS_Beam_Flux_Ice_01_redir`, `NS_Dust_Flux_Ice_01_redir`, `NS_Fire_Flux_Ice_01_redir`, `NS_Heal_Pack_Ice_01_redir`, `NS_Impact_Ice_01_redir`, `NS_Impact_Ice_02_redir`, `NS_LevelUp_Pack_Ice_01_redir`, `NS_Lightning_Flux_Ice_01_redir`, `NS_MagicCircle_Flux_Ice_01_redir`, `NS_Pickup_Flux_Ice_01_redir`, `NS_Portal_Flux_Ice_01_redir`, `NS_Projectile_Flux_Ice_01_redir`, `NS_Shield_Flux_Ice_01_redir`, `NS_Slash_Flux_Ice_01_redir`, `NS_Sparks_Flux_Ice_01_redir`, `NS_T_Impact_A_BasicHit_old_redir`, `NS_T_Impact_redir`, `NS_T_Impact_redir2`, `NS_T_Projectile_Flux_redir`, `NS_T_Projectile_redir`, `NS_T_Slash_Flux_redir`, `NS_T_Slash_redir`, `NS_T_Sparks_Flux_redir`, `NS_T_Sparks_redir`, `NS_Water_Flux_Ice_01_redir`

## Vérifications faites

- **Déplacements** : 221 assets, tous avec l'outil de déplacement d'Unreal (les références suivent). Aucun échec.
- **Fix Up Redirectors** : l'outil Unreal n'existe pas dans le MCP. Je l'ai fait à la main :
  - les 5 cartes de `Maps/` qui pointaient encore vers des redirecteurs ont été réenregistrées : elles pointent maintenant vers les vrais chemins. Le seul changement est une étiquette de métadonnée `VFXC_Rangement = 2026-12-03`, qui a servi à les marquer comme modifiées ;
  - les 13 redirecteurs devenus orphelins sont rangés dans `A_Supprimer/_Redirecteurs/` (suffixe `_redir_0312`), sans être supprimés.
- **Références** : aucun asset de `Templates/`, `Test/`, `Sources_Cuisson/`, `Materials/`, `Textures/` ou `EffectTypes/` ne dépend de `A_Supprimer/`.
  - Seules les cartes de travail y pointent encore : `L_VFXStudio`, `L_VFXStudio_Projectile`, `L_VFXStudio_Slash`, `L_VFXCompare_AvantApres`, `L_VFXPreview`. Elles montraient d'anciennes versions pour comparaison.
- **Compilation** : les 60 NS gardés (`Templates/`, `Test/`, `Sources_Cuisson/`) sont à l'état « UpToDate », sans erreur.
- **Simulate** : les 12 composés et `BP_Test_TrailDemo` ont été lancés un par un en Simulate. Aucune erreur Blueprint, et tous s'affichent. Planche : `previews/final/Verif_rangement_composes.png`.
  - Lancés tous ensemble, loin de la caméra, ils donnaient des erreurs « Accessed None » sur `SpawnSystemAtLocation` : les systèmes étaient écartés à cause de la distance. Ce n'est pas lié au rangement.

## Points à signaler

- **`NS_T_Fire_Multi_Baked` (ex-`NS_T_Fire_v4B`)** a été enregistré par le déplacement. Unreal enregistre l'asset qu'il déplace, et le garder était nécessaire car `BP_VFXC_Campfire` et `BP_VFXC_FireExplosion` l'utilisent. Son contenu est celui du disque : seul le préchauffage avait été touché, puis remis à l'identique (0).
- **`NS_T_Water_Flux` (ex-v4)** était marqué « modifié » en mémoire et a été enregistré par le déplacement. Son préchauffage est bien à 0.
- **`Materials/MI_Water_Flux`** reste marqué « modifié » sans que je sache par quoi (probablement un drapeau d'usage ajouté automatiquement par Unreal). Il n'a pas bougé et je ne l'ai pas enregistré. Si Unreal le propose à la fermeture, on peut l'enregistrer sans risque ou le laisser.
- **Gardés seulement parce qu'un composé les utilise** :
  - `NS_T_Fire_Multi_Baked` (v4B, écarté pour les flammes multiples) ;
  - `NS_T_Lightning_Strike_Baked` (v4B, variante), utilisé par `BP_VFXC_ChainLightning` ;
  - `NS_B_Mist_Dense_NoWarmup_Flux` (brume v1 sans préchauffage), utilisé par `BP_VFXC_ElectricBlast`.
- **`/Game/VFXCreator/Tests/NS_Test_DupV4B`** : copie de test jamais enregistrée, en mémoire seulement. Elle est laissée là et disparaîtra à la fermeture d'Unreal si on n'enregistre pas.
- **Dossiers anciens vides** : `Bricks/`, `Composed/`, `Generated/`, `Templates/Flux/`, `Templates/Pack/`, `Bake/`, `_Redirecteurs/`. Ils n'ont plus d'asset ; Unreal les masque ou les retire au prochain démarrage. `Tests/` ne contient plus que `NS_Test_DupV4B`.
- **Sauvegarde avant rangement** : `sauvegardes/VFXCreator_2026-12-03_avant_rangement/` (331 fichiers, 137 Mo).
- **Réglages du projet** : aucun modifié.

## Suite du 03/12 (après le rangement)

- **WaterImpact** : `BP_VFXC_WaterImpact` utilise maintenant le gros plouf A2 (`Templates/2_Base/NS_T_Water_Splash_Flux` (ex-`NS_Water_A2_Plouf`), produit depuis `NS_T_Water_Flux`), à l'échelle 1,1, lancé en premier ; 2e anneau à 0,3 s (déchirure de la membrane). Vérifié en Simulate : centré, aucune erreur. Avant/après : `previews/composes/WaterImpact_A2.png`. Script : `scripts/unreal/waterimpact_a2.py`.
  - Ancienne version conservée : `A_Supprimer/Composed/BP_VFXC_WaterImpact_avant_A2`.
  - Plus rien de gardé n'utilise B2 : `NS_Water_B2_Plouf`, `MI_Water_B2_Flipbook_8x8` et `T_Water_B2_Flipbook_8x8_v2` sont passés dans `A_Supprimer/` (Generated/Water, Materials/Nuit, Textures/Nuit). `Test/` compte 16 assets, `Templates/2_Base` 25, `Materials` 40, `Textures` 32.
  - Le gros plouf A2 a ensuite été promu template : `Test/NS_Water_A2_Plouf` → `Templates/2_Base/NS_T_Water_Splash_Flux` (outil Unreal, le BP a suivi, aucun redirecteur restant). WaterImpact revérifié en Simulate (centré, 0 erreur). Contrôle : aucun asset de `Templates/` ne dépend de `Test/`, `Tests/` ou `A_Supprimer/`.
- **Dossiers vides** : la suppression de dossiers a été refusée par mon garde-fou. Je les ai donc déplacés, vides, dans `A_Supprimer/_Dossiers_vides/` : `Bake`, `Bricks`, `Composed`, `Generated` (avec Flux, Pack, Water/Fluids), `Templates_Flux`, `Templates_Pack`, `_Redirecteurs`. Vérifié sur disque : aucun fichier dedans.
- **`Tests/`** reste : il ne contient sur disque aucun fichier, seulement `NS_Test_DupV4B` en mémoire, jamais enregistré. Le déplacer l'aurait enregistré (interdit), donc il est laissé tel quel : il disparaît à la fermeture d'Unreal (répondre « Ne pas enregistrer » pour lui), et le dossier `Tests/` vide pourra alors être retiré.
