"""NS_C_PoisonSkull : simulation 2D Stable Fluids hors ligne (Python), cuite en flipbook 8x8.
Densite initiale = masque de crane (ComfyUI/Flux, image 1). Deux scalaires advectes :
  R = densite de fumee (opacite), G = "teinture" verte (contours du crane : orbites, nez, dents, bord).
Le crane reste lisible au debut (turbulence faible), puis se deforme, grossit et s'evapore.
Sortie : textures/poison/T_PoisonSkull_8x8_v2.png (v1 : teinture verte aussi a l interieur, 0.12 * densite) (1024 x 1024, cellules 128 px) + apercu GIF.
Usage : python poison_fluide.py [masque.png]"""
import sys, pathlib
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter, binary_erosion

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "textures" / "poison"
MASK = sys.argv[1] if len(sys.argv) > 1 else "C:/Users/pbdan/Claude_Files/Claude_Projects/Claude_ComfyUI/Output_IMG/20261203-143000-poison-skull-mask_01.png"
N = 128            # grille de simulation = taille d'une cellule
FRAMES = 64
SUB = 3            # pas de simulation par image
rng = np.random.default_rng(7)

# --- masque -> densite initiale
m = np.asarray(Image.open(MASK).convert("L"), dtype=np.float32) / 255.0
ys, xs = np.where(m > 0.5)
m = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
H = 74                                     # hauteur du crane dans la cellule (px)
W = int(round(H * m.shape[1] / m.shape[0]))
sk = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS), dtype=np.float32) / 255.0
d = np.zeros((N, N), np.float32)
y0, x0 = 30, (N - W) // 2                  # un peu bas : la fumee monte dans la cellule
d[y0:y0 + H, x0:x0 + W] = sk
solid = d > 0.5
rim = solid & ~binary_erosion(solid, iterations=2)
g = gaussian_filter(rim.astype(np.float32), 0.7) * 1.8
g = np.clip(g, 0, 1)
d = gaussian_filter(d, 0.6)

yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)
cy, cx = y0 + H * 0.5, N * 0.5

def adv(f, u, v, dt):
    return map_coordinates(f, [yy - dt * v, xx - dt * u], order=1, mode="constant", cval=0.0)

def project(u, v, it=40):
    div = 0.5 * (np.roll(u, -1, 1) - np.roll(u, 1, 1) + np.roll(v, -1, 0) - np.roll(v, 1, 0))
    p = np.zeros_like(u)
    for _ in range(it):
        p = (np.roll(p, 1, 0) + np.roll(p, -1, 0) + np.roll(p, 1, 1) + np.roll(p, -1, 1) - div) * 0.25
    u = u - 0.5 * (np.roll(p, -1, 1) - np.roll(p, 1, 1))
    v = v - 0.5 * (np.roll(p, -1, 0) - np.roll(p, 1, 0))
    return u, v

def noise_field(seed, sigma):
    r = np.random.default_rng(seed)
    a = gaussian_filter(r.standard_normal((N, N)).astype(np.float32), sigma)
    return a / (np.abs(a).max() + 1e-6)

# champ de turbulence a moyenne nulle (fonction de courant -> sans divergence)
psi1, psi2 = noise_field(11, 6.0), noise_field(23, 3.0)
def curl(psi):
    return (np.roll(psi, -1, 0) - np.roll(psi, 1, 0)) * 0.5, -(np.roll(psi, -1, 1) - np.roll(psi, 1, 1)) * 0.5

