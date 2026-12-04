"""Prepare un trait de pinceau (blanc sur noir) en masque de slash.

Disposition attendue par M_VFX_Slash : horizontale = longueur de l'arc,
haut = bord exterieur lumineux, bas = interieur. Les 4 bords sont a zero,
car la texture est en mode clamp.

Usage : python preparer_trait_slash.py <entree.png> <sortie.png> [miroir]
N'ecrase jamais un fichier existant.
"""
import pathlib
import sys

from PIL import Image, ImageFilter, ImageOps

TAILLE = 512
ZONE = (28, 14, 484, 430)  # gauche, haut, droite, bas du trait dans la texture
BORD = 10  # fondu vers zero sur chaque bord (pixels)


def lisse(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def main():
    entree, sortie = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    miroir = len(sys.argv) > 3 and sys.argv[3] == "miroir"
    if sortie.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {sortie}")
    gris = Image.open(entree).convert("L")
    gris = gris.point(lambda v: max(0, min(255, round((v - 10) * 255 / 245))))
    boite = gris.point(lambda v: 255 if v > 24 else 0).getbbox()
    trait = gris.crop(boite)
    if miroir:
        trait = ImageOps.mirror(trait)
    trait = trait.resize((ZONE[2] - ZONE[0], ZONE[3] - ZONE[1]), Image.LANCZOS)
    masque = Image.new("L", (TAILLE, TAILLE), 0)
    masque.paste(trait, ZONE[:2])
    masque = masque.filter(ImageFilter.GaussianBlur(0.8))
    px = masque.load()
    for y in range(TAILLE):
        # Lumineux en haut, estompe vers l'interieur de l'arc.
        # (v1 : 1 - 0.85 * lisse(0.10, 0.85) laissait un lisere interieur ;
        #  v2 : (1 - lisse(0.12, 0.74)) ** 1.15 etait trop fin et terne)
        v = 1.0 - lisse(0.30, 0.79, y / TAILLE)
        fy = lisse(2, BORD, y) * lisse(2, BORD, TAILLE - 1 - y)
        for x in range(TAILLE):
            fx = lisse(2, BORD, x) * lisse(2, BORD, TAILLE - 1 - x)
            # Puissance 0.65 : eclaircit les stries sans toucher au noir.
            px[x, y] = round(255 * (px[x, y] / 255) ** 0.65 * v * fx * fy)
    t = TAILLE
    bords = ((0, 0, 2, t), (t - 2, 0, t, t), (0, 0, t, 2), (0, t - 2, t, t))
    print("bords max :", [masque.crop(b).getextrema()[1] for b in bords], "| min/max :", masque.getextrema())
    sortie.parent.mkdir(parents=True, exist_ok=True)
    masque.save(sortie)
    print("->", sortie)


if __name__ == "__main__":
    main()
