# Versions retenues par type (état au 2026-12-03, après le rangement de VFX_Lab)

**Règle permanente (PB, 03/12)** : toute nouvelle brique, template ou effet composé se crée directement dans `Templates/`, dans le bon sous-dossier (`1_Briques`, `2_Base`, `3_Complexes`). Tout test qui produit un résultat à partir des templates va dans `Test/`.

**Convention de nom** : `NS_<B|T>_<Type>[_<Variante>]_<Méthode>`, sans numéro de version dans `Templates/` ; `BP_VFXC_<Nom>` sans suffixe.
- `_Pack` : adapté d'un pack ; `_Flux` : textures Flux + structure Niagara ; `_Baked` : simulation calculée hors moteur puis cuite en flipbook ; `_Proc` : Niagara procédural pur, sans texture générée.
- Méthodes combinées : on garde la dominante. Cas notés : `NS_T_Lightning_Proc` (v4A : rubans procéduraux + texture d'impact générée par script, aucune texture Flux) ; `NS_T_Fire_Candle_Baked` et `NS_T_Fire_Multi_Baked` (flamme cuite, braises et fumée du pack) ; `NS_T_Lightning_Strike_Baked` (éclair cuit + impact) ; `NS_B_Debris_Mesh_Proc` (mouvement procédural, mesh du pack sA) ; `NS_B_DarkSmoke_Pack` (émetteur et matériau du pack sA).

Arborescence complète, rôle des dossiers et table ancien → nouveau nom : `rapports/arborescence_VFXCreator.md`.

**Décisions de PB (03/12, 11 h 06)** :
- **Éclair** : `Templates/2_Base/NS_T_Lightning_Proc` (ex-v4A) retenu (part mieux du point de départ, meilleur impact) ; `NS_T_Lightning_Strike_Baked` (ex-v4B) = variante éclair cuit ; variante « éclair continu » : `Templates/2_Base/NS_T_Lightning_Continuous_Flux` (copie qui boucle, mise en place et renommée par PB le 03/12 au soir) ; l'ancien (ex-v3, ne bouclait pas) est dans `A_Supprimer/NS_T_Lightning_Continuous_Flux`.
- **Eau** : `Templates/2_Base/NS_T_Water_Flux` (ex-v4) retenu comme brique (`Test/NS_Water_A1_Petite` = réglage petite éclaboussure ; le gros plouf A2 est devenu le template `Templates/2_Base/NS_T_Water_Splash_Flux` ; réglages petite éclaboussure / gros plouf de ce gabarit). B1 et B2 écartés (B2 : explosion non centrée, gênante en 3D ; B1 pas bonne) ; tous deux dans `A_Supprimer/Generated/Water/` ; `BP_VFXC_WaterImpact` utilise maintenant A2. La simulation balistique (`Sources_Cuisson/NS_Bake_Water_B1/B2`) est gardée pour les jets soumis à la gravité (geyser, fontaine, jet qui retombe), à cuire avant usage en jeu, pas pour les explosions.
- **Feu** : `Templates/2_Base/NS_T_Fire_Pack` (V1) pour les sorts et le feu de camp ; `Templates/2_Base/NS_T_Fire_Candle_Baked` (ex-v5B) pour une bougie ou une petite flamme.

Les notes sont mon jugement sur les captures, volontairement sévères.
Les versions v2 et v3 n'ont pas de variante de couleur générée : leur teinte se règle par `User.Color` sur l'acteur.
Les anciennes versions ne sont plus à côté des retenues : elles sont dans `A_Supprimer/`, sous leur dossier d'origine (rien n'est supprimé).

**Rôle** :
- *couche simple* : un template à une fonction (`Templates/2_Base/`), qu'on combine dans `Templates/3_Complexes/` ;
- *référence complexe* : une version Pack riche, qui sert de cible visuelle à un futur composé ;
- *brique* : une brique de base de `Templates/1_Briques/` (une seule fonction, réglages communs + 1 ou 2 propres).