u = np.zeros((N, N), np.float32); v = np.zeros((N, N), np.float32)
frames = []
total = FRAMES * SUB
for k in range(total):
    t = k / total
    dt = 1.0
    # turbulence : faible pendant 40 % du temps (crane lisible), puis monte
    amp = 0.6 + 9.0 * np.clip((t - 0.30) / 0.5, 0, 1) ** 1.5
    tu1, tv1 = curl(psi1); tu2, tv2 = curl(psi2)
    ph = 2 * np.pi * t
    u += 0.06 * amp * (tu1 * np.cos(ph) + tu2 * np.sin(1.7 * ph))
    v += 0.06 * amp * (tv1 * np.cos(ph) + tv2 * np.sin(1.7 * ph))
    # flottabilite relative (le haut du crane se gonfle), expansion radiale lente
    v -= 0.010 * (d - d.mean())
    grow = 0.0035 + 0.006 * t
    u += grow * (xx - cx) * d * 0.05
    v += grow * (yy - cy) * d * 0.05
    u, v = project(u, v)
    u -= u.mean(); v -= v.mean()
    u = gaussian_filter(adv(u, u, v, dt), 0.5) * 0.985
    v = gaussian_filter(adv(v, u, v, dt), 0.5) * 0.985
    d = adv(d, u, v, dt); g = adv(g, u, v, dt)
    # evaporation : lente puis forte en fin de vie
    ev = 0.002 + 0.03 * np.clip((t - 0.55) / 0.45, 0, 1) ** 2
    d *= (1 - ev); g *= (1 - ev * 1.2)
    d = gaussian_filter(d, 0.15 + 0.5 * t); g = gaussian_filter(g, 0.1 + 0.4 * t)
    if k % SUB == SUB - 1:
        frames.append((d.copy(), g.copy()))

# fenetre de bord (aucun pixel sur le bord de la cellule)
win = np.clip(np.minimum.reduce([xx, yy, N - 1 - xx, N - 1 - yy]) / 8.0, 0, 1)
atlas = np.zeros((N * 8, N * 8, 3), np.uint8)
prev = []
for i, (dd, gg) in enumerate(frames):
    r = np.clip(dd * win, 0, 1); gch = np.clip(gg * win, 0, 1)
    a, b = divmod(i, 8)
    atlas[a * N:(a + 1) * N, b * N:(b + 1) * N, 0] = (r * 255).astype(np.uint8)
    atlas[a * N:(a + 1) * N, b * N:(b + 1) * N, 1] = (gch * 255).astype(np.uint8)
    # apercu : fond gris, fumee noire, contours verts
    bg = np.full((N, N, 3), 0.55, np.float32)
    col = np.stack([0.02 + 0.3 * gch, 0.04 + 1.0 * gch, 0.02 + 0.2 * gch], -1)
    al = np.clip(r * 1.2, 0, 1)[..., None]
    prev.append(Image.fromarray(((bg * (1 - al) + col * al) * 255).clip(0, 255).astype(np.uint8)).resize((256, 256)))
OUT.mkdir(parents=True, exist_ok=True)
Image.fromarray(atlas).save(OUT / "T_PoisonSkull_8x8_v2.png")
prev[0].save(OUT / "apercu_sim.gif", save_all=True, append_images=prev[1:], duration=60, loop=0)
sheet = Image.new("RGB", (256 * 8, 256), (0, 0, 0))
for j, i in enumerate(range(0, 64, 8)):
    sheet.paste(prev[i], (j * 256, 0))
sheet.save(OUT / "apercu_sim.png")
print("ok", OUT / "T_PoisonSkull_8x8_v2.png")

# --- Atlas "fumee seule" pour les couches FumeeVerte / FumeeNoire : images 40 a 63 de la sim,
# etirees sur 64 cellules (lecture lineaire sur la vie de la particule : la fumee se tord puis s'evapore).
smoke = np.zeros((N * 8, N * 8, 3), np.uint8)
for i in range(64):
    dd, gg = frames[min(63, 40 + int(i * 24 / 64))]
    a, b = divmod(i, 8)
    fade = np.clip(i / 4.0, 0, 1)          # entree douce
    smoke[a * N:(a + 1) * N, b * N:(b + 1) * N, 0] = (np.clip(dd * win * fade * 1.3, 0, 1) * 255).astype(np.uint8)
    smoke[a * N:(a + 1) * N, b * N:(b + 1) * N, 1] = (np.clip(gg * win * 1.3, 0, 1) * 255).astype(np.uint8)
Image.fromarray(smoke).save(OUT / "T_PoisonSmoke_8x8.png")
print("ok", OUT / "T_PoisonSmoke_8x8.png")
