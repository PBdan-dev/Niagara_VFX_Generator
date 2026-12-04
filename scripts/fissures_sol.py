# Masque de fissures au sol pour l'exercice 03 (pics de terre).
# R = fissures (traits), G = distance au centre (0 centre -> 1 bord, pour la revelation),
# B = coeur lumineux des fissures (lueur). Image lineaire 1024x1024 (importer sans sRGB).
# Usage : python fissures_sol.py <dossier_sortie> [graine...]
import sys, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

N = 1024
SS = 2  # sur-echantillonnage pour l'anticrenelage


def branche(draw, rng, x, y, ang, long, larg, prof, traits):
    pas = 24 * SS
    n = int(long / pas)
    pts = [(x, y)]
    cap = ang
    for i in range(n):
        # zigzag anguleux, rappele vers la direction d'origine (fissure droite dans l'ensemble)
        ang = cap + 0.55 * (ang - cap) + rng.normal(0, 0.42)
        x += math.cos(ang) * pas
        y += math.sin(ang) * pas
        pts.append((x, y))
        w = larg * (1 - i / max(1, n)) ** 0.8
        traits.append((pts[-2], pts[-1], max(1.0 * SS, w)))
        if prof < 1 and rng.random() < 0.12:
            branche(draw, rng, x, y, ang + rng.choice([-1, 1]) * rng.uniform(0.4, 0.8),
                    long * rng.uniform(0.2, 0.35) * (1 - i / n), w * 0.6, prof + 1, traits)


def fabriquer(graine):
    rng = np.random.default_rng(graine)
    S = N * SS
    c = S / 2
    traits = []
    nb = 9
    for k in range(nb):
        a = 2 * math.pi * (k + rng.uniform(-0.3, 0.3)) / nb
        r0 = S * rng.uniform(0.03, 0.07)
        branche(None, rng, c + math.cos(a) * r0, c + math.sin(a) * r0, a,
                S * rng.uniform(0.30, 0.46), 13 * SS * rng.uniform(0.8, 1.2), 0, traits)
    # zone eclatee au centre : petit reseau de cellules
    pts = [(c + rng.normal(0, S * 0.06), c + rng.normal(0, S * 0.06)) for _ in range(9)]
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            d = math.dist(pts[i], pts[j])
            if d < S * 0.09:
                traits.append((pts[i], pts[j], 4 * SS))
    fiss = Image.new('L', (S, S), 0)
    coeur = Image.new('L', (S, S), 0)
    df, dc = ImageDraw.Draw(fiss), ImageDraw.Draw(coeur)
    for p, q, w in traits:
        df.line([p, q], fill=255, width=int(w))
        df.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=255)
        wc = max(1, int(w * 0.4))
        dc.line([p, q], fill=255, width=wc)
    # bord des fissures un peu irregulier
    fiss = fiss.filter(ImageFilter.GaussianBlur(1.2 * SS))
    fiss = fiss.point(lambda v: 255 if v > 110 else int(v * 255 / 110) if v > 40 else 0)
    coeur = coeur.filter(ImageFilter.GaussianBlur(2.5 * SS))
    fiss = fiss.resize((N, N), Image.LANCZOS)
    coeur = coeur.resize((N, N), Image.LANCZOS)
    yy, xx = np.mgrid[0:N, 0:N]
    dist = np.sqrt((xx - N / 2 + 0.5) ** 2 + (yy - N / 2 + 0.5) ** 2) / (N / 2)
    g = np.clip(dist, 0, 1)
    R = np.asarray(fiss, dtype=np.float32) / 255
    B = np.asarray(coeur, dtype=np.float32) / 255
    # fondu sur le bord exterieur pour ne jamais couper net
    bord = np.clip((0.98 - dist) / 0.12, 0, 1)
    R *= bord
    B *= bord
    img = np.stack([R, g, B], -1)
    return (img * 255 + 0.5).astype(np.uint8)


def main():
    out = sys.argv[1]
    graines = [int(x) for x in sys.argv[2:]] or [3, 7, 12]
    os.makedirs(out, exist_ok=True)
    apercus = []
    for gr in graines:
        a = fabriquer(gr)
        nom = f'T_GroundCrack_{gr:02d}.png'
        Image.fromarray(a, 'RGB').save(os.path.join(out, nom))
        # apercu : sol beige, fissures sombres, lueur orange
        R, B = a[..., 0] / 255.0, a[..., 2] / 255.0
        sol = np.array([150, 132, 110], np.float32)
        ap = sol * (1 - 0.8 * R[..., None])
        ap = ap + np.array([255, 120, 30], np.float32) * (B[..., None] * 0.9)
        apercus.append(Image.fromarray(np.clip(ap, 0, 255).astype(np.uint8)).resize((384, 384)))
    planche = Image.new('RGB', (384 * len(apercus), 384))
    for i, im in enumerate(apercus):
        planche.paste(im, (384 * i, 0))
    planche.save(os.path.join(out, 'apercu_fissures.png'))
    print('ok', graines)


main()
