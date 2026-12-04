"""Exercice 02, SandTornado v2 : texture de sable procédurale, raccordable dans les deux sens (512 x 512).
R = grain fin (bruit pixel adouci + bruit moyen), G = stries courtes cassées (tirets le long de U = autour de l'entonnoir,
légère pente), B = bruit large doux. Sortie : textures/sable/T_SandGrain.png (+ apercu_grain.png en 2 x 2).
Usage : python sable_grain_texture.py"""
import pathlib
import numpy as np
from PIL import Image
OUT = pathlib.Path(__file__).resolve().parent.parent / "textures" / "sable"
OUT.mkdir(parents=True, exist_ok=True)
N = 512
rng = np.random.default_rng(17)

def blur(a, r):
    # flou boîte raccordable (np.roll)
    out = np.zeros_like(a)
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            out += np.roll(np.roll(a, dy, 0), dx, 1)
    return out / (2 * r + 1) ** 2

def value_noise(cells):
    g = rng.random((cells, cells))
    y, x = np.mgrid[0:N, 0:N] / N * cells
    x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
    fx, fy = x - x0, y - y0
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    x1, y1 = (x0 + 1) % cells, (y0 + 1) % cells
    a = g[y0 % cells, x0 % cells] * (1 - fx) + g[y0 % cells, x1] * fx
    b = g[y1, x0 % cells] * (1 - fx) + g[y1, x1] * fx
    return a * (1 - fy) + b * fy

def norm(a):
    return (a - a.min()) / (a.max() - a.min() + 1e-9)

# R : grain
grain = norm(blur(rng.random((N, N)), 1) * 0.6 + value_noise(64) * 0.4)
# G : stries courtes cassées
streak = np.zeros((N, N))
for _ in range(900):
    x, y = rng.integers(0, N, 2)
    length = rng.integers(12, 48); th = rng.integers(1, 3); slope = rng.uniform(-0.25, 0.1)
    val = rng.uniform(0.5, 1.0)
    for i in range(length):
        if rng.random() < 0.12:      # cassures
            continue
        xx = (x + i) % N; yy = int(round(y + slope * i)) % N
        k = 1.0 - abs(i / length - 0.5) * 1.2
        for t in range(th):
            streak[(yy + t) % N, xx] = max(streak[(yy + t) % N, xx], val * k)
streak = norm(blur(streak, 1))
# B : bruit large
big = norm(value_noise(8) * 0.6 + value_noise(16) * 0.4)
img = np.stack([grain, streak, big], -1)
Image.fromarray((img * 255).astype(np.uint8), "RGB").save(OUT / "T_SandGrain.png")
prev = np.tile(img, (2, 2, 1))
Image.fromarray((prev * 255).astype(np.uint8), "RGB").save(OUT / "apercu_grain.png")
print("ok", OUT / "T_SandGrain.png")
