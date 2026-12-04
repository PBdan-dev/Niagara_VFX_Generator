"""Feu v4A : texture procedurale de langues de flamme, flipbook boucle 4 x 4 (16 images, cellules 256 px).

Usage : python feu_langues.py <sortie.png> [graine=1]
- Forme : goutte etiree (large en bas, pointe en haut), deformee par un bruit de valeur a plusieurs octaves
  qui defile vers le haut ; le temps parcourt un cercle dans l'espace du bruit : l'image 15 enchaine sur la 0.
- Gris (RGB = A = masque) : la couleur vient de la particule (materiau M_VFXC_FlipbookAdditif).
Ecrit aussi <sortie>_apercu.png. N'ecrase jamais.
"""
import sys, pathlib
import numpy as np
from PIL import Image

S = 256


def bruit3(x, y, z, rng_tab):
    # bruit de valeur 3D lisse (interpolation cubique d'Hermite) sur une table aleatoire 64^3 periodique
    n = rng_tab.shape[0]
    xi, yi, zi = np.floor(x).astype(int), np.floor(y).astype(int), np.floor(z).astype(int)
    fx, fy, fz = x - xi, y - yi, z - zi
    ux, uy, uz = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy), fz * fz * (3 - 2 * fz)
    def g(a, b, c): return rng_tab[(xi + a) % n, (yi + b) % n, (zi + c) % n]
    l = lambda a, b, t: a + (b - a) * t
    return l(l(l(g(0, 0, 0), g(1, 0, 0), ux), l(g(0, 1, 0), g(1, 1, 0), ux), uy),
             l(l(g(0, 0, 1), g(1, 0, 1), ux), l(g(0, 1, 1), g(1, 1, 1), ux), uy), uz)


def fbm(x, y, z, tab, oct=4):
    s, a, f = 0.0, 0.5, 1.0
    for _ in range(oct):
        s = s + a * bruit3(x * f, y * f, z * f, tab)
        a *= 0.5; f *= 2.0
    return s


def main():
    out = pathlib.Path(sys.argv[1])
    if out.exists(): raise SystemExit("Existe deja : %s" % out)
    graine = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    tab = np.random.default_rng(graine).random((64, 64, 64)).astype(np.float32)
    ys, xs = np.mgrid[0:S, 0:S].astype(np.float32)
    u = (xs - S / 2) / (S / 2)          # -1..1
    v = 1.0 - ys / S                    # 0 en bas, 1 en haut
    atlas = np.zeros((4 * S, 4 * S), np.float32)
    for i in range(16):
        ang = 2 * np.pi * i / 16
        cz, sz = 3.0 * np.cos(ang), 3.0 * np.sin(ang)
        # defilement vers le haut : le bruit est echantillonne plus bas quand le temps avance (cercle -> boucle)
        nx = fbm(u * 2.2 + 10 + cz, v * 3.0 - 0.0 + sz, 5.0 + cz * 0.5, tab)
        ny = fbm(u * 2.2 + 30 + sz, v * 3.0 + 7.0 + cz, 9.0 + sz * 0.5, tab)
        # deformation laterale qui croit avec la hauteur (pointe qui ondule, pied stable)
        du = (nx - 0.5) * 0.9 * (0.15 + v ** 1.3)
        dv = (ny - 0.5) * 0.25 * v
        uu, vv = u + du, v + dv
        # goutte : demi-largeur max 0.42 vers v = 0.15, pointe a v = 0.97 (essai 2 : plus fine)
        larg = 0.42 * np.clip(vv / 0.15, 0, 1) ** 0.5 * np.clip((0.97 - vv) / 0.82, 0, 1) ** 1.2
        d = np.abs(uu) / np.maximum(larg, 1e-3)
        m = np.clip(1.0 - d, 0, 1) ** 0.8
        m *= np.clip(vv / 0.06, 0, 1)                       # pied adouci
        det = fbm(u * 6 + cz, v * 7 - sz, 2.0 + sz, tab, 3)  # detail interne : coeur plus clair, bords dechires
        m = np.clip(m * (0.65 + 0.7 * det) - 0.08, 0, 1) ** 1.1
        m[:3, :] = m[-3:, :] = 0; m[:, :3] = m[:, -3:] = 0
        atlas[(i // 4) * S:(i // 4 + 1) * S, (i % 4) * S:(i % 4 + 1) * S] = m
    g = (np.clip(atlas, 0, 1) * 255).astype(np.uint8)
    Image.fromarray(np.dstack([g, g, g, g]), 'RGBA').save(out, optimize=True)
    Image.fromarray(g).resize((512, 512), Image.LANCZOS).save(out.with_name(out.stem + '_apercu.png'))
    print('->', out, out.stat().st_size // 1024, 'Ko')


main()
