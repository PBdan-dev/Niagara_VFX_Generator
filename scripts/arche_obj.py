"""FireSlash v3, charge 2 : croissant VERTICAL en arche (mur de feu dressé), pur Python -> .obj.
Demi-cercle debout dans le plan Y-Z (rayon 100, pieds au sol z = 0), légèrement penché vers -X (vers la caméra de face).
UV : u = avancée le long de l'arc (0 -> 1, d'un pied à l'autre), v = 0 bord extérieur (haut, où naissent les langues) -> 1 bord intérieur.
Largeur max au sommet, effilée aux pieds. Usage : python arche_obj.py [largeur=0.45] [nom=SM_SlashArch]"""
import math, pathlib, sys
WK = float(sys.argv[1]) if len(sys.argv) > 1 else 0.45
NAME = sys.argv[2] if len(sys.argv) > 2 else "SM_SlashArch"
OUT = pathlib.Path(__file__).resolve().parent.parent / "meshes"
N, NV, PH = 48, 4, 1.5
vs, uvs, fs = [], [], []
for i in range(N + 1):
    u = i / N
    p = -PH + 2 * PH * u
    c = (-30 * math.cos(p), 100 * math.sin(p), 100 * math.cos(p))
    ny, nz = math.sin(p), math.cos(p)          # normale radiale (vers l'extérieur)
    w = (WK * (1 - (2 * u - 1) ** 2) ** 0.6 + 0.02) * 100
    for j in range(NV + 1):
        v = j / NV
        off = (0.5 - v) * w
        vs.append((c[0], c[1] + ny * off, c[2] + nz * off)); uvs.append((u, v))
for i in range(N):
    for j in range(NV):
        a = i * (NV + 1) + j + 1; b = a + 1; cc = a + NV + 1; d = cc + 1
        fs.append((a, cc, d)); fs.append((a, d, b))
with open(OUT / (NAME + ".obj"), "w") as f:
    f.write("# %s, genere par scripts/arche_obj.py\n" % NAME)
    for x, y, z in vs: f.write("v %.3f %.3f %.3f\n" % (x, y, z))
    for u, v in uvs: f.write("vt %.4f %.4f\n" % (u, 1 - v))
    f.write("vn 1 0 0\n")
    for a, b, c in fs: f.write("f %d/%d/1 %d/%d/1 %d/%d/1\n" % (a, a, b, b, c, c))
print("ok", len(vs), "sommets", len(fs), "triangles")
