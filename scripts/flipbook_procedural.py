"""Fabrique un flipbook (atlas SubUV) a partir d'un seul masque Flux.

Chaque image de l'atlas est le masque deforme par un bruit qui evolue, puis erode
par un seuil qui monte : la forme semble vivre puis se dissoudre, sans demander a
Flux une animation coherente.

Usage : python flipbook_procedural.py <masque.png> <sortie.png> [mode=flamme|eau|fumee]
        [grille=4] [cellule=256] [graine=1]
  flamme : deformation qui monte, bord qui ondule, erosion par le bas puis par le haut
  eau    : la forme s'ouvre (dilatation), gouttes qui se detachent, erosion par le centre
  fumee  : deformation lente, gonflement, erosion par le bord
Les bords de chaque cellule sont mis a zero. N'ecrase jamais un fichier.
"""
import math
import pathlib
import random
import sys

from PIL import Image, ImageChops, ImageFilter


def bruit(l, h, echelle, graine):
    """Bruit lisse : petite image aleatoire agrandie en bicubique."""
    rnd = random.Random(graine)
    pl, ph = max(2, l // echelle), max(2, h // echelle)
    petit = Image.new("L", (pl, ph))
    petit.putdata([rnd.randint(0, 255) for _ in range(pl * ph)])
    return petit.resize((l, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(echelle / 4))


def deformer(im, bx, by, force):
    """Deplace chaque pixel selon deux bruits (displacement map)."""
    l, h = im.size
    src, dx, dy = im.load(), bx.load(), by.load()
    out = Image.new("L", (l, h))
    po = out.load()
    for y in range(h):
        for x in range(l):
            sx = int(x + (dx[x, y] - 128) / 128 * force)
            sy = int(y + (dy[x, y] - 128) / 128 * force)
            po[x, y] = src[sx, sy] if 0 <= sx < l and 0 <= sy < h else 0
    return out


def seuil(im, s, durete=6.0):
    """Erosion douce : ce qui est sous le seuil disparait, le reste garde ses nuances."""
    def f(v):
        t = (v / 255 - s) * durete
        return max(0, min(255, round(255 * min(1.0, max(0.0, t)) * (v / 255) ** 0.5)))
    return im.point(f)


def bords_a_zero(im, marge=4):
    l, h = im.size
    masque = Image.new("L", (l, h), 0)
    masque.paste(255, (marge, marge, l - marge, h - marge))
    masque = masque.filter(ImageFilter.GaussianBlur(marge / 2))
    return ImageChops.multiply(im, masque)


def image(mode, base, i, n, graine):
    t = i / (n - 1)
    l, h = base.size
    if mode == "flamme":
        # Le bruit monte avec le temps : on decale la zone lue vers le bas.
        bx = bruit(l, h + 64, 24, graine + i).crop((0, int(64 * (1 - t)), l, int(64 * (1 - t)) + h))
        by = bruit(l, h, 32, graine + 1000 + i)
        im = deformer(base, bx, by, 10 + 10 * t)
        grad = Image.linear_gradient("L").resize((l, h))       # noir en haut, blanc en bas
        im = ImageChops.multiply(im, grad.point(lambda v: 255 - int(v * 0.35 * t)))
        s = 0.05 + 0.75 * t ** 1.4
    elif mode == "eau":
        k = 1.0 + 0.25 * t
        grand = base.resize((int(l * k), int(h * k)), Image.LANCZOS)
        im = Image.new("L", (l, h), 0)
        im.paste(grand, ((l - grand.size[0]) // 2, h - grand.size[1]))
        im = deformer(im, bruit(l, h, 20, graine + i), bruit(l, h, 20, graine + 500 + i), 6 + 6 * t)
        s = 0.05 + 0.8 * t ** 1.2
    else:  # fumee
        k = 0.85 + 0.3 * t
        grand = base.resize((int(l * k), int(h * k)), Image.LANCZOS)
        im = Image.new("L", (l, h), 0)
        im.paste(grand, ((l - grand.size[0]) // 2, (h - grand.size[1]) // 2))
        im = deformer(im, bruit(l, h, 40, graine + i), bruit(l, h, 40, graine + 700 + i), 8 + 8 * t)
        s = 0.05 + 0.8 * t ** 1.3
    return bords_a_zero(seuil(im, s))


def main():
    entree, sortie = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    opts = dict(a.split("=", 1) for a in sys.argv[3:] if "=" in a)
    mode = opts.get("mode", "flamme")
    g, c, graine = int(opts.get("grille", 4)), int(opts.get("cellule", 256)), int(opts.get("graine", 1))
    if sortie.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {sortie}")
    base = Image.open(entree).convert("L")
    base.thumbnail((c, c), Image.LANCZOS)
    carre = Image.new("L", (c, c), 0)
    carre.paste(base, ((c - base.size[0]) // 2, (c - base.size[1]) // 2))
    atlas = Image.new("L", (g * c, g * c), 0)
    n = g * g
    for i in range(n):
        atlas.paste(image(mode, carre, i, n, graine), ((i % g) * c, (i // g) * c))
    sortie.parent.mkdir(parents=True, exist_ok=True)
    atlas.save(sortie)
    print("->", sortie, atlas.size, f"{n} images, mode {mode}")


if __name__ == "__main__":
    main()
