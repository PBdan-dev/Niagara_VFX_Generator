"""Exercice 02, Teleport v2 : SM_BeamCylinder, cylindre ouvert (rayon 50, hauteur 100, 48 x 16), normales sortantes lisses,
UV : u = angle / 2pi (x 2 répétitions), v = 0 en bas -> 1 en haut. Usage : python cylindre_obj.py"""
import math, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "meshes"
NA, NR, R, H = 48, 16, 50.0, 100.0
vs, ns, uvs, fs = [], [], [], []
for j in range(NR + 1):
    t = j / NR
    for i in range(NA + 1):
        a = 2 * math.pi * i / NA
        vs.append((R * math.cos(a), R * math.sin(a), H * t)); ns.append((math.cos(a), math.sin(a), 0.0)); uvs.append((2.0 * i / NA, t))
for j in range(NR):
    for i in range(NA):
        a = j * (NA + 1) + i + 1; b = a + 1; c = a + NA + 1; d = c + 1
        fs.append((a, b, d)); fs.append((a, d, c))
with open(OUT / "SM_BeamCylinder.obj", "w") as f:
    f.write("# SM_BeamCylinder, genere par scripts/cylindre_obj.py\n")
    for x, y, z in vs: f.write("v %.3f %.3f %.3f\n" % (x, y, z))
    for u, v in uvs: f.write("vt %.4f %.4f\n" % (u, 1 - v))
    for x, y, z in ns: f.write("vn %.4f %.4f %.4f\n" % (x, y, z))
    for a, b, c in fs: f.write("f %d/%d/%d %d/%d/%d %d/%d/%d\n" % (a, a, a, b, b, b, c, c, c))
print("SM_BeamCylinder", len(fs), "triangles")
