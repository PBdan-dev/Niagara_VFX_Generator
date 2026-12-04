"""Exercice 02, IceSpell : meshes en pur Python -> .obj (axes Unreal X avant, Y droite, Z haut, cm), facettes à plat.
1) SM_IceCrystal_A / _B / _C : prismes de glace irréguliers et pointus, base en z = 0, hauteur ~100, rayon ~18.
   A : prisme à 6 pans seul ; B : 5 pans + une pointe latérale ; C : 7 pans + deux pointes latérales.
   UV : u = angle, v = hauteur / 100 (le matériau éclaircit vers la pointe).
2) SM_IceShard : éclat de glace (bipyramide irrégulière à 4 pans, ~30 cm de long).
3) SM_FrostDisc : plan carré 200 x 200 au sol, UV 0..1 (le masque de givre est calculé dans le matériau).
Usage : python glace_obj.py"""
import math, pathlib, random
OUT = pathlib.Path(__file__).resolve().parent.parent / "meshes"
OUT.mkdir(exist_ok=True)

def write(name, tris):
    """tris : liste de (p0, p1, p2, uv0, uv1, uv2) ; normales de face (facettes à plat), orientées vers l'extérieur par l'appelant."""
    vs, ns, uvs, fs = [], [], [], []
    for p0, p1, p2, t0, t1, t2 in tris:
        u = [p1[i] - p0[i] for i in range(3)]; w = [p2[i] - p0[i] for i in range(3)]
        n = (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])
        l = math.sqrt(sum(x * x for x in n)) or 1
        for p, t in ((p0, t0), (p1, t1), (p2, t2)):
            vs.append(p); ns.append(tuple(x / l for x in n)); uvs.append(t)
        k = len(vs); fs.append((k - 2, k - 1, k))
    with open(OUT / (name + ".obj"), "w") as f:
        f.write("# %s, genere par scripts/glace_obj.py\n" % name)
        for x, y, z in vs: f.write("v %.3f %.3f %.3f\n" % (x, y, z))
        for u, v in uvs: f.write("vt %.4f %.4f\n" % (u, 1 - v))
        for x, y, z in ns: f.write("vn %.4f %.4f %.4f\n" % (x, y, z))
        for a, b, c in fs: f.write("f %d/%d/%d %d/%d/%d %d/%d/%d\n" % (a, a, a, b, b, b, c, c, c))
    print(name, len(fs), "triangles")

def outward(tris, center):
    """Retourne chaque triangle dont la normale pointe vers le centre donné (x, y, z) -> normales sortantes."""
    out = []
    for p0, p1, p2, t0, t1, t2 in tris:
        u = [p1[i] - p0[i] for i in range(3)]; w = [p2[i] - p0[i] for i in range(3)]
        n = (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])
        c = [(p0[i] + p1[i] + p2[i]) / 3 - center[i] for i in range(3)]
        if sum(n[i] * c[i] for i in range(3)) < 0:
            out.append((p0, p2, p1, t0, t2, t1))
        else:
            out.append((p0, p1, p2, t0, t1, t2))
    return out

def spike(rnd, n, r0, h, base=(0, 0, 0), tilt=(0.0, 0.0)):
    """Prisme pointu à n pans : anneau bas, anneau d'épaule (~0,7 h), pointe. tilt = (dx, dy) par unité de hauteur."""
    bx, by, bz = base
    a0 = rnd.uniform(0, 2 * math.pi)
    ang = [a0 + 2 * math.pi * i / n + rnd.uniform(-0.18, 0.18) for i in range(n)]
    rad = [r0 * rnd.uniform(0.75, 1.2) for _ in range(n)]
    hs = h * rnd.uniform(0.62, 0.74)
    def P(i, z, k):
        return (bx + rad[i] * k * math.cos(ang[i]) + tilt[0] * z, by + rad[i] * k * math.sin(ang[i]) + tilt[1] * z, bz + z)
    low = [P(i, 0, 1.0) for i in range(n)]
    sh = [P(i, hs * rnd.uniform(0.93, 1.07), rnd.uniform(0.95, 1.1)) for i in range(n)]
    tip = (bx + tilt[0] * h + rnd.uniform(-0.12, 0.12) * r0, by + tilt[1] * h + rnd.uniform(-0.12, 0.12) * r0, bz + h)
    tris = []
    for i in range(n):
        j = (i + 1) % n
        ui, uj = i / n, (i + 1) / n
        tris.append((low[i], low[j], sh[j], (ui, 0), (uj, 0), (uj, sh[j][2] / 100)))
        tris.append((low[i], sh[j], sh[i], (ui, 0), (uj, sh[j][2] / 100), (ui, sh[i][2] / 100)))
        tris.append((sh[i], sh[j], tip, (ui, sh[i][2] / 100), (uj, sh[j][2] / 100), ((ui + uj) / 2, tip[2] / 100)))
    c0 = (bx, by, bz)
    for i in range(n):
        j = (i + 1) % n
        tris.append((c0, low[j], low[i], (0.5, 0), (0.5, 0), (0.5, 0)))
    return outward(tris, (bx + tilt[0] * h * 0.4, by + tilt[1] * h * 0.4, bz + h * 0.4))

def crystal(name, n, seed, side):
    rnd = random.Random(seed)
    tris = spike(rnd, n, 18, 100)
    for k in range(side):
        a = rnd.uniform(0, 2 * math.pi) + k * math.pi * 0.9
        d = 14
        tris += spike(rnd, 5, 9, rnd.uniform(45, 60), base=(d * math.cos(a), d * math.sin(a), 0),
                      tilt=(0.45 * math.cos(a), 0.45 * math.sin(a)))
    write(name, tris)

def shard():
    rnd = random.Random(21)
    n = 4
    ang = [2 * math.pi * i / n + rnd.uniform(-0.3, 0.3) for i in range(n)]
    mid = [(8 * rnd.uniform(0.7, 1.3) * math.cos(a), 8 * rnd.uniform(0.7, 1.3) * math.sin(a), rnd.uniform(-3, 3)) for a in ang]
    top = (rnd.uniform(-2, 2), rnd.uniform(-2, 2), 18); bot = (rnd.uniform(-2, 2), rnd.uniform(-2, 2), -12)
    tris = []
    for i in range(n):
        j = (i + 1) % n
        tris.append((mid[i], mid[j], top, (0, 0.5), (1, 0.5), (0.5, 1)))
        tris.append((mid[j], mid[i], bot, (1, 0.5), (0, 0.5), (0.5, 0)))
    write("SM_IceShard", outward(tris, (0, 0, 1)))

def disc():
    a, b, c, d = (-100, -100, 0), (100, -100, 0), (100, 100, 0), (-100, 100, 0)
    tris = [(a, b, c, (0, 0), (1, 0), (1, 1)), (a, c, d, (0, 0), (1, 1), (0, 1))]
    write("SM_FrostDisc", outward(tris, (0, 0, -1)))

crystal("SM_IceCrystal_A", 6, 3, 0)
crystal("SM_IceCrystal_B", 5, 7, 1)
crystal("SM_IceCrystal_C", 7, 11, 2)
shard()
disc()
