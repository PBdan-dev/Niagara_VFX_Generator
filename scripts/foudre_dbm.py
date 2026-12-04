"""Foudre v4B : simulation physique de claquage dielectrique (Dielectric Breakdown Model), cuite en flipbook.

Usage : python foudre_dbm.py <sortie.png> [graine=7] [eta=2.6]
- Grille 120 x 240 : potentiel 0 sur le canal, 1 au sol (derniere ligne), equation de Laplace relaxee
  (Jacobi) apres chaque pas de croissance. Le canal pousse vers une cellule voisine tiree avec une probabilite
  proportionnelle a potentiel^eta, jusqu'a toucher le sol.
- Canal principal = chemin du point d'impact jusqu'a la racine ; branches = le reste, epaisseur selon leur taille.
- Rendu : coeur + deux halos flous, 32 images (atlas 8 x 4 de cellules 256 x 512, 2048 x 2048), RGBA (masque dans l'alpha).
  Animation : traceur (images 0-2), coup de retour (3), reamorcages sur le meme canal (10 et 16), extinction.
Ecrit aussi <sortie>_apercu.png. N'ecrase jamais.
"""
import sys, pathlib, math, time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 150, 300
def simuler(graine, eta):
    rng = np.random.default_rng(graine)
    phi = np.tile(np.linspace(0, 1, H)[:, None], (1, W))
    canal = np.zeros((H, W), bool)
    racine = (2, W // 2)
    canal[racine] = True
    parent = {racine: None}
    ordre = [racine]
    voisins = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    def relax(n):
        nonlocal phi
        for _ in range(n):
            p = np.pad(phi, 1, mode='edge')
            phi = 0.25 * (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:])
            phi[-1, :] = 1.0
            phi[canal] = 0.0
    relax(300)
    t0 = time.time()
    while True:
        # candidats : cellules libres voisines du canal
        m = np.zeros_like(canal)
        cp = np.pad(canal, 1)
        for dy, dx in voisins:
            m |= cp[1 + dy:H + 1 + dy, 1 + dx:W + 1 + dx]
        m &= ~canal
        ys, xs = np.nonzero(m)
        w = np.maximum(phi[ys, xs], 0) ** eta
        k = rng.choice(len(ys), p=w / w.sum())
        y, x = int(ys[k]), int(xs[k])
        # parent : voisin du canal le plus proche de la racine dans l'ordre (le plus ancien)
        cands = [(y + dy, x + dx) for dy, dx in voisins if 0 <= y + dy < H and 0 <= x + dx < W and canal[y + dy, x + dx]]
        par = min(cands, key=lambda c: ordre.index(c) if len(ordre) < 400 else 0) if len(ordre) < 400 else cands[rng.integers(len(cands))]
        canal[y, x] = True
        parent[(y, x)] = par
        ordre.append((y, x))
        if y >= H - 2:
            break
        relax(12)
    print("croissance", len(ordre), "cellules en", round(time.time() - t0, 1), "s")
    return ordre, parent

def rendre(ordre, parent, sortie):
    impact = ordre[-1]
    principal = set()
    c = impact
    while c is not None:
        principal.add(c); c = parent[c]
    # taille des sous-arbres (pour l'epaisseur des branches)
    taille = {c: 1 for c in ordre}
    for c in reversed(ordre):
        p = parent[c]
        if p is not None: taille[p] += taille[c]
    rang = {c: i for i, c in enumerate(ordre)}
    S = 4  # sur-echantillonnage
    CW, CH = 256, 512
    # cadre : la grille (120 x 240) occupe la cellule ; le point d'impact a 97 % de hauteur
    def px(c):
        y, x = c
        return ((x + 0.5) / W * CW * S, (0.03 + 0.94 * y / (H - 2)) * CH * S)
    def image(revele, k_main, k_br, k_glow):
        coeur = Image.new('L', (CW * S, CH * S), 0)
        d = ImageDraw.Draw(coeur)
        for c in ordre[1:]:
            if rang[c] > revele: break
            p = parent[c]
            if c in principal:
                v, lw = k_main, 3.2 * S
            else:
                if taille[c] < 3: continue  # pas de petits poils
                s = min(1.0, math.log1p(taille[c]) / math.log1p(150))
                v, lw = k_br * (0.12 + 0.88 * s ** 1.5), (0.7 + 2.0 * s) * S
            if v <= 0.004: continue
            d.line([px(p), px(c)], fill=int(255 * min(1, v)), width=max(1, int(lw)))
        petit = coeur.resize((CW, CH), Image.LANCZOS)
        a = np.asarray(petit, np.float32) / 255
        g1 = np.asarray(petit.filter(ImageFilter.GaussianBlur(4)), np.float32) / 255
        g2 = np.asarray(petit.filter(ImageFilter.GaussianBlur(14)), np.float32) / 255
        m = np.clip(a + g1 * 0.45 * k_glow + g2 * 0.35 * k_glow, 0, 1)
        return Image.fromarray((m * 255).astype(np.uint8))
    n_hit = len(ordre) - 1
    def env(f):
        # (cellules revelees, intensite canal, intensite branches, halo)
        if f <= 2:
            r = int(n_hit * (f + 1) / 3.2)
            return r, 0.5, 0.5, 0.25
        pics = [(3, 1.0, 1.0), (10, 0.85, 0.15), (16, 0.6, 0.08)]
        km = kb = 0.0
        for f0, am, ab in pics:
            if f >= f0:
                km += am * math.exp(-(f - f0) * 0.55); kb += ab * math.exp(-(f - f0) * 0.9)
        return n_hit, min(1, km), min(1, kb), min(1, km) * (1.3 if f == 3 else 1.0)
    atlas = Image.new('L', (8 * CW, 4 * CH), 0)
    for f in range(32):
        r, km, kb, kg = env(f)
        im = image(r, km, kb, kg)
        atlas.paste(im, ((f % 8) * CW, (f // 8) * CH))
    sortie = pathlib.Path(sortie)
    if sortie.exists(): raise SystemExit("Existe deja : %s" % sortie)
    Image.merge('RGBA', (atlas, atlas, atlas, atlas)).save(sortie, optimize=True)
    atlas.resize((1024, 1024), Image.LANCZOS).save(sortie.with_name(sortie.stem + '_apercu.png'))
    print('->', sortie, sortie.stat().st_size // 1024, 'Ko', 'canal principal', len(principal), 'cellules')

if __name__ == '__main__':
    out = sys.argv[1]
    graine = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    eta = float(sys.argv[3]) if len(sys.argv) > 3 else 2.6
    o, p = simuler(graine, eta)
    rendre(o, p, out)
