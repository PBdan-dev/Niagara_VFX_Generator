"""Creuse et adoucit le centre d'un masque (la texture du pack a un centre sombre).

Usage : python adoucir_masque.py <entree_gris.png> <sortie.png>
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
    if sortie.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {sortie}")
    image = Image.open(entree).convert("L").filter(ImageFilter.GaussianBlur(1.6))
    n = image.size[0]
    c = (n - 1) / 2
    pixels = image.load()
    for y in range(n):
        for x in range(n):
            r = ((x - c) ** 2 + (y - c) ** 2) ** 0.5 / (n / 2)
            gain = (0.08 + 0.92 * lisse(0.06, 0.48, r)) * 0.8
            pixels[x, y] = round(pixels[x, y] * gain)
    print("bord max :", max(image.crop((0, 0, n, 8)).getextrema()[1], image.crop((0, 0, 8, n)).getextrema()[1]), "| min/max :", image.getextrema())
    image.save(sortie)
    print("->", sortie)


if __name__ == "__main__":
    main()
