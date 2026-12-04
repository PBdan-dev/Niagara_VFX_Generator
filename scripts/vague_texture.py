"""NS_C_WaterWave : texture d'eau stylisee tuilable (512 x 512), lue par M_VFXC_Panner (opacite = R, couleur = RGB x couleur de particule).
Fond clair (0,7-0,85) + stries etirees dans le sens U (sens du ruban) + taches d'ecume blanches.
Sortie : textures/vague/T_WaveWater.png"""
import pathlib
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

OUT = pathlib.Path(__file__).resolve().parent.parent / "textures" / "vague"
N = 512
rng = np.random.default_rng(3)

def tile_noise(sx, sy, seed):
    r = np.random.default_rng(seed).standard_normal((N, N)).astype(np.float32)
    a = gaussian_filter(r, (sy, sx), mode="wrap")
    a -= a.min(); return a / a.max()

base = 0.72 + 0.13 * tile_noise(18, 18, 1)
streak = tile_noise(40, 3, 2)                       # stries allongees le long de U (axe x de l'image)
streak = np.clip((streak - 0.55) / 0.2, 0, 1) ** 1.5
foam = tile_noise(10, 6, 3)
foam = np.clip((foam - 0.66) / 0.08, 0, 1)
v = np.clip(base + 0.18 * streak + 0.5 * foam, 0, 1)
img = (np.stack([v, v, v], -1) * 255).astype(np.uint8)
OUT.mkdir(parents=True, exist_ok=True)
Image.fromarray(img).save(OUT / "T_WaveWater.png")
Image.fromarray(np.tile(img, (2, 2, 1))).resize((512, 512)).save(OUT / "apercu_tuile.png")
print("ok", OUT / "T_WaveWater.png")
