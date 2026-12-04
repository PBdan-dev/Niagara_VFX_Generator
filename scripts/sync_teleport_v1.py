"""Reporte dans teleport_build.py les réglages finaux de NS_C_Teleport (03/12) : tout en M_VFXC_FlashCelCold (lisible sur fond clair),
tailles et couleurs, DynParam explicite (sinon le disque disparaît), colonne alignée sur une vitesse verticale."""
import pathlib
f = pathlib.Path(__file__).resolve().parent / "unreal" / "teleport_build.py"
s = f.read_text(encoding="utf-8")
R = [
    ("DOT=M+'V2/MI_V2_Ember_Flux'\nSPARK=M+'MI_Sparks_Flux'\nRING=M+'MI_Shockwave_Flux_Additive'\nCOL=M+'Nuit/MI_Column_Grad'",
     "# tout en flash cel froid : les additifs (MI_V2_Ember_Flux, MI_Shockwave_Flux_Additive) disparaissaient sur le désert clair,\n"
     "# et MI_Column_Grad restait couché. D.y = trou (anneau), D.z = étoile ; DynParam toujours écrit explicitement.\n"
     "DOT=SPARK=RING=COL=M+'M_VFXC_FlashCelCold'\nD0='float4(0.0, 0.0, 0.0, 0.0)'"),
    ("lerp(9.0, 15.0, %s) * (1.0 + 0.6", "lerp(14.0, 22.0, %s) * (1.0 + 0.6"),
    ("float3(1.2, 2.2, 3.0), float3(1.6, 0.9, 3.2)", "float3(0.35, 0.85, 1.0), float3(0.6, 0.45, 1.0)"),
    ("%s)'%(U,FADE))],sort=6)", "%s)'%(U,FADE)),\n        ('Particles.DynamicMaterialParameter',V4,D0)],sort=6)"),
    ("float2(4.0, 34.0)", "float2(7.0, 55.0)"),
    ("('Particles.Color',LC,'float4(1.4, 2.4, 3.2, 1.0)')],{'Alignment':'VelocityAligned'},sort=7)",
     "('Particles.Color',LC,'float4(0.4, 0.9, 1.0, 1.0)'),\n        ('Particles.DynamicMaterialParameter',V4,D0)],{'Alignment':'VelocityAligned'},sort=7)"),
    ("('Particles.Color',LC,'float4(0.8, 1.8, 3.0, 1.0 - %s)'%U2)],{'FacingMode':'CustomFacingVector'},sort=2)\ndef etape_b",
     "('Particles.Color',LC,'float4(0.35, 0.85, 1.0, 1.0 - %s)'%U2),\n        ('Particles.DynamicMaterialParameter',V4,'float4(0.0, lerp(0.75, 0.93, %s), 0.0, 0.0)'%U2)],{'FacingMode':'CustomFacingVector'},sort=2)\ndef etape_b"),
    ("lerp(8.0, 14.0, %s) * step", "lerp(14.0, 22.0, %s) * step"),
    ("('Particles.Color',LC,'float4(1.0, 2.0, 3.2, 1.0)')],sort=6)",
     "('Particles.Color',LC,'float4(0.35, 0.85, 1.0, 1.0)'),\n        ('Particles.DynamicMaterialParameter',V4,D0)],sort=6)"),
    ("('Particles.SpriteAlignment',V3,'float3(0.0, 0.0, 1.0)'),", "('Particles.Velocity',V3,'float3(0.0, 0.0, 1.0)'),   # colonne : sprite aligné sur cette vitesse verticale"),
    ("1000.0 * saturate(%s * 5.0)", "1100.0 * saturate(%s * 5.0)"),
    ("('Particles.Color',LC,'float4(1.0, 2.2, 3.2, 1.0)')],{'Alignment':'CustomAlignment','PivotInUVSpace':{'x':0.5,'y':1.0}},sort=5)",
     "('Particles.Color',LC,'float4(0.5, 0.9, 1.0, 0.9)'),\n        ('Particles.DynamicMaterialParameter',V4,D0)],{'Alignment':'VelocityAligned','PivotInUVSpace':{'x':0.5,'y':1.0}},sort=5)"),
    ("('Particles.Color',LC,'float4(0.8, 1.8, 3.0, 1.0 - %s)'%U2)],{'FacingMode':'CustomFacingVector'},sort=2)\ndef user",
     "('Particles.Color',LC,'float4(0.35, 0.85, 1.0, 1.0 - %s)'%U2),\n        ('Particles.DynamicMaterialParameter',V4,'float4(0.0, lerp(0.75, 0.93, %s), 0.0, 0.0)'%U2)],{'FacingMode':'CustomFacingVector'},sort=2)\ndef user"),
]
for a, b in R:
    assert a in s, a
    s = s.replace(a, b, 1)
f.write_text(s, encoding="utf-8")
print("ok")
