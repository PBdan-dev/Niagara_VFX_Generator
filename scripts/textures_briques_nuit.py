"""Textures des briques de la nuit du 2026-12-03 (gris, RGB = A = masque, 512 px).

Usage : python textures_briques_nuit.py <dossier_sortie>
- T_Ring_Soft.png : anneau fin et doux (rayon 0,80, bord interieur qui s'estompe vers le centre).
- T_Column_Grad.png : colonne de lumiere (coeur vertical doux, fort en bas, s'efface vers le haut), + stries.
N'ecrase jamais.
"""
import sys, pathlib
import numpy as np
from PIL import Image

S = 512
d = pathlib.Path(sys.argv[1])
ys, xs = np.mgrid[0:S, 0:S].astype(np.float32)
u = (xs + 0.5) / S * 2 - 1
v = (ys + 0.5) / S * 2 - 1


def ecrire(nom, m):
    p = d / nom
    if p.exists(): raise SystemExit("Existe deja : %s" % p)
    g = (np.clip(m, 0, 1) * 255).astype(np.uint8)
    Image.fromarray(np.dstack([g, g, g, g]), 'RGBA').save(p, optimize=True)
    print('->', p)


# anneau : bord exterieur net mais doux, trainee vers l'interieur
r = np.sqrt(u * u + v * v)
ext = np.exp(-((r - 0.80) / 0.035) ** 2)
inte = np.clip((r - 0.45) / 0.35, 0, 1) ** 2.5 * (r < 0.80)
ecrire('T_Ring_Soft.png', np.maximum(ext, 0.45 * inte) * (r < 0.98))

# colonne : profil horizontal gaussien + bords, hauteur 0 en haut de l'image
h = 1 - (ys + 0.5) / S                       # 0 en bas, 1 en haut
coeur = np.exp(-(u / 0.22) ** 2) + 0.5 * np.exp(-(u / 0.6) ** 2)
rng = np.random.default_rng(4)
stries = np.interp(u, np.linspace(-1, 1, 64), rng.random(64)) * 0.35 + 0.65
vert = np.clip(1 - h, 0, 1) ** 1.6 * np.clip(h / 0.04, 0, 1)
m = coeur / 1.5 * stries * vert
m *= np.clip((1 - np.abs(u)) / 0.15, 0, 1)
ecrire('T_Column_Grad.png', m)
