"""FireSlash v3 : formes cel-shadées pour M_VFXC_FireToonSprite (convention : R = niveau, A = silhouette).
Trois atlas 4 x 4 (1024², cases de 256) générés en pur Python :
  T_ShardToon_4x4  : éclats / crocs pointus vers le haut (pour l'alignement sur la vitesse)
  T_TongueToon_4x4 : grandes langues de flamme irrégulières, base en bas (pivot bas)
  T_SmokeToon_4x4  : bouffées de fumée (union de disques), éclairées par le haut
Niveaux par distance au bord (bandes concentriques) : 0,15 liseré, 0,45, 0,75, 1 cœur.
Sortie : textures/feu/ + apercu_formes_toon.png
Usage : python toon_formes_textures.py"""
import math, pathlib
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, gaussian_filter

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "textures" / "feu"
OUT.mkdir(parents=True, exist_ok=True)
C = 256
SS = 2  # suréchantillonnage du dessin

def poly_mask(pts):
    im = Image.new("L", (C * SS, C * SS), 0)
    ImageDraw.Draw(im).polygon([(x * C * SS, y * C * SS) for x, y in pts], fill=255)
    return im

def levels(mask, light=None, bands=(0.10, 0.30, 0.55)):
    m = mask > 0.5
    d = distance_transform_edt(m)
    d = d / max(d.max(), 1e-6)
    if light is not None:
        d = np.clip(d + light, 0, 1) * m
    lvl = np.where(d > bands[2], 1.0, np.where(d > bands[1], 0.75, np.where(d > bands[0], 0.45, 0.15)))
    return np.where(m, lvl, 0.0)

def finish(mask_img):
    a = np.asarray(mask_img.resize((C, C), Image.LANCZOS), np.float32) / 255.0
    return a

def shard(rng):
    # croc : base large en bas, pointe en haut, légèrement courbe, 2-4 entailles sur les bords
    w = rng.uniform(0.22, 0.36); bend = rng.uniform(-0.12, 0.12); y0, y1 = 0.95, 0.04
    n = 14; left, right = [], []
    for i in range(n + 1):
        t = i / n
        y = y0 + (y1 - y0) * t
        cx = 0.5 + bend * t * t
        hw = w * (1 - t) ** 0.9 + 0.004
        nl = rng.uniform(-0.05, 0.02) if 0.1 < t < 0.85 and rng.random() < 0.35 else 0
        nr = rng.uniform(-0.05, 0.02) if 0.1 < t < 0.85 and rng.random() < 0.35 else 0
        left.append((cx - hw - nl * (1 - t), y)); right.append((cx + hw + nr * (1 - t), y))
    return poly_mask(left + right[::-1])

def tongue(rng):
    # langue : base en bas, tige ondulée, 1 à 2 langues secondaires
    im = Image.new("L", (C * SS, C * SS), 0); dr = ImageDraw.Draw(im)
    def one(xb, yb, h, w, ph, k, lean):
        n = 24; left, right = [], []
        for i in range(n + 1):
            t = i / n
            y = yb - h * t
            cx = xb + 0.06 * math.sin(ph + t * k) * t + lean * t * t
            hw = w * (1 - t) ** 0.75 * (0.75 + 0.25 * math.cos(t * 9 + ph)) + 0.003
            left.append((cx - hw, y)); right.append((cx + hw, y))
        dr.polygon([(x * C * SS, y * C * SS) for x, y in left + right[::-1]], fill=255)
    one(0.5, 0.98, rng.uniform(0.78, 0.93), rng.uniform(0.17, 0.23), rng.uniform(0, 6), rng.uniform(4, 7), rng.uniform(-0.1, 0.1))
    for _ in range(rng.integers(1, 3)):
        s = rng.choice([-1, 1])
        one(0.5 + s * rng.uniform(0.08, 0.16), 0.98 - rng.uniform(0.15, 0.35), rng.uniform(0.3, 0.5), rng.uniform(0.06, 0.1), rng.uniform(0, 6), 5, s * rng.uniform(0.05, 0.15))
    return im

def smoke(rng):
    im = Image.new("L", (C * SS, C * SS), 0); dr = ImageDraw.Draw(im)
    for _ in range(rng.integers(4, 7)):
        r = rng.uniform(0.14, 0.24); x = rng.uniform(0.3, 0.7); y = rng.uniform(0.35, 0.68)
        dr.ellipse([(x - r) * C * SS, (y - r) * C * SS, (x + r) * C * SS, (y + r) * C * SS], fill=255)
    return im

def atlas(name, gen, seed, light=False):
    rng = np.random.default_rng(seed)
    R = np.zeros((1024, 1024), np.float32); A = np.zeros((1024, 1024), np.float32)
    for k in range(16):
        a = finish(gen(rng))
        li = None
        if light:  # éclairage par le haut : le haut des bouffées plus clair
            yy = np.linspace(-1, 1, C)[:, None] * np.ones((1, C))
            li = -0.35 * yy
        lv = levels(a, li)
        lv = np.where(a > 0.5, lv, np.where(a > 0.05, 0.15, 0.0))
        r0, c0 = (k // 4) * C, (k % 4) * C
        R[r0:r0 + C, c0:c0 + C] = lv; A[r0:r0 + C, c0:c0 + C] = a
    L = Image.fromarray((R * 255).astype(np.uint8)); Al = Image.fromarray((A * 255).astype(np.uint8))
    Image.merge("RGBA", (L, L, L, Al)).save(OUT / (name + ".png"))
    # aperçu : rampe du matériau
    f = A * (0.25 + 0.75 * R)
    cols = np.array([(0.10, 0.008, 0.0), (0.55, 0.03, 0.005), (1.0, 0.30, 0.02), (1.0, 0.72, 0.12), (1.0, 0.96, 0.72)])
    if light:
        cols = cols * 0 + np.array([[0.02], [0.05], [0.09], [0.14], [0.2]])
    c = cols[np.digitize(f, [0.16, 0.45, 0.68, 0.9])]
    prev = np.where((f > 0.06)[..., None], c, 0.35)
    return Image.fromarray((np.clip(prev, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8)).resize((384, 384))

p1 = atlas("T_ShardToon_4x4", shard, 11)
p2 = atlas("T_TongueToon_4x4", tongue, 23)
p3 = atlas("T_SmokeToon_4x4", smoke, 37, light=True)
s = Image.new("RGB", (1152, 384)); s.paste(p1, (0, 0)); s.paste(p2, (384, 0)); s.paste(p3, (768, 0))
s.save(OUT / "apercu_formes_toon.png")
print("ok")
