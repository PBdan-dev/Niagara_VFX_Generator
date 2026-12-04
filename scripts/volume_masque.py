"""Donne du volume a un masque plat : coeur lumineux, bords plus sombres.

Usage : python volume_masque.py <entree> <sortie> [rayon=34] [bord=0.22]
        [puissance=1.6] [queue=0.0]
queue : part de lumiere perdue vers le bas (0 = rien, 1 = noir en bas).
N'ecrase jamais un fichier existant.
"""
import pathlib
import sys

from PIL import Image, ImageFilter


def lisse(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def main():
    entree, sortie = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    o = dict(a.split("=", 1) for a in sys.argv[3:])
    rayon, bord = float(o.get("rayon", 34)), float(o.get("bord", 0.22))
    puissance, queue = float(o.get("puissance", 1.6)), float(o.get("queue", 0.0))
    if sortie.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {sortie}")
    m = Image.open(entree).convert("L")
    l, h = m.size
    flou = m.filter(ImageFilter.GaussianBlur(rayon))
    maxi = max(1, flou.getextrema()[1])
    a, b = m.load(), flou.load()
    for y in range(h):
        q = 1.0 - queue * lisse(0.40, 0.98, y / h)
        for x in range(l):
            if a[x, y]:
                v = bord + (1.0 - bord) * (b[x, y] / maxi) ** puissance
                a[x, y] = round(a[x, y] * v * q)
    print("min/max :", m.getextrema())
    m.save(sortie)
    print("->", sortie)


if __name__ == "__main__":
    main()
