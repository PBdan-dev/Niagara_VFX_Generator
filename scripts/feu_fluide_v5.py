"""Feu v5B : une seule flamme, pointe entiere. Variante de feu_fluide.py (v4B), qui reste intacte.

Differences avec la v4B :
- domaine 2 fois plus haut que large (96 x 192) : la flamme a la place de monter ;
- foyer etroit et entrainement vers l'axe plus fort : une seule langue principale ;
- refroidissement regle pour que la pointe s'eteigne avant 80 % de la hauteur ;
- controle : la hauteur maximale de la flamme est mesuree sur toutes les images ; si une image touche
  le haut (au-dela de 90 %), le script s'arrete sans rien ecrire.
- atlas 8 x 8 de cellules 128 x 256 (1024 x 2048), boucle de 64 images, 16 dernieres fondues sur les 16 premieres.

Usage : python feu_fluide_v5.py <sortie.png> [graine=3] [vort=2.0] [froid=0.965] [axe=0.006] [rfoy=15] [rprof=10] [chaleur=1] [seuil=0] [gamma=1.3]
(seuil/gamma : coupe les faibles temperatures, donc la trainee rouge au-dessus de la flamme)
Ecrit aussi <sortie>_apercu.png. N'ecrase jamais.
"""
import sys, pathlib, time
import numpy as np
from scipy.ndimage import map_coordinates, gaussian_filter
from PIL import Image

NX, NY = 96, 192
def adv(f, u, v, dt):
    ys, xs = np.mgrid[0:NY, 0:NX].astype(np.float32)
    return map_coordinates(f, [ys - dt * v, xs - dt * u], order=1, mode='nearest')
def d_x(f):
    g = np.pad(f, 1, mode='edge'); return 0.5 * (g[1:-1, 2:] - g[1:-1, :-2])
def d_y(f):
    g = np.pad(f, 1, mode='edge'); return 0.5 * (g[2:, 1:-1] - g[:-2, 1:-1])
def proj(u, v, it=80):
    div = d_x(u) + d_y(v)
    p = np.zeros_like(u)
    for _ in range(it):
        g = np.pad(p, 1, mode='edge')
        p = (g[2:, 1:-1] + g[:-2, 1:-1] + g[1:-1, 2:] + g[1:-1, :-2] - div) * 0.25
        p[-1, :] = 0.0
    return u - d_x(p), v - d_y(p)
def simuler(graine, vort, froid, axe, rfoy=15.0, rprof=10.0, chaleur=1.0):
    rng = np.random.default_rng(graine)
    u = np.zeros((NY, NX), np.float32); v = np.zeros_like(u); T = np.zeros_like(u)
    ys, xs = np.mgrid[0:NY, 0:NX]
    foyer = (((xs - NX / 2) / rfoy) ** 2 + ((ys - 7) / 4.0) ** 2) < 1.0   # ligne 0 = bas
    profil = np.exp(-((xs[0] - NX / 2) / rprof) ** 2)                       # plus chaud au centre
    dt = 0.6
    frames = []
    bruit = gaussian_filter(rng.standard_normal((400, NX)), (3, 4))
    for step in range(200 + 80 * 3):
        k = step % 400
        inj = np.clip(chaleur * (0.7 + 1.4 * bruit[k]) * (0.55 + 0.45 * profil), 0, 1.4)[None, :]
        T = np.where(foyer, np.maximum(T, inj * foyer), T)
        v = v + dt * 0.8 * T
        tb = gaussian_filter(rng.standard_normal((NY, NX)), 5)
        tb -= tb.mean(axis=1, keepdims=True)
        u = u + dt * 0.25 * tb * T
        u = u + dt * axe * (NX / 2 - xs) * T
        w = d_x(v) - d_y(u)
        aw = np.abs(w)
        gx, gy = d_x(aw), d_y(aw)
        nrm = np.sqrt(gx ** 2 + gy ** 2) + 1e-5
        u = u + dt * vort * 0.1 * (gy / nrm) * w
        v = v - dt * vort * 0.1 * (gx / nrm) * w
        u, v = proj(u, v)
        u, v = adv(u, u, v, dt), adv(v, u, v, dt)
        T = adv(T, u, v, dt) * froid
        u = gaussian_filter(u, 0.6) * 0.995; v = gaussian_filter(v, 0.6) * 0.995
        T = np.nan_to_num(np.clip(T, 0, 1.5))
        u[:, :2] = u[:, -2:] = 0; v[:1, :] = np.maximum(v[:1, :], 0)
        if step >= 200 and (step - 200) % 3 == 0:
            frames.append(T.copy())
    return frames