Rangement dans Unreal (`/Game/VFXCreator/`) :
- **Briques** : `Templates/1_Briques/`.
- **Templates de base** : `Templates/2_Base/`.
- **Composés et références complexes** : `Templates/3_Complexes/`.
- **Résultats produits à partir des templates** (variantes de couleur, réglages) : `Test/`.
- **Sources de cuisson** (interdites en jeu) : `Sources_Cuisson/`.
- **Non retenus** : `A_Supprimer/`.

## Les 20 types et la boule de feu

| # | Type | Retenue | Asset retenu | Rôle | Variante de couleur | Note /5 | Statut |
|---|---|---|---|---|---|---|---|
| 1 | Impact | Flux v2 | `/Game/VFXCreator/Templates/2_Base/NS_T_Impact_Flux` | couche simple | `Test/NS_Impact_Flux_Ice_01` (dérivée de l'ancienne) | 4,3 | v2 = même effet, étincelles corrigées (plus de grandes traînées en fin de vie) ; ancienne dans `A_Supprimer/Templates/Flux/NS_T_Impact_Flux` |
| 2 | Slash | Flux | `/Game/VFXCreator/Templates/2_Base/NS_T_Slash_Flux` | couche simple | `Test/NS_Slash_Flux_Ice_01` | 4,3 | validé par PB |
| 3 | Projectile | Flux | `/Game/VFXCreator/Templates/2_Base/NS_T_Projectile_Flux` | couche simple | `Test/NS_Projectile_Flux_Ice_01` | 4,2 | validé par PB |
| 4 | Onde de choc | Flux | `/Game/VFXCreator/Templates/2_Base/NS_T_Shockwave_Flux` | couche simple | `Test/NS_Shockwave_Flux_Ice_01` | 4,0 | validé par PB |
| 5 | Fumée | Flux | `/Game/VFXCreator/Templates/2_Base/NS_T_Smoke_Flux` | couche simple | `Test/NS_Smoke_Flux_Ice_01` | 4,2 | validé par PB |
| 6 | Explosion | Flux | `/Game/VFXCreator/Templates/2_Base/NS_T_Explosion_Flux` | couche simple | `Test/NS_Explosion_Flux_Ice_01` | 4,0 | validé par PB (gardée telle quelle) |
| 7 | Étincelles | Flux v2 | `/Game/VFXCreator/Templates/2_Base/NS_T_Sparks_Flux` | couche simple | aucune (blanc chaud → `User.Color`, orange par défaut) | 4,0 | v2 : taille qui décroît, étirement par la vitesse corrigé, extinction ; ancienne dans `A_Supprimer` |
| 8 | Aura | Flux | `/Game/VFXCreator/Templates/2_Base/NS_T_Aura_Flux` | couche simple | `Test/NS_Aura_Flux_Ice_01` | 4,2 | validé par PB (gardée telle quelle) |
| 9 | Feu | Pack | `/Game/VFXCreator/Templates/2_Base/NS_T_Fire_Pack` | référence complexe | aucune | 3,6 | **retenu par PB le 03/12** pour les sorts et le feu de camp (simple, plus gros, plus détaillé) ; **variante bougie / petite flamme : `Templates/2_Base/NS_T_Fire_Candle_Baked`** (une flamme cuite, pointe entière) ; v4B gardée sous `NS_T_Fire_Multi_Baked` car le feu de camp et l'explosion de feu l'utilisent ; v2 et v4A dans `A_Supprimer` |
| 10 | Soin | Pack | `/Game/VFXCreator/Templates/2_Base/NS_T_Heal_Pack` | référence complexe | `Test/NS_Heal_Pack_Ice_01` (couleur peu suivie) | 3,8 | Pack validée par PB |
| 11 | Bouclier | Flux | `/Game/VFXCreator/Templates/2_Base/NS_T_Shield_Flux` | couche simple | `Test/NS_Shield_Flux_Ice_01` | 3,6 | validé par PB (le sprite face caméra fait illusion) |
| 12 | Éclair | Flux v4A | `/Game/VFXCreator/Templates/2_Base/NS_T_Lightning_Proc` | couche simple | aucune (teinte par `User.Color`) | 4,2 | **retenu par PB le 03/12 (11 h)** : part mieux du point de départ, meilleur impact ; variante éclair cuit : `NS_T_Lightning_Strike_Baked` ; **variante « éclair continu » : `Templates/2_Base/NS_T_Lightning_Continuous_Flux`** (version qui boucle depuis le 03/12 au soir, 3,75), ancienne dans `A_Supprimer/NS_T_Lightning_Continuous_Flux` ; v2 dans `A_Supprimer` |
| 13 | Rayon | Flux v2 | `/Game/VFXCreator/Templates/2_Base/NS_T_Beam_Flux` | couche simple | aucune (cyan par défaut) | 3,6 | validé par PB (« on peut le conserver tel quel ») |
| 14 | Cercle magique | Flux v2 | `/Game/VFXCreator/Templates/2_Base/NS_T_MagicCircle_Flux` | couche simple (la Pack `Templates/3_Complexes/NS_T_MagicCircle_Pack` = référence complexe) | `Test/NS_MagicCircle_Flux_Ice_02` | 3,8 | validé par PB ; à enrichir plus tard (lueur, lumière, brume) |
| 15 | Portail | Flux | `/Game/VFXCreator/Templates/2_Base/NS_T_Portal_Flux` | couche simple | `Test/NS_Portal_Flux_Ice_01` | 3,8 | en attente de l'avis de PB (vu de profil) ; non modifié |
| 16 | Objet à ramasser | Flux | `/Game/VFXCreator/Templates/2_Base/NS_T_Pickup_Flux` | couche simple | `Test/NS_Pickup_Flux_Ice_01` | 3,7 | validé par PB |
| 17 | Montée de niveau | Pack v3 | `/Game/VFXCreator/Templates/2_Base/NS_T_LevelUp_Pack` | référence complexe | aucune | 4,1 | v3 : `User.LifeTime` relié, éclair parasite raccourci (0,15 × LT), durée alignée sur le soin ; Pack d'origine dans `A_Supprimer` |
| 18 | Poussière / pas | Flux | `/Game/VFXCreator/Templates/2_Base/NS_T_Dust_Flux` | couche simple | `Test/NS_Dust_Flux_Ice_01` | 3,6 | validé par PB |
| 19 | Éclaboussure d'eau | Flux v4 | `/Game/VFXCreator/Templates/2_Base/NS_T_Water_Flux` | brique / couche simple | aucune (bleu par défaut) | 4,0 | **retenu par PB le 03/12** ; réglage prêt : `Test/NS_Water_A1_Petite` ; gros plouf : `Templates/2_Base/NS_T_Water_Splash_Flux` (ex-A2) ; écartés : `A_Supprimer/Generated/Water/NS_Water_B1_Petite` et `NS_Water_B2_Plouf` ; `Sources_Cuisson/NS_Bake_Water_B1/B2` gardés pour les jets soumis à la gravité ; v3 et v2 dans `A_Supprimer` |
| 20 | Ambiance | Flux | `/Game/VFXCreator/Templates/2_Base/NS_T_Ambient_Flux` | couche simple | `Test/NS_Ambient_Flux_Ice_01` | 3,3 | validé par PB |
| – | Boule de feu composée | Blueprint | `/Game/VFXCreator/Test/Composes_BP/BP_VFXC_Fireball` | composé | réglable sur l'acteur | 4,3 | validé par PB ; pointe désormais vers les étincelles v2 et l'impact v2 (copie de l'ancien : `A_Supprimer/Composed/BP_VFXC_Fireball_v4_avant_etincelles_v2`) |

## Briques (rôle : brique)

| Brique | Asset | Réglages propres | Note /5 | Remarque |
|---|---|---|---|---|
| Flash | `/Game/VFXCreator/Templates/1_Briques/NS_B_Flash_Proc` | `User.LightIntensity`, `User.LightRadius` | 3,0 | lueur 0,15 s + lumière dynamique ; l'éclairage du sol est peu visible dans le studio déjà éclairé |
| Arc électrique | `/Game/VFXCreator/Templates/1_Briques/NS_B_ElectricArc_Proc` | `User.StartPos`, `User.EndPos` (décalages par rapport à l'acteur) | 3,6 | deux rubans de l'éclair v3, en boucle tant qu'il est actif |
| Traînée | `/Game/VFXCreator/Templates/1_Briques/NS_B_Trail_Flux` | `User.Width` | 3,4 | ruban en espace monde, texture qui défile ; à attacher à un objet qui bouge |
| Brume v2 (retenue) | `/Game/VFXCreator/Templates/1_Briques/NS_B_Mist_Flux` (+ `NS_B_Mist_NoWarmup_Flux` pour les composés) | `User.Radius`, `User.Density`, `User.Height`, `User.Speed` | 3,6 | nappe basse en anneau, opacité 0,1, l'effet central reste lisible |
| Brume v1 | `/Game/VFXCreator/A_Supprimer/Bricks/NS_T_Mist` (+ `Templates/1_Briques/NS_B_Mist_Dense_NoWarmup_Flux`) | idem | 2,8 | trop dense et trop blanche ; la version sans préchauffage reste dans les briques car `BP_VFXC_ElectricBlast` l'utilise |
| Débris 2D | `/Game/VFXCreator/A_Supprimer/Bricks/NS_B_Debris_Sprite` | `User.Count`, `User.Force` | 2,5 | sprites face caméra : petits points clairs, peu crédibles de près |
| Débris 3D | `/Game/VFXCreator/Templates/1_Briques/NS_B_Debris_Mesh_Proc` | `User.Count`, `User.Force` | 3,3 | cailloux 3D (mesh du pack sA, lecture seule) qui tournent ; retenus pour l'explosion électrique |
| Marque au sol | `/Game/VFXCreator/Templates/1_Briques/NS_B_GroundMark_Flux` | `User.Radius`, `User.Intensity` | 2,8 | brûlure Flux couchée qui s'efface ; discrète sur le sol gris (l'ancien redirecteur `NS_B_GroundMark` et le premier essai sont dans `A_Supprimer`) |
| Distorsion | `/Game/VFXCreator/Templates/1_Briques/NS_B_Distortion_Proc` | `User.Intensity`, `User.Rate` | 2,0 | matériau de réfraction 2D ; quasi invisible sur fond uni, non vérifiée sur fond texturé |
| Particules qui montent | `/Game/VFXCreator/Templates/1_Briques/NS_B_Rising_Flux` | `User.Density`, `User.Height`, `User.Radius` | 3,0 | braises lentes qui scintillent ; montée encore faible |
| Halo au sol | `/Game/VFXCreator/Templates/1_Briques/NS_B_GroundGlow_Flux` | `User.Radius`, `User.Intensity`, `User.Pulse`, `User.PulseSpeed` | 3,0 | halo couché sans bord net ; texture un peu « nuageuse » ; préchauffage retiré (sinon la couleur du Blueprint n'était pas appliquée) |
| Anneau qui s'ouvre (nuit 03/12) | `/Game/VFXCreator/Templates/1_Briques/NS_B_RingGrow_Proc` | `User.Radius` | 3,8 | anneau couché + écho, rayon lu à chaque image |
| Colonne de lumière (nuit 03/12) | `/Game/VFXCreator/Templates/1_Briques/NS_B_LightColumn_Proc` | `User.Height`, `User.Width` | 3,6 | colonne cylindrique, dégradé vertical, stries qui montent |
| Fumée sombre (nuit 03/12) | `/Game/VFXCreator/Templates/1_Briques/NS_B_DarkSmoke_Pack` | `User.Density` | 3,0 | en boucle ; peu opaque seule, bien au-dessus d'un feu (matériau de fumée du pack sA) |

## Complexes en un seul NS (convention du 03/12)

Un effet complexe livré, c'est un seul fichier Niagara, `Templates/3_Complexes/NS_C_<Nom>`, qui réunit en émetteurs les briques et les templates, avec leur timing interne. Les anciens Blueprints composés sont rangés dans `Test/Composes_BP/` : ce sont des essais, pas des livrables. Méthode : `rapports/2026-12-03_complexes_NS.md`.

| Complexe | Asset | User Parameters | Note /5 | Remarque |
|---|---|---|---|---|
| Explosion | `/Game/VFXCreator/Templates/3_Complexes/NS_C_Explosion` | `User.Color`, `User.Scale`, `User.LifeTime` (+ paramètres des briques) | 4,0 | v3 : 11 émetteurs sur 0 à 3 s (flash, onde et anneau, boule de feu jusqu à 0,9 s qui brunit en fin de vie, étincelles, débris, puis fumée claire et sombre) ; bounds fixes valables jusqu à Scale = 2 ; planche : `previews/composes/Explosion_NS_C_v3.png` (v2 3,9, BP 3,8, Pack 2,5) |

## Composés (Blueprints, rangés dans Test/Composes_BP)

| Composé | Asset | Note /5 | Remarque |
|---|---|---|---|
| Boule de feu | `/Game/VFXCreator/Test/Composes_BP/BP_VFXC_Fireball` | 4,3 | voir plus haut |
| Cercle magique composé | `/Game/VFXCreator/Test/Composes_BP/BP_VFXC_MagicCircle` | 3,1 | cercle v2 + brume v2 + halo + braises ; lisible, encore loin de la cible Pack |
| Sort de soin | `/Game/VFXCreator/Test/Composes_BP/BP_VFXC_HealSpell` | 3,2 | voir le bilan des cas complexes |
| Ouverture de portail | `/Game/VFXCreator/Test/Composes_BP/BP_VFXC_PortalOpen` | 3,3 | idem |
| Coup d'épée enflammé | `/Game/VFXCreator/Test/Composes_BP/BP_VFXC_FireSlash` | 3,0 | idem |
| Météorite | `/Game/VFXCreator/Test/Composes_BP/BP_VFXC_Meteor` | 3,2 | idem |
| Arc électrique + explosion | `/Game/VFXCreator/Test/Composes_BP/BP_VFXC_ElectricBlast` | 3,3 | voir `rapports/2026-12-02_reprises_v3.md` |
| Chaîne d'éclairs (nuit 03/12) | `/Game/VFXCreator/Test/Composes_BP/BP_VFXC_ChainLightning` | 3,6 | éclair cuit (`NS_T_Lightning_Strike_Baked`) + arcs sur 3 cibles réglables ; test IsValid |
| Feu de camp (nuit 03/12) | `/Game/VFXCreator/Test/Composes_BP/BP_VFXC_Campfire` | 4,0 | en boucle : feu `NS_T_Fire_Multi_Baked`, halo, fumée sombre |
| Invocation (nuit 03/12) | `/Game/VFXCreator/Test/Composes_BP/BP_VFXC_Summon` | 3,7 | cercle, anneaux, colonne de lumière |
| Impact d'eau magique (nuit 03/12) | `/Game/VFXCreator/Test/Composes_BP/BP_VFXC_WaterImpact` | 3,9 | **plouf A2 depuis le 03/12** (`Templates/2_Base/NS_T_Water_Splash_Flux` (ex-`NS_Water_A2_Plouf`), échelle 1,1, centré), anneaux, onde, bruine ; ancienne version avec B2 : `A_Supprimer/Composed/BP_VFXC_WaterImpact_avant_A2` ; avant/après : `previews/composes/WaterImpact_A2.png` |
| Explosion de feu (nuit 03/12) | `/Game/VFXCreator/Test/Composes_BP/BP_VFXC_FireExplosion` | 3,8 | boule Flux, débris, feux `NS_T_Fire_Multi_Baked`, fumée sombre |

## Autres assets rangés
- Tout ce qui n'est pas retenu (anciennes versions, Pack non retenues, variantes de couleur d'anciennes versions, essais de `Tests/`, redirecteurs, matériaux et textures utilisés seulement par eux) est dans `/Game/VFXCreator/A_Supprimer/`, sous son dossier d'origine. Liste détaillée : `rapports/arborescence_VFXCreator.md`.
- Démonstration de la traînée : `Test/BP_Test_TrailDemo`.
- Essai Niagara Fluids (FLIP) : `Sources_Cuisson/NS_Fluid_B1_Sim`.

## Ancien nom → nouveau nom (rangement du 03/12)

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
| `Templates/Flux/NS_T_Lightning_v3` | `Templates/2_Base/NS_T_Lightning_Continuous_Flux` | éclair continu (zigzag, stroboscope) |
| `Templates/Flux/NS_T_Beam_v2` | `Templates/2_Base/NS_T_Beam_Flux` | rayon |
| `Templates/Flux/NS_T_MagicCircle_v2` | `Templates/2_Base/NS_T_MagicCircle_Flux` | cercle magique au sol |
| `Templates/Flux/NS_T_Portal_Flux` | `Templates/2_Base/NS_T_Portal_Flux` | portail |
| `Templates/Flux/NS_T_Pickup_Flux` | `Templates/2_Base/NS_T_Pickup_Flux` | objet à ramasser |
| `Templates/Pack/NS_T_LevelUp_v3` | `Templates/2_Base/NS_T_LevelUp_Pack` | montée de niveau |
| `Templates/Flux/NS_T_Dust_Flux` | `Templates/2_Base/NS_T_Dust_Flux` | poussière de pas |
| `Templates/Flux/NS_T_Water_v4` | `Templates/2_Base/NS_T_Water_Flux` | éclaboussure d'eau (membrane, gouttes, rides) |
| `Templates/Flux/NS_T_Ambient_Flux` | `Templates/2_Base/NS_T_Ambient_Flux` | ambiance feuilles + lucioles |
| `Templates/Pack/NS_T_MagicCircle` | `Templates/3_Complexes/NS_T_MagicCircle_Pack` | référence complexe (cible visuelle du cercle magique) |
| `Composed/BP_VFXC_Campfire` | `Templates/3_Complexes/BP_VFXC_Campfire` | effet composé |
| `Composed/BP_VFXC_ChainLightning` | `Templates/3_Complexes/BP_VFXC_ChainLightning` | effet composé |
| `Composed/BP_VFXC_ElectricBlast` | `Templates/3_Complexes/BP_VFXC_ElectricBlast` | effet composé |
| `Composed/BP_VFXC_FireExplosion` | `Templates/3_Complexes/BP_VFXC_FireExplosion` | effet composé |
| `Composed/BP_VFXC_FireSlash` | `Templates/3_Complexes/BP_VFXC_FireSlash` | effet composé |
| `Composed/BP_VFXC_Fireball` | `Templates/3_Complexes/BP_VFXC_Fireball` | effet composé |
| `Composed/BP_VFXC_HealSpell` | `Templates/3_Complexes/BP_VFXC_HealSpell` | effet composé |
| `Composed/BP_VFXC_MagicCircle` | `Templates/3_Complexes/BP_VFXC_MagicCircle` | effet composé |
| `Composed/BP_VFXC_Meteor` | `Templates/3_Complexes/BP_VFXC_Meteor` | effet composé |
| `Composed/BP_VFXC_PortalOpen` | `Templates/3_Complexes/BP_VFXC_PortalOpen` | effet composé |
| `Composed/BP_VFXC_Summon` | `Templates/3_Complexes/BP_VFXC_Summon` | effet composé |
| `Composed/BP_VFXC_WaterImpact` | `Templates/3_Complexes/BP_VFXC_WaterImpact` | effet composé |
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

Ce qui est parti dans `A_Supprimer/` : liste par dossier dans `rapports/arborescence_VFXCreator.md`.
