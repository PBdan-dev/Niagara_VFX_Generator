"""NS_C_FireSlash, niveau 3 : tête de dragon en feu stylisé, cuite en flipbook 8x8 (cellules 256 px, atlas 2048²).
Même convention que T_FireStylized de la bibliothèque : R = masque à 3 niveaux (0,4 bord / 0,7 milieu / 1 cœur), A = opacité.
Source : masque ComfyUI/Flux 20261203-193500-dragon-head-mask_01 (tête de profil, gueule ouverte, vers la droite).
Chronologie sur la vie de la particule (64 images) :
  0-14  la tête se forme à partir de langues de flamme ; 14-44 elle tient et flambe ; 44-63 elle brûle vers le haut et disparaît.
Sortie : textures/feu/T_DragonHead_8x8.png + apercu_dragon.png / .gif
Usage : python dragon_flipbook.py [masque.png]"""
import sys, pathlib
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, distance_transform_edt, map_coordinates

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "textures" / "feu"
MASK = sys.argv[1] if len(sys.argv) > 1 else "C:/Users/pbdan/Claude_Files/Claude_Projects/Claude_ComfyUI/Output_IMG/20261203-193500-dragon-head-mask_01.png"
N, FR = 256, 64

m = np.asarray(Image.open(MASK).convert("L"), dtype=np.float32) / 255.0
ys, xs = np.where(m > 0.5)
m = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
S = 196
sc = S / max(m.shape)
H, W = int(m.shape[0] * sc), int(m.shape[1] * sc)
sk = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS), np.float32) / 255.0
base = np.zeros((N, N), np.float32)
y0, x0 = N - H - 14, (N - W) // 2          # bas de cellule : les flammes montent au-dessus
base[y0:y0 + H, x0:x0 + W] = sk
solid = base > 0.5
D = distance_transform_edt(solid).astype(np.float32)
Dn = np.clip(D / 14.0, 0, 1)               # 0 au bord, 1 à 14 px à l'intérieur
F0 = gaussian_filter(solid.astype(np.float32), 1.2)   # champ doux, 0,5 au bord

yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)
rng = np.random.default_rng(5)
def noise(sig, seed):
    a = gaussian_filter(np.random.default_rng(seed).standard_normal((N * 2, N)).astype(np.float32), sig, mode="wrap")
    a -= a.min(); return a / a.max()
n1, n2 = noise(6, 1), noise(2.5, 2)

def smooth(a, b, t):
    t = np.clip((t - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

frames = []
for f in range(FR):
    t = f / (FR - 1)
    form = smooth(0.0, 0.22, t)            # formation
    burn = smooth(0.68, 1.0, t)            # combustion finale
    # bruit qui défile vers le haut (les flammes montent)
    off = f * 3.0
    nA = map_coordinates(n1, [(yy + off) % (2 * N), xx], order=1)
    nB = map_coordinates(n2, [(yy + off * 1.7) % (2 * N), xx], order=1)
    nz = 0.65 * nA + 0.35 * nB
    # langues de flamme : le champ est étiré vers le haut (max sur un décalage vertical)
    L = int(10 + 26 * (1 - form) + 40 * burn)
    up = F0.copy()
    for k in range(1, L, 2):
        sh = np.zeros_like(F0); sh[:-k] = F0[k:]
        up = np.maximum(up, sh * (1 - k / L) ** 1.3)
    flame = up * (0.55 + 0.9 * (nz - 0.35))
    # la tête : visible au milieu, mangée par le bas à la fin
    eat = smooth(0.0, 1.0, (yy - (N - burn * N * 1.3)) / 40.0) if burn > 0 else 0.0
    head = F0 * form * (1 - burn) * (1 - 0.0 * eat) + 0.25 * (nz - 0.5) * (1 - Dn)
    field = np.maximum(head, flame * (0.35 + 0.65 * form) * (1 - 0.5 * burn))
    field *= (1 - 0.9 * burn * smooth(0.2, 0.9, nz))
    alpha = smooth(0.42, 0.52, field)
    core = Dn * form * (1 - burn)
    lvl = np.where(core > 0.55, 1.0, np.where((core > 0.2) | (field > 0.75), 0.7, 0.4))
    # orbite et gueule (trous du masque) restent vides ; bord de cellule à 0
    win = np.clip(np.minimum.reduce([xx, yy, N - 1 - xx, N - 1 - yy]) / 6.0, 0, 1)
    alpha *= win
    frames.append((lvl * (alpha > 0.02), alpha))

atlas = np.zeros((N * 8, N * 8, 4), np.uint8)
prev = []
for i, (r, a) in enumerate(frames):
    by, bx = divmod(i, 8)
    cell = atlas[by * N:(by + 1) * N, bx * N:(bx + 1) * N]
    cell[..., 0] = cell[..., 1] = cell[..., 2] = (np.clip(r, 0, 1) * 255).astype(np.uint8)
    cell[..., 3] = (np.clip(a, 0, 1) * 255).astype(np.uint8)
    # aperçu : gradient bord rouge / milieu orange / cœur jaune pâle, sur fond gris foncé
    col = np.where(r[..., None] > 0.85, [1.0, 0.92, 0.55], np.where(r[..., None] > 0.55, [1.0, 0.45, 0.02], [0.9, 0.12, 0.0]))
    bg = np.full((N, N, 3), 0.18)
    im = bg * (1 - a[..., None]) + col * a[..., None]
    prev.append(Image.fromarray((im * 255).astype(np.uint8)))
OUT.mkdir(parents=True, exist_ok=True)
Image.fromarray(atlas).save(OUT / "T_DragonHead_8x8.png")
prev[0].save(OUT / "apercu_dragon.gif", save_all=True, append_images=prev[1:], duration=50, loop=0)
sheet = Image.new("RGB", (192 * 8, 192), (0, 0, 0))
for j, i in enumerate(range(0, 64, 8)):
    sheet.paste(prev[i + 4 if i + 4 < 64 else i].resize((192, 192)), (j * 192, 0))
sheet.save(OUT / "apercu_dragon.png")
print("ok", OUT / "T_DragonHead_8x8.png")
