"""NS_C_FireSlash : lame du slash, croissant en bande (pur Python -> .obj), même courbe que les flammes.
Courbe pour R = 100 (échelle appliquée par Niagara : R / 100), plan Y-Z, bombé vers +X :
  P(phi) = (0.35 cos phi, sin phi, -0.45 sin phi + 0.42 cos phi - 0.25) * 100, phi dans [-1.31, 1.31]
Épaisseur à l'écran : max au milieu, effilée aux bouts. UV : u = avancée le long de l'arc (0 -> 1), v = 0 bord extérieur -> 1 bord intérieur.
Sortie : meshes/SM_SlashCrescent.obj (axes Unreal X avant, Y droite, Z haut, en cm ; vérifier les bornes après import)."""
import pathlib, math, sys
WK = float(sys.argv[1]) if len(sys.argv) > 1 else 0.20      # largeur max (fraction de R) ; v2 : 0.34
NAME = sys.argv[2] if len(sys.argv) > 2 else "SM_SlashCrescent"
OUT = pathlib.Path(__file__).resolve().parent.parent / "meshes"
OUT.mkdir(exist_ok=True)
N, NV = 48, 4
def P(p):
    return (0.35 * math.cos(p) * 100, math.sin(p) * 100, (-0.45 * math.sin(p) + 0.42 * math.cos(p) - 0.25) * 100)
vs, uvs, fs = [], [], []
for i in range(N + 1):
    u = i / N
    p = -1.31 + 2.62 * u
    a, b = P(p - 0.01), P(p + 0.01)
    ty, tz = b[1] - a[1], b[2] - a[2]
    l = math.hypot(ty, tz); ty, tz = ty / l, tz / l
    ny, nz = -tz, ty                       # normale dans le plan de l'écran (vers l'extérieur du croissant)
    if nz < 0: ny, nz = -ny, -nz
    w = (WK * (1 - (2 * u - 1) ** 2) ** 0.7 + 0.015) * 100
    c = P(p)
    for j in range(NV + 1):
        v = j / NV
        off = (0.5 - v) * w                 # v = 0 : bord extérieur (haut), v = 1 : bord intérieur
        vs.append((c[0], c[1] + ny * off, c[2] + nz * off)); uvs.append((u, v))
for i in range(N):
    for j in range(NV):
        a = i * (NV + 1) + j + 1; b = a + 1; c = a + NV + 1; d = c + 1
        fs.append((a, c, d)); fs.append((a, d, b))
with open(OUT / (NAME + ".obj"), "w") as f:
    f.write("# SM_SlashCrescent, genere par scripts/swoosh_obj.py\n")
    for x, y, z in vs: f.write("v %.3f %.3f %.3f\n" % (x, y, z))
    for u, v in uvs: f.write("vt %.4f %.4f\n" % (u, 1 - v))
    f.write("vn 1 0 0\n")
    for a, b, c in fs: f.write("f %d/%d/1 %d/%d/1 %d/%d/1\n" % (a, a, b, b, c, c))
print("ok", len(vs), "sommets", len(fs), "triangles")
