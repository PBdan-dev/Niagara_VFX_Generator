"""Nettoie le fond d'une image generee et fond le bas de la forme vers le noir.

Usage : python nettoyer_flamme.py <entree> <sortie> [noir=55] [fondu=0.35]
  noir  : niveaux <= noir ramenes a 0 (le reste est etire jusqu'a 255)
  fondu : part de la hauteur de la forme, en bas, qui s'estompe
N'ecrase jamais un fichier.
"""
import pathlib
import sys

from PIL import Image


def main():
    entree, sortie = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    options = dict(a.split("=", 1) for a in sys.argv[3:] if "=" in a)
    noir, fondu = int(options.get("noir", 55)), float(options.get("fondu", 0.35))
    if sortie.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {sortie}")
    im = Image.open(entree).convert("L")
    im = im.point(lambda v: max(0, min(255, round((v - noir) * 255 / (255 - noir)))))
    g, h, d, b = im.getbbox()
    debut = b - (b - h) * fondu
    px = im.load()
    for y in range(int(debut), im.size[1]) if fondu > 0 else ():
        t = min(1.0, max(0.0, (y - debut) / (b - debut)))
        k = 1.0 - t * t * (3 - 2 * t)
        for x in range(im.size[0]):
            px[x, y] = round(px[x, y] * k)
    im.save(sortie)
    print("boite de la forme :", (g, h, d, b), "->", sortie)


if __name__ == "__main__":
    main()
