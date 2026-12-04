# Selection de la bibliotheque Meshes3D (04/12) : (type, nom_copie, source, usage).
# Copie dans /Game/VFXCreator/Templates/0_Meshes3D/<type>/<nom_copie>. Les originaux des packs ne sont jamais modifies.
# Nom : SM_VFX_<Type>_<Variante>_<Pack>. Packs : AMFX12/13/14, BlinkDash, RPG, VarPack, FreeSpells, HnS, Tofu, Vef, sA.
G = '/Game/'
SEL = [
    # --- Slash : croissants et disques a UV radiales (masque en U/V pour dessiner le coup)
    ('Slash', 'SM_VFX_Slash_Radial_HnS', 'Hack_And_Slash_FX/Meshes/SM_VFX_Slash_Radial_1', 'disque plat a trou, UV radiales : slash tournant complet'),
    ('Slash', 'SM_VFX_Slash_RadialLarge_HnS', 'Hack_And_Slash_FX/Meshes/SM_VFX_Slash_Radial_3', 'disque plus large (celui de NS_T_Slash_Flux)'),
    ('Slash', 'SM_VFX_Slash_Half_HnS', 'Hack_And_Slash_FX/Meshes/SM_VFX_Slash_Radial_Half_2', 'demi-disque : coup horizontal de 180 degres'),
    ('Slash', 'SM_VFX_Slash_Twist_HnS', 'Hack_And_Slash_FX/Meshes/SM_VFX_Slash_Curve', 'coupe torsadee (bande qui monte en tournant)'),
    ('Slash', 'SM_VFX_Slash_Volume_HnS', 'Hack_And_Slash_FX/Meshes/SM_VFX_Volume_Radial_Slash', 'croissant epais, en volume, vertical'),
    ('Slash', 'SM_VFX_Slash_Crescent_sA', 'sA_Megapack_v1/sA_Rayvfx/Models/SM_Bended_X', 'croissant fin en arc (lame)'),
    ('Slash', 'SM_VFX_Slash_Swipe_RPG', 'FX_RPGEffects/Meshes/SM_Swipe', 'bande plate en arc, grand coup balaye'),
    ('Slash', 'SM_VFX_Slash_Spiral_RPG', 'FX_RPGEffects/Meshes/SM_Spiral', 'arc qui s enroule en spirale (fin de coup)'),
    ('Slash', 'SM_VFX_Slash_Arc_BlinkDash', 'BlinkAndDashVFX/Meshes/SM_VFX_Curve_2', 'arc vertical court (coup montant)'),
    ('Slash', 'SM_VFX_Slash_Band_BlinkDash', 'BlinkAndDashVFX/Meshes/SM_VFX_Curve_3', 'bande arquee epaisse'),
    ('Slash', 'SM_VFX_Slash_Loop_BlinkDash', 'BlinkAndDashVFX/Meshes/SM_VFX_Curve_5', 'boucle complete (tourbillon d arme)'),
    ('Slash', 'SM_VFX_Slash_TwistWide_BlinkDash', 'BlinkAndDashVFX/Meshes/SM_VFX_Curve_6', 'large ruban vrille'),
    ('Slash', 'SM_VFX_Slash_WindLine_AMFX14', 'AdvancedMagicFX14/Meshes/SM_ky_windLine17rot', 'trait de vent en arc, allonge'),
    ('Slash', 'SM_VFX_Slash_Helix_Tofu', 'SlashTrail_SoftTofu/Resource/mesh/SM_HelixCenter_M', 'ruban en helice (coup tourne vers le haut)'),
    # --- Cone
    ('Cone', 'SM_VFX_Cone_Dash_BlinkDash', 'BlinkAndDashVFX/Meshes/SM_VFX_Cone_1', 'cone court ouvert vers l avant (dash, souffle)'),
    ('Cone', 'SM_VFX_Cone_DashLong_BlinkDash', 'BlinkAndDashVFX/Meshes/SM_VFX_Cone_2', 'cone de dash, autre profil'),
    ('Cone', 'SM_VFX_Cone_Funnel_RPG', 'FX_RPGEffects/Meshes/SM_Cone', 'entonnoir ouvert vers le haut (aspiration, invocation)'),
    ('Cone', 'SM_VFX_Cone_Bullet_AMFX12', 'AdvancedMagicFX12/Meshes/SM_ky_cylinderBend04', 'ogive fermee (pointe de projectile, choc)'),
    ('Cone', 'SM_VFX_Cone_Lance_AMFX13', 'AdvancedMagicFX13/Meshes/SM_ky_lans', 'petit cone pointu (lance, rayon de vitesse)'),
    ('Cone', 'SM_VFX_Cone_Flare_Vef', 'Vefects/Easy_Shockwaves_VFX/Shared/Meshes/SM_VFX_Cyl_In_Out_Floor_Depth_01', 'cone evase au sol (onde de choc qui monte)'),
    # --- Anneau / disque
    ('Anneau', 'SM_VFX_Ring_Flat_sA', 'sA_Megapack_v1/sA_SkillSet_1/Models/Sm_Ring_2', 'anneau plat fin couche'),
    ('Anneau', 'SM_VFX_Ring_Band_sA', 'sA_Megapack_v1/sA_Projectilevfx/Vfx/Models/SM_Fx_Ring', 'anneau en bande basse'),
    ('Anneau', 'SM_VFX_Ring_Wall_RPG', 'FX_RPGEffects/Meshes/SM_CurvedRing', 'anneau mur (onde de choc verticale)'),
    ('Anneau', 'SM_VFX_Ring_Aura_HnS', 'Hack_And_Slash_FX/Meshes/SM_VFX_Slash_aURA', 'bande annulaire bombee'),
    ('Anneau', 'SM_VFX_Ring_WindBand_AMFX14', 'AdvancedMagicFX14/Meshes/SM_ky_windLine30', 'bande de vent circulaire basse'),
    ('Anneau', 'SM_VFX_Ring_Floor_Vef', 'Vefects/Easy_Shockwaves_VFX/Shared/Meshes/SM_VFX_Cyl_In_Out_Floor_01', 'disque au sol a UV radiales (onde de choc)'),
    ('Anneau', 'SM_VFX_Ring_Disc_RPG', 'FX_RPGEffects/Meshes/SM_Disc', 'disque troue (cercle magique, onde)'),
    ('Anneau', 'SM_VFX_Ring_DiscDist_AMFX13', 'AdvancedMagicFX13/Meshes/SM_ky_circleDist5', 'disque a bord dechiquete (eclaboussure au sol)'),
    ('Anneau', 'SM_VFX_Ring_Torus_Tofu', 'SlashTrail_SoftTofu/Resource/mesh/SM_HalfSphere_02', 'bourrelet plat (impact au sol)'),
    # --- Sphere
    ('Sphere', 'SM_VFX_Sphere_UV_sA', 'sA_Megapack_v1/sA_Rayvfx/Models/SM_UV_Sphere', 'sphere UV 2 m (bouclier, boule)'),
    ('Sphere', 'SM_VFX_Sphere_Low_AMFX14', 'AdvancedMagicFX14/Meshes/SM_ky_sphere_lowpoly', 'sphere legere 168 tris (beaucoup de particules)'),
    ('Sphere', 'SM_VFX_Sphere_Pieces_HnS', 'Hack_And_Slash_FX/Meshes/SM_VFX_Sphere_Pieces', 'sphere en eclats (bouclier qui se brise)'),
    # --- Dome / hemisphere
    ('Dome', 'SM_VFX_Dome_Hemi_sA', 'sA_Megapack_v1/sA_Rayvfx/Models/SM_Hemi_Sphere', 'demi-sphere 2 m (dome bouclier, zone)'),
    ('Dome', 'SM_VFX_Dome_Flat_AMFX14', 'AdvancedMagicFX14/Meshes/SM_ky_sphereHarf', 'dome aplati (impact au sol, onde)'),
    ('Dome', 'SM_VFX_Dome_Bowl_AMFX12', 'AdvancedMagicFX12/Meshes/SM_ky_sphereHarf03', 'bol profond (explosion qui s ouvre)'),
    ('Dome', 'SM_VFX_Dome_Inverted_HnS', 'Hack_And_Slash_FX/Meshes/SM_VFX_Semi_Sphere_Inverted', 'coque inversee tournee vers l avant (impact directionnel)'),
    # --- Cylindre / colonne
    ('Cylindre', 'SM_VFX_Cylinder_Open_HnS', 'Hack_And_Slash_FX/Meshes/SM_VFX_Cylinder', 'cylindre ouvert large et bas'),
    ('Cylindre', 'SM_VFX_Cylinder_Low_AMFX14', 'AdvancedMagicFX14/Meshes/SM_ky_cylinder_superLow', 'cylindre ouvert tres leger'),
    ('Cylindre', 'SM_VFX_Cylinder_Flare_AMFX14', 'AdvancedMagicFX14/Meshes/SM_ky_cylinderBend07', 'colonne evasee aux deux bouts (pilier de lumiere)'),
    ('Cylindre', 'SM_VFX_Cylinder_Tall_sA', 'sA_Megapack_v1/sA_Projectilevfx/Vfx/Models/SM_Cyl', 'colonne haute (rayon vertical, aura)'),
    ('Cylindre', 'SM_VFX_Cylinder_Beam_sA', 'sA_Megapack_v1/sA_Rayvfx/Models/SM_RayTube_1', 'tube de rayon tres long (laser)'),
    ('Cylindre', 'SM_VFX_Cylinder_BeamWavy_sA', 'sA_Megapack_v1/sA_Rayvfx/Models/SM_RayTube_2', 'tube de rayon ondule'),
    # --- Aura (murs evases)
    ('Aura', 'SM_VFX_Aura_Low_sA', 'sA_Megapack_v1/sA_StylizedAttacksPack/Models/SM_Aura_1', 'mur d aura bas et evase'),
    ('Aura', 'SM_VFX_Aura_Tall_sA', 'sA_Megapack_v1/sA_StylizedAttacksPack/Models/SM_Aura_2', 'mur d aura haut'),
    ('Aura', 'SM_VFX_Aura_WallDist_AMFX14', 'AdvancedMagicFX14/Meshes/SM_ky_auraWall_distA_lowPoly', 'mur d aura a bord deforme'),
    # --- Tornade
    ('Tornade', 'SM_VFX_Tornado_Low_AMFX14', 'AdvancedMagicFX14/Meshes/SM_ky_tornado06_lowpoly', 'tornade vrillee, version legere'),
    ('Tornade', 'SM_VFX_Tornado_Thin_VarPack', 'FX_VarietyPack/Meshes/SM_ky_tornado07', 'tornade etroite'),
    ('Tornade', 'SM_VFX_Tornado_Whirl_RPG', 'FX_RPGEffects/Meshes/SM_Whirlwind', 'tourbillon en entonnoir, tres leger'),
    ('Tornade', 'SM_VFX_Tornado_WindSmoke_AMFX13', 'AdvancedMagicFX13/Meshes/SM_ky_windSmoke', 'cornet de fumee montante'),
    # --- Pointe / eclat
    ('Pointe', 'SM_VFX_Spike_Thorn_sA', 'sA_Megapack_v1/sA_SkillSet_1/Models/Sm_Thorn_2', 'epine droite (pic qui sort du sol)'),
    ('Pointe', 'SM_VFX_Spike_ThornBent_sA', 'sA_Megapack_v1/sA_SkillSet_1/Models/Sm_Thorn_1', 'epine courbee'),
    ('Pointe', 'SM_VFX_Spike_Group_sA', 'sA_Megapack_v1/sA_SkillSet_1/Models/Sm_Thorns_Group', 'bouquet d epines'),
    ('Pointe', 'SM_VFX_Spike_Earth_RPG', 'FX_RPGEffects/Meshes/SM_EarthSpike', 'pic de roche'),
    ('Pointe', 'SM_VFX_Spike_Star_AMFX12', 'AdvancedMagicFX12/Meshes/SM_ky_needle01', 'oursin de pointes (impact, cristal)'),
    ('Pointe', 'SM_VFX_Spike_Shard_Tofu', 'SlashTrail_SoftTofu/Resource/mesh/SM_GroundAttack_01', 'eclat effile'),
    # --- Roche / debris
    ('Roche', 'SM_VFX_Rock_Debris_sA', 'sA_Megapack_v1/sA_StylizedAttacksPack/Models/SM_DebrisRock_1', 'caillou stylise (celui de NS_B_Debris_Mesh_Proc)'),
    ('Roche', 'SM_VFX_Rock_Slab_sA', 'sA_Megapack_v1/sA_StylizedAttacksPack/Models/SM_DebrisRock_2', 'dalle cassee plate'),
    ('Roche', 'SM_VFX_Rock_Chunk_sA', 'sA_Megapack_v1/sA_StylizedAttacksPack/Models/SM_DebrisRock_3', 'bloc anguleux'),
    ('Roche', 'SM_VFX_Rock_Pebble_RPG', 'FX_RPGEffects/Meshes/SM_Stone', 'galet lisse'),
    ('Roche', 'SM_VFX_Rock_Low_Tofu', 'SlashTrail_SoftTofu/Resource/mesh/SM_Stone_01', 'eclat de pierre 10 tris (debris en masse)'),
    # --- Sol (fissures, impacts)
    ('Sol', 'SM_VFX_Ground_CrackRound_sA', 'sA_Megapack_v1/sA_StylizedAttacksPack/Models/SM_GroundCrackAura2', 'fissure ronde a plat (impact au sol)'),
    ('Sol', 'SM_VFX_Ground_CrackLine_sA', 'sA_Megapack_v1/sA_StylizedAttacksPack/Models/SM_GroundCrackAura3a', 'fissure en ligne (onde qui avance)'),
    ('Sol', 'SM_VFX_Ground_Slam_RPG', 'FX_RPGEffects/Meshes/SM_EarthSlam', 'dalles soulevees en ligne'),
    ('Sol', 'SM_VFX_Ground_RockRing_Tofu', 'SlashTrail_SoftTofu/Resource/mesh/SM_GroundAttackRock_02', 'couronne de roches au sol'),
    # --- Plans
    ('Plan', 'SM_VFX_Plane_Quad_HnS', 'Hack_And_Slash_FX/Meshes/SM_VFX_Quad', 'quad 2 m couche'),
    ('Plan', 'SM_VFX_Plane_Cross_AMFX14', 'AdvancedMagicFX14/Meshes/SM_ky_quadCross', 'deux quads croises (flamme, fumee vue de partout)'),
    ('Plan', 'SM_VFX_Plane_Long_sA', 'sA_Megapack_v1/sA_StylizedAttacksPack/Models/SM_LongPlane', 'plan long 10 m x 2 m, pivot au bout (rayon au sol)'),
    ('Plan', 'SM_VFX_Plane_Bend_VarPack', 'FX_VarietyPack/Meshes/SM_ky_planeBend', 'plan legerement courbe'),
    # --- Formes (icones et objets)
    ('Forme', 'SM_VFX_Shape_Shield_RPG', 'FX_RPGEffects/Meshes/SM_Shield', 'ecu de bouclier'),
    ('Forme', 'SM_VFX_Shape_Bolt_RPG', 'FX_RPGEffects/Meshes/SM_Lightning_Bolt', 'eclair en zigzag'),
    ('Forme', 'SM_VFX_Shape_Cross_RPG', 'FX_RPGEffects/Meshes/SM_HealingCross', 'croix de soin'),
    ('Forme', 'SM_VFX_Shape_Crown_sA', 'sA_Megapack_v1/sA_Projectilevfx/Vfx/Models/SM_Projectile_2', 'couronne d eclaboussure (impact liquide)'),
    ('Forme', 'SM_VFX_Shape_Comet_sA', 'sA_Megapack_v1/sA_StylizedAttacksPack/Models/SM_Meteor_Windy', 'meteore avec trainee de vent'),
]