SEUIL, GAM = 0.0, 1.3
def couleur(T):
    t = np.clip(T, 0, 1.2)
    r = np.clip(t * 2.2, 0, 1)
    g = np.clip((t - 0.25) * 1.9, 0, 1)
    b = np.clip((t - 0.7) * 2.5, 0, 1)
    I = np.clip((t - SEUIL) * 1.5 / (1 - SEUIL), 0, 1) ** GAM
    return np.stack([r, g * 0.92, b * 0.8], -1) * I[..., None]
def main():
    out = pathlib.Path(sys.argv[1])
    if out.exists(): raise SystemExit("Existe deja : %s" % out)
    graine = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    vort = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0
    froid = float(sys.argv[4]) if len(sys.argv) > 4 else 0.965
    axe = float(sys.argv[5]) if len(sys.argv) > 5 else 0.006
    rfoy = float(sys.argv[6]) if len(sys.argv) > 6 else 15.0
    rprof = float(sys.argv[7]) if len(sys.argv) > 7 else 10.0
    chaleur = float(sys.argv[8]) if len(sys.argv) > 8 else 1.0
    global SEUIL, GAM
    SEUIL = float(sys.argv[9]) if len(sys.argv) > 9 else 0.0
    GAM = float(sys.argv[10]) if len(sys.argv) > 10 else 1.3
    ys, xs = np.mgrid[0:NY, 0:NX].astype(np.float32)
    fy = np.clip((ys - 2.0) / 18.0, 0, 1) ** 0.8
    fx = np.exp(-((xs - NX / 2) / 14.0) ** 2)
    pied = np.clip(fy, 0, 1) * np.clip(0.35 + 0.65 * fx + fy, 0, 1)
    t0 = time.time(); F = simuler(graine, vort, froid, axe, rfoy, rprof, chaleur); print("simulation", round(time.time() - t0, 1), "s,", len(F), "images")
    L = []
    for i in range(64):
        f = F[i]
        if i < 16:
            w = i / 16.0
            f = F[i] * w + F[i + 64] * (1 - w)
        L.append(f * pied)
    # controle de la pointe : ligne la plus haute ou la flamme est visible (T > 0.08, soit ~3 % d'intensite)
    hauts = [int(np.nonzero((f > 0.08).any(axis=1))[0].max()) if (f > 0.08).any() else 0 for f in L]
    larg = [int(np.ptp(np.nonzero((f > 0.3).any(axis=0))[0])) if (f > 0.3).any() else 0 for f in L]
    print("hauteur max de la flamme : min %.0f %%, moy %.0f %%, max %.0f %%" % (100 * min(hauts) / NY, 100 * np.mean(hauts) / NY, 100 * max(hauts) / NY))
    print("largeur du coeur (T>0.3) : moy %.0f %%, max %.0f %%" % (100 * np.mean(larg) / NX, 100 * max(larg) / NX))
    if max(hauts) > 0.9 * NY: raise SystemExit("Pointe trop haute (%d / %d) : rien ecrit" % (max(hauts), NY))
    CW, CH = 128, 256
    # recadrage commun a toutes les images : du sol au plus haut pixel visible (+ marge), rapport 1:2 garde
    vis = np.zeros((NY, NX), bool)
    for f in L: vis |= couleur(f).max(-1) > 0.012
    rows = np.nonzero(vis.any(axis=1))[0]; cols = np.nonzero(vis.any(axis=0))[0]
    h = min(NY, int(rows.max()) + 8)
    w = max(int(2 * max(NX / 2 - cols.min(), cols.max() + 1 - NX / 2)) + 6, (h + 1) // 2)
    w = min(w, NX); h = min(NY, max(h, 2 * w))
    x0 = int(NX / 2 - w / 2)
    print("recadrage : hauteur %d / %d, largeur %d / %d ; pied a %.3f de la hauteur (pivot y = %.3f)" % (h, NY, w, NX, 7.0 / h, 1 - 7.0 / h))
    L = [f[:h, x0:x0 + w] for f in L]
    atlas = np.zeros((8 * CH, 8 * CW, 4), np.uint8)
    for i, f in enumerate(L):
        rgb = couleur(np.flipud(f))
        im = Image.fromarray((rgb * 255).astype(np.uint8)).resize((CW, CH), Image.BICUBIC)
        a = np.asarray(im, np.float32)
        cell = np.dstack([a, a.max(-1)]).clip(0, 255).astype(np.uint8)
        cell[:2, :] = cell[-2:, :] = 0; cell[:, :2] = cell[:, -2:] = 0
        atlas[(i // 8) * CH:(i // 8 + 1) * CH, (i % 8) * CW:(i % 8 + 1) * CW] = cell
    Image.fromarray(atlas, 'RGBA').save(out, optimize=True)
    Image.fromarray(atlas[..., :3]).resize((512, 1024), Image.LANCZOS).save(out.with_name(out.stem + '_apercu.png'))
    print('->', out, out.stat().st_size // 1024, 'Ko')
main()
