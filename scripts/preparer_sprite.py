"""Prepare une image generee (blanc sur noir) en masque de sprite.

La forme est recadree puis etiree pour remplir la texture, marge comprise :
ses proportions d'origine sont redonnees par la taille du sprite dans Niagara.

Usage : python preparer_sprite.py <entree> <sortie> <largeur> <hauteur>
        [marge=0.06] [flou=0.8] [gamma=1.0] [garder_ratio]
Les bords de la texture sont toujours a zero. N'ecrase jamais un fichier.
"""
import pathlib
import sys

from PIL import Image, ImageFilter


def lisse(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def main():
    entree, sortie = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    l, h = int(sys.argv[3]), int(sys.argv[4])
    options = dict(a.split("=", 1) for a in sys.argv[5:] if "=" in a)
    garder = "garder_ratio" in sys.argv[5:]
    marge = float(options.get("marge", 0.06))
    flou = float(options.get("flou", 0.8))
    gamma = float(options.get("gamma", 1.0))
    if sortie.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {sortie}")

    gris = Image.open(entree).convert("L")
    gris = gris.point(lambda v: max(0, min(255, round((v - 10) * 255 / 245))))
    boite = gris.point(lambda v: 255 if v > 24 else 0).getbbox()
    forme = gris.crop(boite)
    print("proportions largeur/hauteur de la forme :", round(forme.size[0] / forme.size[1], 3))
    zl, zh = round(l * (1 - 2 * marge)), round(h * (1 - 2 * marge))
    if garder:
        k = min(zl / forme.size[0], zh / forme.size[1])
        zl, zh = round(forme.size[0] * k), round(forme.size[1] * k)
    forme = forme.resize((zl, zh), Image.LANCZOS)
    masque = Image.new("L", (l, h), 0)
    masque.paste(forme, ((l - zl) // 2, (h - zh) // 2))
    if flou > 0:
        masque = masque.filter(ImageFilter.GaussianBlur(flou))
    bx, by = max(3, l // 64), max(3, h // 64)
    px = masque.load()
    for y in range(h):
        fy = lisse(1, by, y) * lisse(1, by, h - 1 - y)
        for x in range(l):
            fx = lisse(1, bx, x) * lisse(1, bx, l - 1 - x)
            px[x, y] = round(255 * (px[x, y] / 255) ** gamma * fx * fy)
    bords = ((0, 0, 1, h), (l - 1, 0, l, h), (0, 0, l, 1), (0, h - 1, l, h))
    print("bords max :", [masque.crop(b).getextrema()[1] for b in bords], "| min/max :", masque.getextrema())
    sortie.parent.mkdir(parents=True, exist_ok=True)
    masque.save(sortie)
    print("->", sortie, masque.size)


if __name__ == "__main__":
    main()
