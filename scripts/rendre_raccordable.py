"""Rend une bande raccordable horizontalement (fondu) et regle son contraste.

Usage : python rendre_raccordable.py <entree> <sortie> <largeur> <hauteur>
        [fondu=0.25] [gamma=2.2] [haut=0.0] [bas=1.0]
haut/bas : part de la hauteur source gardee. Le haut et le bas finissent
a zero, pour un raccord vertical propre. N'ecrase jamais un fichier.
"""
import pathlib
import sys

from PIL import Image


def lisse(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def main():
    entree, sortie = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    l, h = int(sys.argv[3]), int(sys.argv[4])
    o = dict(a.split("=", 1) for a in sys.argv[5:])
    fondu, gamma = float(o.get("fondu", 0.25)), float(o.get("gamma", 2.2))
    haut, bas = float(o.get("haut", 0.0)), float(o.get("bas", 1.0))
    if sortie.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {sortie}")
    src = Image.open(entree).convert("L")
    sl, sh = src.size
    src = src.crop((0, round(haut * sh), sl, round(bas * sh)))
    f = round(l * fondu)
    src = src.resize((l + f, h), Image.LANCZOS)
    a = src.load()
    img = Image.new("L", (l, h), 0)
    b = img.load()
    for y in range(h):
        fy = lisse(0, h * 0.06, y) * lisse(0, h * 0.06, h - 1 - y)
        for x in range(l):
            v = a[x, y]
            if x < f:  # les f premieres colonnes fondent depuis la fin de la bande
                t = lisse(0, f, x)
                v = a[x + l, y] * (1 - t) + v * t
            b[x, y] = round(255 * (v / 255) ** gamma * fy)
    ecart = max(abs(b[0, y] - b[l - 1, y]) for y in range(h))
    print("ecart max au raccord gauche/droite :", ecart, "| haut/bas max :", max(b[x, y] for x in range(l) for y in (0, h - 1)))
    sortie.parent.mkdir(parents=True, exist_ok=True)
    img.save(sortie)
    print("->", sortie, img.size)


if __name__ == "__main__":
    main()
