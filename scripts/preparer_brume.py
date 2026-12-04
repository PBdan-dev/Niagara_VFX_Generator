"""Masque de brume tres doux a partir d'un nuage Flux.

Usage : python preparer_brume.py <source.png> <sortie.png> [taille=512] [flou=14] [chute=1.6] [gamma=1.25]
Flou fort + chute radiale douce : aucun bord net, centre peu dense.
N'ecrase jamais un fichier existant.
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter


def main():
    src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    opts = dict(a.split("=") for a in sys.argv[3:])
    taille, flou = int(opts.get("taille", 512)), float(opts.get("flou", 14))
    expo, gamma = float(opts.get("chute", 1.6)), float(opts.get("gamma", 1.25))
    if out.exists():
        raise SystemExit(f"existe deja : {out}")
    im = Image.open(src).convert("L").resize((taille, taille), Image.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(flou * taille / 512))
    a = np.asarray(im, dtype=np.float32) / 255.0
    y, x = np.mgrid[0:taille, 0:taille]
    r = np.hypot(x - taille / 2, y - taille / 2) / (taille / 2)
    chute = np.clip(1.0 - r, 0.0, 1.0) ** expo
    a = a * chute
    a = a / max(a.max(), 1e-6)
    a = np.power(a, gamma) * 0.85
    a[:2, :] = a[-2:, :] = 0
    a[:, :2] = a[:, -2:] = 0
    Image.fromarray((a * 255).astype(np.uint8)).save(out)
    print("->", out, "max", round(float(a.max()), 3), "bords", float(a[0].max()), float(a[:, 0].max()))


if __name__ == "__main__":
    main()
