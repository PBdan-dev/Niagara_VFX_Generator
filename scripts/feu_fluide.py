"""Feu v4B : simulation de fluide 2D (Stable Fluids : advection semi-lagrangienne, projection de pression,
flottabilite thermique, confinement de vorticite, refroidissement), cuite en flipbook BOUCLE 8 x 8.

Usage : python feu_fluide.py <sortie.png> [graine=3] [vort=2.5] [base=0]
- base=1 : pied de flamme adouci (fondu vertical sur le bas et effilement lateral du foyer), sans trait plat.
- Grille 128 x 128 ; foyer en bas (ellipse), injection de chaleur bruitee et variable dans le temps.
- 80 images enregistrees ; les 16 dernieres sont fondues sur les 16 premieres : la boucle 63 -> 0 est continue.
- Rendu : rampe du corps noir (blanc-jaune au coeur, orange, rouge sombre), couleur premultipliee pour un
  materiau ADDITIF (RGB = emission, A = luminance). Atlas 2048 x 2048 (cellules 256 x 256).
Ecrit aussi <sortie>_apercu.png. N'ecrase jamais.
"""
import sys, pathlib, time
import numpy as np
from scipy.ndimage import map_coordinates, gaussian_filter
from PIL import Image

N = 128
def adv(f, u, v, dt):
    ys, xs = np.mgrid[0:N, 0:N].astype(np.float32)
    return map_coordinates(f, [ys - dt * v, xs - dt * u], order=1, mode='nearest')
def d_x(f):
    g = np.pad(f, 1, mode='edge'); return 0.5 * (g[1:-1, 2:] - g[1:-1, :-2])
def d_y(f):
    g = np.pad(f, 1, mode='edge'); return 0.5 * (g[2:, 1:-1] - g[:-2, 1:-1])
def proj(u, v, it=60):
    # parois laterales et sol fermes (Neumann), sommet ouvert (p = 0) : pas de recirculation forcee
    div = d_x(u) + d_y(v)
    p = np.zeros_like(u)
    for _ in range(it):
        g = np.pad(p, 1, mode='edge')
        p = (g[2:, 1:-1] + g[:-2, 1:-1] + g[1:-1, 2:] + g[1:-1, :-2] - div) * 0.25
        p[-1, :] = 0.0
    return u - d_x(p), v - d_y(p)
def simuler(graine, vort):
    rng = np.random.default_rng(graine)
    u = np.zeros((N, N), np.float32); v = np.zeros_like(u); T = np.zeros_like(u)
    ys, xs = np.mgrid[0:N, 0:N]
    foyer = (((xs - N / 2) / 30.0) ** 2 + ((ys - 7) / 4.0) ** 2) < 1.0   # ligne 0 = bas
    dt = 0.6
    frames = []
    bruit = gaussian_filter(rng.standard_normal((400, N)), (3, 4))
    for step in range(170 + 80 * 3):
        k = step % 400
        inj = np.clip(0.75 + 1.8 * bruit[k][None, :], 0, 1.4)
        T = np.where(foyer, np.maximum(T, inj * foyer), T)
        v = v + dt * 0.8 * T                                    # flottabilite
        tb = gaussian_filter(rng.standard_normal((N, N)), 5)
        tb -= tb.mean(axis=1, keepdims=True)                    # turbulence sans derive moyenne
        u = u + dt * 0.3 * tb * T
        u = u + dt * 0.003 * (N / 2 - xs) * T                   # entrainement vers l'axe
        # confinement de vorticite
        w = d_x(v) - d_y(u)
        aw = np.abs(w)
        gx, gy = d_x(aw), d_y(aw)
        nrm = np.sqrt(gx ** 2 + gy ** 2) + 1e-5
        # force de confinement : eps * (N x w), N = grad|w| normalise
        u = u + dt * vort * 0.1 * (gy / nrm) * w
        v = v - dt * vort * 0.1 * (gx / nrm) * w
        u, v = proj(u, v)
        u, v = adv(u, u, v, dt), adv(v, u, v, dt)
        T = adv(T, u, v, dt) * 0.972                            # refroidissement
        u = gaussian_filter(u, 0.6) * 0.995; v = gaussian_filter(v, 0.6) * 0.995   # amortit le damier numerique
        T = np.nan_to_num(np.clip(T, 0, 1.5))
        u[:, :2] = u[:, -2:] = 0; v[:1, :] = np.maximum(v[:1, :], 0)
        if step >= 170 and (step - 170) % 3 == 0:
            frames.append(T.copy())
    return frames
def couleur(T):
    t = np.clip(T, 0, 1.2)
    # rampe corps noir approchee : rouge sombre -> orange -> jaune -> blanc
    r = np.clip(t * 2.2, 0, 1)
    g = np.clip((t - 0.25) * 1.9, 0, 1)
    b = np.clip((t - 0.7) * 2.5, 0, 1)
    I = np.clip(t * 1.5, 0, 1) ** 1.3
    rgb = np.stack([r, g * 0.92, b * 0.8], -1) * I[..., None]
    return rgb
def main():
    out = pathlib.Path(sys.argv[1])
    if out.exists(): raise SystemExit("Existe deja : %s" % out)
    graine = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    vort = float(sys.argv[3]) if len(sys.argv) > 3 else 2.5
    base = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    ys, xs = np.mgrid[0:N, 0:N].astype(np.float32)
    # masque du pied (ligne 0 = bas) : 0 sous le foyer, monte jusqu'a 1 vers la ligne 20, bords du foyer effiles
    fy = np.clip((ys - 2.0) / 18.0, 0, 1) ** 0.8
    fx = np.exp(-((xs - N / 2) / 26.0) ** 2)
    pied = np.clip(fy + (1 - fx) * 0.0, 0, 1) * np.clip(0.35 + 0.65 * fx + fy, 0, 1)
    t0 = time.time(); F = simuler(graine, vort); print("simulation", round(time.time() - t0, 1), "s,", len(F), "images")
    L = []
    for i in range(64):
        f = F[i]
        if i < 16:
            w = i / 16.0
            f = F[i] * w + F[i + 64] * (1 - w)
        if base: f = f * pied
        L.append(f)
    atlas = np.zeros((2048, 2048, 4), np.uint8)
    for i, f in enumerate(L):
        rgb = couleur(np.flipud(f))   # haut de l'image = haut de la flamme
        im = Image.fromarray((rgb * 255).astype(np.uint8)).resize((256, 256), Image.BICUBIC)
        a = np.asarray(im, np.float32)
        lum = a.max(-1)
        a[:2, :] = a[-2:, :] = 0; a[:, :2] = a[:, -2:] = 0
        cell = np.dstack([a, lum]).clip(0, 255).astype(np.uint8)
        cell[:2, :] = cell[-2:, :] = 0; cell[:, :2] = cell[:, -2:] = 0
        atlas[(i // 8) * 256:(i // 8) * 256 + 256, (i % 8) * 256:(i % 8) * 256 + 256] = cell
    Image.fromarray(atlas, 'RGBA').save(out, optimize=True)
    Image.fromarray(atlas[..., :3]).resize((1024, 1024), Image.LANCZOS).save(out.with_name(out.stem + '_apercu.png'))
    print('->', out, out.stat().st_size // 1024, 'Ko')
main()
