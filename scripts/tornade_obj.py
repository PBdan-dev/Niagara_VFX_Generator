"""Exercice 02, SandTornado : meshes en pur Python -> .obj (axes Unreal X avant, Y droite, Z haut, cm).
1) SM_TornadoFunnel : entonnoir de révolution, hauteur 100, rayon 12 en bas -> 55 en haut (profil en puissance 1,6),
   légère courbure (le haut dérive de +6 en X), ouvert aux deux bouts. 64 segments x 32 anneaux.
   UV : u = angle / 2pi x 2 + 0,6 v (2 répétitions sur le tour, stries en spirale), v = 0 en bas -> 1 en haut. Normales sortantes (pour le Fresnel).
2) SM_Rock_A, SM_Rock_B : cailloux bas-poly (icosphère subdivisée 1 fois, sommets décalés au hasard, aplatie), rayon ~50.
Usage : python tornade_obj.py"""
import math, pathlib, random
OUT = pathlib.Path(__file__).resolve().parent.parent / "meshes"
OUT.mkdir(exist_ok=True)

def write(name, vs, ns, uvs, fs):
    with open(OUT / (name + ".obj"), "w") as f:
        f.write("# %s, genere par scripts/tornade_obj.py\n" % name)
        for x, y, z in vs: f.write("v %.3f %.3f %.3f\n" % (x, y, z))
        for u, v in uvs: f.write("vt %.4f %.4f\n" % (u, 1 - v))
        for x, y, z in ns: f.write("vn %.4f %.4f %.4f\n" % (x, y, z))
        for a, b, c in fs: f.write("f %d/%d/%d %d/%d/%d %d/%d/%d\n" % (a, a, a, b, b, b, c, c, c))
    print(name, len(vs), "sommets", len(fs), "triangles")

def funnel():
    NA, NR, H = 64, 32, 100.0
    def rad(t): return 12 + 43 * t ** 1.6
    vs, ns, uvs, fs = [], [], [], []
    for j in range(NR + 1):
        t = j / NR
        z = H * t; r = rad(t); cx = 6 * t * t
        dr = (rad(min(t + 0.01, 1)) - rad(max(t - 0.01, 0))) / (0.02 * H)   # pente dr/dz
        for i in range(NA + 1):
            a = 2 * math.pi * i / NA
            c, s = math.cos(a), math.sin(a)
            vs.append((cx + r * c, r * s, z))
            nx, ny, nz = c, s, -dr
            l = math.sqrt(nx * nx + ny * ny + nz * nz)
            ns.append((nx / l, ny / l, nz / l))
            uvs.append((2.0 * i / NA + 0.6 * t, t))   # décalage en spirale des stries
    for j in range(NR):
        for i in range(NA):
            a = j * (NA + 1) + i + 1; b = a + 1; c = a + NA + 1; d = c + 1
            fs.append((a, b, d)); fs.append((a, d, c))
    write("SM_TornadoFunnel", vs, ns, uvs, fs)

def rock(name, seed):
    rnd = random.Random(seed)
    t = (1 + 5 ** 0.5) / 2
    V = [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]
    F = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8),
         (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    V = [tuple(c / math.sqrt(sum(k * k for k in v)) for c in v) for v in V]
    mid = {}
    def m(a, b):
        k = (min(a, b), max(a, b))
        if k not in mid:
            p = [(V[a][i] + V[b][i]) / 2 for i in range(3)]; l = math.sqrt(sum(c * c for c in p))
            V.append(tuple(c / l for c in p)); mid[k] = len(V) - 1
        return mid[k]
    F2 = []
    for a, b, c in F:
        ab, bc, ca = m(a, b), m(b, c), m(c, a)
        F2 += [(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)]
    sx, sy, sz = rnd.uniform(0.9, 1.2), rnd.uniform(0.7, 1.0), rnd.uniform(0.5, 0.75)
    P = []
    for v in V:
        k = rnd.uniform(0.78, 1.12)
        P.append((v[0] * 50 * k * sx, v[1] * 50 * k * sy, v[2] * 50 * k * sz))
    # facettes à plat : sommets dupliqués par triangle, normale de face
    vs, ns, uvs, fs = [], [], [], []
    for a, b, c in F2:
        A, B, C = P[a], P[b], P[c]
        u = [B[i] - A[i] for i in range(3)]; w = [C[i] - A[i] for i in range(3)]
        n = (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])
        cen = [(A[i] + B[i] + C[i]) / 3 for i in range(3)]
        if sum(n[i] * cen[i] for i in range(3)) < 0: B, C = C, B; n = tuple(-x for x in n)
        l = math.sqrt(sum(x * x for x in n)) or 1
        for p in (A, B, C):
            vs.append(p); ns.append(tuple(x / l for x in n)); uvs.append((0.5 + p[0] / 120, 0.5 + p[1] / 120))
        k = len(vs); fs.append((k - 2, k - 1, k))
    write(name, vs, ns, uvs, fs)

funnel()
rock("SM_Rock_A", 5)
rock("SM_Rock_B", 9)
