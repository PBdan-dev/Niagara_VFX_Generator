"""Reporte dans glace_build.py / glace_assets.py les réglages finaux de NS_C_IceSpell (03/12)."""
import pathlib
U = pathlib.Path(__file__).resolve().parent / "unreal"
def patch(f, pairs):
    s = f.read_text(encoding="utf-8")
    for a, b in pairs:
        assert a in s, a
        s = s.replace(a, b)
    f.write_text(s, encoding="utf-8")
patch(U / "glace_build.py", [
    ("lerp(500.0, 1100.0,", "lerp(350.0, 750.0,"),
    ("('Particles.Color',LC,'float4(1.0, 1.0, 1.0, 1.0)'),\n         ('Particles.DynamicMaterialParameter',V4,'float4(0.0,",
     "('Particles.Color',LC,'float4(0.7, 0.9, 1.0, 1.0)'),\n         ('Particles.DynamicMaterialParameter',V4,'float4(0.0,"),
    ("lerp(1.0, 2.6, %s) * (1.0 - saturate((%s - 0.7) / 0.3)) * User.Scale",
     "lerp(1.6, 3.6, %s) * (1.0 - saturate((%s - 0.7) / 0.3)) * step(0.0, Particles.Position.z) * User.Scale"),
    ("0.65, 0.88, 1.0, 0.35 *", "0.55, 0.80, 1.0, 0.6 *"),
])
patch(U / "glace_assets.py", [
    ("float3 deep=float3(0.04,0.22,0.55), mid=float3(0.30,0.70,0.95), hi=float3(0.85,0.98,1.0);\nfloat3 col = l>0.72 ? hi : (l>0.45 ? mid : deep);\ncol = lerp(col, hi, saturate((UV.y-0.55)*1.6)*0.7);\ncol += F*float3(0.5,0.9,1.0)*0.8;",
     "float3 deep=float3(0.03,0.16,0.45), mid=float3(0.18,0.55,0.90), hi=float3(0.80,0.96,1.0);\nfloat3 col = l>0.82 ? hi : (l>0.55 ? mid : deep);\ncol = lerp(col, hi, saturate((UV.y-0.7)*2.0)*0.5);\ncol += F*float3(0.35,0.85,1.0)*0.6;"),
    ("float rim=(r>edge-0.06 && r<edge)?1.0:0.0;\nfloat crack=N2>0.62?1.0:0.0;\nfloat3 base=float3(0.45,0.75,0.95), white=float3(0.92,0.98,1.0);\nfloat3 col=lerp(base,white,max(rim,crack*0.8));\nfloat a=inside*(0.45+0.35*N1+0.3*rim)",
     "float rim=(r>edge-0.05 && r<edge)?1.0:0.0;\nfloat crack=N2>0.64?1.0:0.0;\nfloat3 base=float3(0.30,0.58,0.88), white=float3(0.90,0.98,1.0);\nfloat3 col=lerp(base,white,max(rim,crack*0.75));\nfloat a=inside*(0.30+0.30*N1+0.45*max(rim,crack))"),
])
print("ok")
