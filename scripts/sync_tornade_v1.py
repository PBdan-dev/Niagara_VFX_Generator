"""Reporte dans tornade_build.py / tornade_assets.py les réglages finaux de NS_C_SandTornado (03/12, 22:55)."""
import pathlib
U = pathlib.Path(__file__).resolve().parent / "unreal"
b = U / "tornade_build.py"
s = b.read_text(encoding="utf-8")
R = [
    ("#  - AnneauSol : 18 nuages de poussière (MI_Dust_Flux) en anneau au sol, qui tournent lentement.",
     "#  - AnneauSol : 28 nuages de poussière (MI_Mist_Flux, brun) en anneau au sol, qui tournent lentement.\n"
     "#  - AnneauPlat : l'entonnoir écrasé (x11, z 0,45) posé au sol = disque de sable en spirale, lisible de dessus."),
    ("MI_Dust_Flux (bibliothèque).", "MI_Mist_Flux (bibliothèque)."),
    ("(900 cm)", "(1 500 cm)"),
    ("'float3(9.0, 9.0, 9.0) * User.Scale'", "'float3(8.0, 8.0, 15.0) * User.Scale'"),
    ("'float3(11.7, 11.7, 9.7) * User.Scale'", "'float3(10.4, 10.4, 15.8) * User.Scale'"),
    ("* 9.0 * %s + %s)'", "* 8.0 * %s + %s)'"),
    ("%s * 880.0) * User.Scale", "%s * 1450.0) * User.Scale"),
    ("%s * 900.0) * User.Scale", "%s * 1500.0) * User.Scale"),
    ("lerp(0.18, 0.5, %s)", "lerp(0.55, 1.3, %s)"),
    ("lerp(0.06, 0.16, %s)", "lerp(0.2, 0.42, %s)"),
    ("lerp(230.0, 380.0, %s)", "lerp(300.0, 560.0, %s)"),
    ("sprite('AnneauSol',M+'MI_Dust_Flux',18,[", "sprite('AnneauSol',M+'MI_Mist_Flux',28,["),
    ("lerp(30.0, 90.0, %s)", "lerp(15.0, 55.0, %s)"),
    ("lerp(260.0, 420.0, %s)", "lerp(300.0, 480.0, %s)"),
    ("'float4(float3(0.78, 0.64, 0.46) * User.Color.rgb, 0.55)')])",
     "'float4(float3(0.30, 0.22, 0.15) * User.Color.rgb, 0.8)')])\n"
     "    mesh('AnneauPlat','SM_TornadoFunnel','M_VFXC_SandFunnel',1,[\n"
     "        ('Particles.Position',POS,'float3(0.0, 0.0, 4.0) * User.Scale'),\n"
     "        ('Particles.MeshOrientation',QT,zq('%s * %s * 3.1416 * 0.7'%(AGE,SPIN))),\n"
     "        ('Particles.Scale',V3,'float3(11.0, 11.0, 0.45) * User.Scale'),\n"
     "        ('Particles.Color',LC,'float4(User.Color.rgb * 0.8, 0.75)')],sort=2)"),
    ("(1 = 9 m de haut)", "(1 = 15 m de haut)"),
]
for a, c in R:
    assert a in s, a
    s = s.replace(a, c)
b.write_text(s, encoding="utf-8")
a = U / "tornade_assets.py"
t = a.read_text(encoding="utf-8")
for x, y in (("float soft=lerp(1.0,0.35,F);", "float soft=lerp(1.0,0.5,F);"),
             ("float a=saturate(d*0.75+0.3)*fade*soft*PC.a;", "float a=saturate(d*0.8+0.5)*fade*soft*PC.a;"),
             ("float3 lo=float3(0.20,0.12,0.055), hi=float3(0.78,0.56,0.32);", "float3 lo=float3(0.15,0.09,0.045), hi=float3(0.66,0.47,0.27);"),
             ("float3 col=lerp(lo,hi,saturate(n*0.85+v*0.2))*PC.rgb*Em;", "float3 col=lerp(lo,hi,saturate(n*0.9+v*0.15))*PC.rgb*Em;")):
    assert x in t, x
    t = t.replace(x, y)
a.write_text(t, encoding="utf-8")
print("ok")
