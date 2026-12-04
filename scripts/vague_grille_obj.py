"""Vague v2 (variante 2, surface continue) : plan quadrillé 64 x 32 en pur Python -> meshes/SM_WaveGrid.obj.
Plan plat z = 0, X = sens de déplacement de la vague (-350 -> +350 cm), Y = largeur (-500 -> +500 cm).
UV : u = avancée en X (0 arrière -> 1 avant), v = position en largeur (0 -> 1).
La forme (naissance, montée, enroulement, effondrement) est faite dans le matériau par World Position Offset,
pilotée par le paramètre dynamique Niagara (R = phase 0 -> 1, G = hauteur en cm, B = opacité)."""
import pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "meshes"
OUT.mkdir(exist_ok=True)
NX, NY, LX, LY = 64, 32, 700.0, 1000.0
vs, uvs, fs = [], [], []
for j in range(NY + 1):
    v = j / NY
    for i in range(NX + 1):
        u = i / NX
        vs.append(((u - 0.5) * LX, (v - 0.5) * LY, 0.0)); uvs.append((u, v))
for j in range(NY):
    for i in range(NX):
        a = j * (NX + 1) + i + 1; b = a + 1; c = a + NX + 1; d = c + 1
        fs.append((a, b, d)); fs.append((a, d, c))
with open(OUT / "SM_WaveGrid.obj", "w") as f:
    f.write("# SM_WaveGrid, genere par scripts/vague_grille_obj.py\n")
    for x, y, z in vs: f.write("v %.3f %.3f %.3f\n" % (x, y, z))
    for u, v in uvs: f.write("vt %.5f %.5f\n" % (u, 1 - v))
    f.write("vn 0 0 1\n")
    for a, b, c in fs: f.write("f %d/%d/1 %d/%d/1 %d/%d/1\n" % (a, a, b, b, c, c))
print("ok", len(vs), "sommets", len(fs), "triangles")
