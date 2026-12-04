# Bibliothèque de meshes 3D VFX : `/Game/VFXCreator/Templates/0_Meshes3D/`

Créée le 4 décembre 2026. **73 static meshes copiés** depuis les packs du Content, rangés en 13 dossiers par forme.
Les originaux des packs n'ont été ni déplacés, ni modifiés, ni enregistrés (références des packs vérifiées identiques avant/après chaque copie).

## Convention de nom

`SM_VFX_<Forme>_<Usage>_<Détail>` (renommage demandé par PB le 04/12), sans suffixe de pack.
- **Forme** : Slash, Cone, Ring, Sphere, Dome, Cylinder, Aura, Tornado, Spike, Rock, Ground, Plane, Shape (dossiers : Slash, Cone, Anneau, Sphere, Dome, Cylindre, Aura, Tornade, Pointe, Roche, Sol, Plan, Forme).
- **Usage** : à quoi il sert d'abord (Spin, Dash, Shockwave, Shield, Debris…).
- **Détail** : ce qui le distingue de ses voisins (Thin, Tall, Twisted…).
- La source exacte est dans la colonne Source et dans le tag de métadonnées `VFXC_Source` de chaque asset.

## À savoir

- Le matériau par défaut de chaque copie reste celui du pack (dépendance vers le pack, sans risque). Dans Niagara, on met toujours son propre matériau en surcharge.
- Taille = boîte englobante en cm (X × Y × Z). Pivot = centre de la boîte : `0,0,0` = pivot au centre ; une valeur Z positive = pivot en bas (posé au sol).
- Les meshes à plus de 1 000 triangles (rayons RayTube, tornade fine, couronne, comète, fissures, bouquet d'épines) sont à garder pour 1 à quelques particules, pas pour des dizaines.
- Aucun Nanite, LOD unique (normal pour des meshes de particules).
- Planche : `previews/meshes3d/Planche_Meshes3D.png` (vue 3/4, matériau de debug UV : rose/bleu = sens des UV).

## Inventaire

| Dossier | Nom | Source (pack / mesh d'origine) | Tris | Taille (cm) | Pivot | Usage |
|---|---|---|---:|---|---|---|
| Slash | `SM_VFX_Slash_Spin_Disc` | Hack & Slash FX / `SM_VFX_Slash_Radial_1` | 128 | 200×200×0 | 0,0,0 | disque plat a trou, UV radiales : slash tournant complet |
| Slash | `SM_VFX_Slash_Spin_DiscWide` | Hack & Slash FX / `SM_VFX_Slash_Radial_3` | 128 | 220×220×0 | 0,0,0 | disque plus large (celui de NS_T_Slash_Flux) |
| Slash | `SM_VFX_Slash_Horizontal_HalfDisc` | Hack & Slash FX / `SM_VFX_Slash_Radial_Half_2` | 160 | 200×138×0 | 0,31,0 | demi-disque : coup horizontal de 180 degres |
| Slash | `SM_VFX_Slash_Rising_Twist` | Hack & Slash FX / `SM_VFX_Slash_Curve` | 152 | 192×168×65 | 0,12,0 | coupe torsadee (bande qui monte en tournant) |
| Slash | `SM_VFX_Slash_Vertical_Thick` | Hack & Slash FX / `SM_VFX_Volume_Radial_Slash` | 128 | 39×119×233 | -1,57,-1 | croissant epais, en volume, vertical |
| Slash | `SM_VFX_Slash_Blade_Crescent` | sA Megapack / `SM_Bended_X` | 64 | 57×157×157 | -27,0,0 | croissant fin en arc (lame) |
| Slash | `SM_VFX_Slash_Sweep_FlatArc` | FX RPG Effects / `SM_Swipe` | 16 | 291×744×0 | 146,0,0 | bande plate en arc, grand coup balaye |
| Slash | `SM_VFX_Slash_Finisher_Spiral` | FX RPG Effects / `SM_Spiral` | 126 | 109×96×61 | -7,-9,30 | arc qui s enroule en spirale (fin de coup) |
| Slash | `SM_VFX_Slash_Upward_Arc` | Blink & Dash VFX / `SM_VFX_Curve_2` | 64 | 114×52×137 | -42,11,63 | arc vertical court (coup montant) |
| Slash | `SM_VFX_Slash_Heavy_Band` | Blink & Dash VFX / `SM_VFX_Curve_3` | 132 | 221×115×115 | 11,-1,2 | bande arquee epaisse |
| Slash | `SM_VFX_Slash_Whirl_Loop` | Blink & Dash VFX / `SM_VFX_Curve_5` | 204 | 197×181×69 | 7,1,2 | boucle complete (tourbillon d arme) |
| Slash | `SM_VFX_Slash_Rising_TwistWide` | Blink & Dash VFX / `SM_VFX_Curve_6` | 180 | 91×179×152 | 0,4,6 | large ruban vrille |
| Slash | `SM_VFX_Slash_Wind_Line` | Advanced Magic FX 14 / `SM_ky_windLine17rot` | 336 | 67×22×15 | -32,0,0 | trait de vent en arc, allonge |
| Slash | `SM_VFX_Slash_Rising_Helix` | SlashTrail (SoftTofu) / `SM_HelixCenter_M` | 320 | 102×76×135 | 13,-13,61 | ruban en helice (coup tourne vers le haut) |
| Cone | `SM_VFX_Cone_Dash_Short` | Blink & Dash VFX / `SM_VFX_Cone_1` | 448 | 53×200×200 | -4,0,0 | cone court ouvert vers l avant (dash, souffle) |
| Cone | `SM_VFX_Cone_Dash_Long` | Blink & Dash VFX / `SM_VFX_Cone_2` | 480 | 42×195×195 | -2,0,0 | cone de dash, autre profil |
| Cone | `SM_VFX_Cone_Summon_Funnel` | FX RPG Effects / `SM_Cone` | 40 | 125×125×204 | 0,0,102 | entonnoir ouvert vers le haut (aspiration, invocation) |
| Cone | `SM_VFX_Cone_Projectile_Tip` | Advanced Magic FX 12 / `SM_ky_cylinderBend04` | 300 | 11×11×21 | 0,0,11 | ogive fermee (pointe de projectile, choc) |
| Cone | `SM_VFX_Cone_Speed_Lance` | Advanced Magic FX 13 / `SM_ky_lans` | 24 | 12×6×6 | -6,0,0 | petit cone pointu (lance, rayon de vitesse) |
| Cone | `SM_VFX_Cone_Shockwave_Flare` | Vefects Easy Shockwaves / `SM_VFX_Cyl_In_Out_Floor_Depth_01` | 384 | 200×200×100 | 0,0,50 | cone evase au sol (onde de choc qui monte) |
| Anneau | `SM_VFX_Ring_Ground_Thin` | sA Megapack / `Sm_Ring_2` | 72 | 120×120×0 | 0,0,0 | anneau plat fin couche |
| Anneau | `SM_VFX_Ring_Pulse_LowBand` | sA Megapack / `SM_Fx_Ring` | 64 | 183×183×12 | 0,0,0 | anneau en bande basse |
| Anneau | `SM_VFX_Ring_Shockwave_Wall` | FX RPG Effects / `SM_CurvedRing` | 128 | 436×436×107 | 0,0,0 | anneau mur (onde de choc verticale) |
| Anneau | `SM_VFX_Ring_Aura_Bulged` | Hack & Slash FX / `SM_VFX_Slash_aURA` | 256 | 200×200×77 | 0,0,0 | bande annulaire bombee |
| Anneau | `SM_VFX_Ring_Wind_Band` | Advanced Magic FX 14 / `SM_ky_windLine30` | 84 | 19×19×7 | 0,0,0 | bande de vent circulaire basse |
| Anneau | `SM_VFX_Ring_Shockwave_Floor` | Vefects Easy Shockwaves / `SM_VFX_Cyl_In_Out_Floor_01` | 384 | 200×200×0 | 0,0,0 | disque au sol a UV radiales (onde de choc) |
| Anneau | `SM_VFX_Ring_MagicCircle_Disc` | FX RPG Effects / `SM_Disc` | 640 | 389×389×0 | 0,0,0 | disque troue (cercle magique, onde) |
| Anneau | `SM_VFX_Ring_Splash_Jagged` | Advanced Magic FX 13 / `SM_ky_circleDist5` | 320 | 32×31×0 | 1,1,0 | disque a bord dechiquete (eclaboussure au sol) |
| Anneau | `SM_VFX_Ring_Impact_Torus` | SlashTrail (SoftTofu) / `SM_HalfSphere_02` | 544 | 76×76×9 | 0,0,4 | bourrelet plat (impact au sol) |
| Sphere | `SM_VFX_Sphere_Shield_Smooth` | sA Megapack / `SM_UV_Sphere` | 960 | 200×200×200 | 0,0,0 | sphere UV 2 m (bouclier, boule) |
| Sphere | `SM_VFX_Sphere_Particle_Low` | Advanced Magic FX 14 / `SM_ky_sphere_lowpoly` | 168 | 20×20×21 | 0,0,0 | sphere legere 168 tris (beaucoup de particules) |
| Sphere | `SM_VFX_Sphere_ShieldBreak_Shards` | Hack & Slash FX / `SM_VFX_Sphere_Pieces` | 360 | 116×165×165 | -58,0,0 | sphere en eclats (bouclier qui se brise) |
| Dome | `SM_VFX_Dome_Shield_Hemi` | sA Megapack / `SM_Hemi_Sphere` | 480 | 200×200×100 | 0,0,50 | demi-sphere 2 m (dome bouclier, zone) |
| Dome | `SM_VFX_Dome_Impact_Flat` | Advanced Magic FX 14 / `SM_ky_sphereHarf` | 300 | 19×19×7 | 0,0,3 | dome aplati (impact au sol, onde) |
| Dome | `SM_VFX_Dome_Explosion_Bowl` | Advanced Magic FX 12 / `SM_ky_sphereHarf03` | 672 | 18×18×17 | 0,0,5 | bol profond (explosion qui s ouvre) |
| Dome | `SM_VFX_Dome_Impact_Directional` | Hack & Slash FX / `SM_VFX_Semi_Sphere_Inverted` | 320 | 85×303×303 | 34,0,0 | coque inversee tournee vers l avant (impact directionnel) |
| Cylindre | `SM_VFX_Cylinder_Aura_WideLow` | Hack & Slash FX / `SM_VFX_Cylinder` | 128 | 200×200×100 | 0,0,50 | cylindre ouvert large et bas |
| Cylindre | `SM_VFX_Cylinder_Generic_Light` | Advanced Magic FX 14 / `SM_ky_cylinder_superLow` | 64 | 19×19×20 | 0,0,10 | cylindre ouvert tres leger |
| Cylindre | `SM_VFX_Cylinder_Pillar_Flared` | Advanced Magic FX 14 / `SM_ky_cylinderBend07` | 320 | 20×20×22 | 0,0,11 | colonne evasee aux deux bouts (pilier de lumiere) |
| Cylindre | `SM_VFX_Cylinder_Pillar_Tall` | sA Megapack / `SM_Cyl` | 64 | 200×200×298 | 0,0,150 | colonne haute (rayon vertical, aura) |
| Cylindre | `SM_VFX_Cylinder_Beam_Straight` | sA Megapack / `SM_RayTube_1` | 4352 | 199×199×1686 | 0,0,843 | tube de rayon tres long (laser) |
| Cylindre | `SM_VFX_Cylinder_Beam_Wavy` | sA Megapack / `SM_RayTube_2` | 4352 | 246×246×1686 | 0,0,843 | tube de rayon ondule |
| Aura | `SM_VFX_Aura_Wall_Low` | sA Megapack / `SM_Aura_1` | 64 | 88×88×57 | 0,0,28 | mur d aura bas et evase |
| Aura | `SM_VFX_Aura_Wall_Tall` | sA Megapack / `SM_Aura_2` | 64 | 67×67×111 | 0,0,55 | mur d aura haut |
| Aura | `SM_VFX_Aura_Wall_Jagged` | Advanced Magic FX 14 / `SM_ky_auraWall_distA_lowPoly` | 288 | 24×24×20 | 0,0,10 | mur d aura a bord deforme |
| Tornade | `SM_VFX_Tornado_Vortex_Twisted` | Advanced Magic FX 14 / `SM_ky_tornado06_lowpoly` | 727 | 32×33×36 | 1,1,16 | tornade vrillee, version legere |
| Tornade | `SM_VFX_Tornado_Vortex_Thin` | FX Variety Pack / `SM_ky_tornado07` | 1341 | 24×19×35 | 2,-2,16 | tornade etroite |
| Tornade | `SM_VFX_Tornado_Whirlwind_Funnel` | FX RPG Effects / `SM_Whirlwind` | 245 | 218×208×319 | 4,0,160 | tourbillon en entonnoir, tres leger |
| Tornade | `SM_VFX_Tornado_Smoke_Cone` | Advanced Magic FX 13 / `SM_ky_windSmoke` | 448 | 19×19×29 | 0,0,14 | cornet de fumee montante |
| Pointe | `SM_VFX_Spike_Ground_Straight` | sA Megapack / `Sm_Thorn_2` | 126 | 71×72×142 | -1,1,71 | epine droite (pic qui sort du sol) |
| Pointe | `SM_VFX_Spike_Ground_Bent` | sA Megapack / `Sm_Thorn_1` | 126 | 73×50×141 | 7,1,70 | epine courbee |
| Pointe | `SM_VFX_Spike_Ground_Cluster` | sA Megapack / `Sm_Thorns_Group` | 1638 | 119×132×141 | 20,0,70 | bouquet d epines |
| Pointe | `SM_VFX_Spike_Rock_Pillar` | FX RPG Effects / `SM_EarthSpike` | 42 | 76×73×172 | -1,0,52 | pic de roche |
| Pointe | `SM_VFX_Spike_Impact_Star` | Advanced Magic FX 12 / `SM_ky_needle01` | 508 | 23×23×22 | 0,0,1 | oursin de pointes (impact, cristal) |
| Pointe | `SM_VFX_Spike_Shard_Thin` | SlashTrail (SoftTofu) / `SM_GroundAttack_01` | 223 | 7×7×24 | 0,0,7 | eclat effile |
| Roche | `SM_VFX_Rock_Debris_Stylized` | sA Megapack / `SM_DebrisRock_1` | 176 | 42×28×28 | -2,0,-2 | caillou stylise (celui de NS_B_Debris_Mesh_Proc) |
| Roche | `SM_VFX_Rock_Debris_Slab` | sA Megapack / `SM_DebrisRock_2` | 64 | 32×37×15 | 2,-3,2 | dalle cassee plate |
| Roche | `SM_VFX_Rock_Debris_Chunk` | sA Megapack / `SM_DebrisRock_3` | 56 | 30×31×19 | -1,1,1 | bloc anguleux |
| Roche | `SM_VFX_Rock_Debris_Pebble` | FX RPG Effects / `SM_Stone` | 92 | 16×14×9 | 0,0,1 | galet lisse |
| Roche | `SM_VFX_Rock_Debris_Mass` | SlashTrail (SoftTofu) / `SM_Stone_01` | 10 | 17×24×20 | 3,-6,0 | eclat de pierre 10 tris (debris en masse) |
| Sol | `SM_VFX_Ground_Crack_Round` | sA Megapack / `SM_GroundCrackAura2` | 762 | 182×182×10 | -1,-1,5 | fissure ronde a plat (impact au sol) |
| Sol | `SM_VFX_Ground_Crack_Line` | sA Megapack / `SM_GroundCrackAura3a` | 1126 | 1001×59×7 | 500,-4,3 | fissure en ligne (onde qui avance) |
| Sol | `SM_VFX_Ground_Slam_Slabs` | FX RPG Effects / `SM_EarthSlam` | 92 | 359×605×69 | 152,0,35 | dalles soulevees en ligne |
| Sol | `SM_VFX_Ground_Slam_RockRing` | SlashTrail (SoftTofu) / `SM_GroundAttackRock_02` | 1888 | 200×200×50 | 0,0,25 | couronne de roches au sol |
| Plan | `SM_VFX_Plane_Generic_Quad` | Hack & Slash FX / `SM_VFX_Quad` | 2 | 200×200×7 | 0,0,0 | quad 2 m couche |
| Plan | `SM_VFX_Plane_Billboard_Cross` | Advanced Magic FX 14 / `SM_ky_quadCross` | 4 | 20×20×20 | 0,0,10 | deux quads croises (flamme, fumee vue de partout) |
| Plan | `SM_VFX_Plane_Beam_Long` | sA Megapack / `SM_LongPlane` | 2 | 1000×200×0 | 500,0,0 | plan long 10 m x 2 m, pivot au bout (rayon au sol) |
| Plan | `SM_VFX_Plane_Generic_Bent` | FX Variety Pack / `SM_ky_planeBend` | 32 | 20×5×20 | 0,2,0 | plan legerement courbe |
| Forme | `SM_VFX_Shape_Shield_Crest` | FX RPG Effects / `SM_Shield` | 240 | 17×89×125 | 0,0,0 | ecu de bouclier |
| Forme | `SM_VFX_Shape_Lightning_Bolt` | FX RPG Effects / `SM_Lightning_Bolt` | 48 | 91×86×527 | -11,4,263 | eclair en zigzag |
| Forme | `SM_VFX_Shape_Heal_Cross` | FX RPG Effects / `SM_HealingCross` | 140 | 38×158×161 | 0,0,0 | croix de soin |
| Forme | `SM_VFX_Shape_Splash_Crown` | sA Megapack / `SM_Projectile_2` | 3150 | 275×252×147 | 0,5,42 | couronne d eclaboussure (impact liquide) |
| Forme | `SM_VFX_Shape_Meteor_Comet` | sA Megapack / `SM_Meteor_Windy` | 2112 | 261×261×310 | 0,0,-55 | meteore avec trainee de vent |

## Ce qui a été vu et écarté

178 static meshes parcourus (hors décors de démo, armes, personnages). Écartés : les doublons d'un pack à l'autre (les `SM_ky_*` d'Advanced Magic FX 12/13/14 et FX Variety Pack, les sphères `SM_Fx_Sphere` répétées dans 4 sous-packs sA), les décors (salles de démo, sols), les objets (flèches, fusils, roquette, haches, épées, pièces), et les meshes trop lourds pour des particules (`Sm_Boulder_*` 3 072 à 15 360 tris, `SM_Meteor` 12 288 tris).

Scripts : `scripts/meshes3d_liste.py` (sélection), `scripts/meshes3d_noms.py` (renommage), `scripts/unreal/meshes3d_*.py` (statistiques, vignettes, captures), `scripts/planche_meshes3d.py` (planche).
