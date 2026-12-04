"""Flammes cel en langues pointues (bruit étiré, montant, recourbé vers l'arrière), cuites en atlas.
Même format que T_SlashFlameAtlas : 4096x512 RGB, R/G/B = 3 graines, 32 images 1024x64 en grille 4x8, base en HAUT de chaque case."""
import numpy as np, os
from PIL import Image
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'); os.makedirs(OUT, exist_ok=True)
W, H = 1536, 128
AMP, BIAS, H0 = 0.65, -0.05, 0.55

def snoise(h, w, su, sv, seed):
    r = np.random.default_rng(seed).standard_normal((h, w))
    f = np.exp(-(np.fft.fftfreq(w)[None, :] / su) ** 2 - (np.fft.fftfreq(h)[:, None] / sv) ** 2)
    n = np.real(np.fft.ifft2(np.fft.fft2(r) * f)); return (n - n.mean()) / n.std()

def root_connected(fr, thr=0.22, base=8, soft=3):
    m = fr > thr
    keep = np.zeros_like(m); keep[:base] = m[:base]
    while True:
        k = keep.copy()
        k[1:] |= keep[:-1]; k[:-1] |= keep[1:]
        k |= np.roll(keep, 1, 1) | np.roll(keep, -1, 1)
        k[1:] |= np.roll(keep[:-1], 1, 1) | np.roll(keep[:-1], -1, 1)
        k &= m
        if (k == keep).all(): break
        keep = k
    z = keep.astype(float)
    for _ in range(soft):
        z = np.maximum(z, 0.75 * np.maximum.reduce([np.roll(z, 1, 0), np.roll(z, -1, 0), np.roll(z, 1, 1), np.roll(z, -1, 1)]))
    return fr * z

def toon(seed, nf=32, step=7.0, shear=0.35):
    R = H * 8
    N = 0.7 * snoise(R, W, 0.022, 0.010, seed) + 0.3 * snoise(R, W, 0.06, 0.03, seed + 1)
    hx = snoise(64, W, 0.004, 0.05, seed + 2)
    Y, X = np.mgrid[0:H, 0:W]; y = Y / (H - 1)
    out = []
    for i in range(nf):
        rows = (Y - i * step).astype(int) % R
        cols = (X + (shear * Y).astype(int) + int(i * 3)) % W
        n = N[rows, cols]
        h = np.clip(H0 + 0.22 * hx[(i * 2) % 64][None, :], 0.18, 0.8)
        F = np.clip(1.0 - y / h + AMP * n + BIAS, 0, 1) ** 0.8
        F[:4] = np.maximum(F[:4], 0.5)
        out.append(root_connected(F))
    return np.array(out, np.float32)

atlas = np.zeros((512, 4096, 3), np.uint8)
for c, seed in enumerate((11, 23, 37)):
    S = toon(seed)
    for i in range(32):
        fr = Image.fromarray((np.clip(S[i], 0, 1) * 255).astype(np.uint8)).resize((1024, 64), Image.BILINEAR)
        atlas[(i // 4) * 64:(i // 4 + 1) * 64, (i % 4) * 1024:(i % 4 + 1) * 1024, c] = np.array(fr)
Image.fromarray(atlas).save(os.path.join(OUT, 'T_SlashFlameAtlas_Toon.png'))
print('ok', atlas.shape)
