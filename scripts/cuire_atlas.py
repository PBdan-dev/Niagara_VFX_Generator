"""Cuisson d'un flipbook a partir de captures sur fond sombre (piste B).

Usage : python cuire_atlas.py <prefixe> <source> <nb> <grille> <cellule> <sortie.png> [gain=3.0] [gamma=0.8] [ratio=1.0]
- Lit VFX_Lab/Saved/<prefixe>_<i>_<source>.txt (i = 0..nb-1) et <prefixe>_0_BG.txt (fond seul).
- Cadre commun a toutes les images : boite englobante des masques, au rapport largeur/hauteur <ratio> (le sprite du NS doit avoir le meme rapport).
- Masque = (luminance(image) - luminance(fond)) * gain, puis gamma : gris pour M_VFXC_Erosion.
- Bords de chaque cellule mis a zero (4 px) pour eviter les fuites entre images.
Ecrit aussi <sortie>_apercu.png (atlas reduit) et affiche le poids du fichier. N'ecrase jamais un fichier.
"""
import base64
import io
import pathlib
import sys

from PIL import Image, ImageChops, ImageDraw

SAVED = pathlib.Path(__file__).resolve().parent.parent / "VFX_Lab" / "Saved"


def charger(nom):
    brut = (SAVED / f"{nom}.txt").read_text(encoding="utf-8-sig")
    return Image.open(io.BytesIO(base64.b64decode(brut))).convert("L")


def carre(im, haut):
    lw, lh = im.size
    c = lh
    g = (lw - c) // 2
    t = 0
    return im.crop((g, t, g + c, t + c)) if haut == 0 else im.crop((g, 0, g + c, c))


def main():
    pfx, src, nb, grille, cellule, sortie = sys.argv[1:7]
    gain = float(sys.argv[7]) if len(sys.argv) > 7 else 3.0
    gamma = float(sys.argv[8]) if len(sys.argv) > 8 else 0.8
    ratio = float(sys.argv[9]) if len(sys.argv) > 9 else 1.0
    nb, grille, cellule = int(nb), int(grille), int(cellule)
    cible = pathlib.Path(sortie)
    if cible.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {cible}")
    lut = [min(255, round(255 * (min(1.0, v / 255 * gain) ** gamma))) for v in range(256)]
    fond = charger(f"{pfx}_0_BG")
    masques = [ImageChops.subtract(charger(f"{pfx}_{i}_{src}"), fond).point(lut) for i in range(min(nb, grille * grille))]
    # cadre commun : boite englobante de tous les masques, rendue carree, bas cale sur le bas de l'effet
    union = masques[0]
    for m in masques[1:]:
        union = ImageChops.lighter(union, m)
    x0, y0, x1, y1 = union.point(lambda v: 255 if v > 24 else 0).getbbox()
    cw = round(max(x1 - x0, (y1 - y0) * ratio) * 1.08)
    ch = round(cw / ratio)
    cx = (x0 + x1) // 2
    bas = min(union.size[1], y1 + round(ch * 0.03))
    boite = (cx - cw // 2, bas - ch, cx - cw // 2 + cw, bas)
    print("cadre", boite, "taille", cw, "x", ch, "px")
    atlas = Image.new("L", (grille * cellule, grille * cellule), 0)
    for i, m in enumerate(masques):
        m = m.crop(boite).resize((cellule, cellule), Image.LANCZOS)
        ImageDraw.Draw(m).rectangle((0, 0, cellule - 1, cellule - 1), outline=0, width=4)
        atlas.paste(m, ((i % grille) * cellule, (i // grille) * cellule))
    atlas.save(cible, optimize=True)
    atlas.resize((1024, 1024), Image.LANCZOS).save(cible.with_name(cible.stem + "_apercu.png"))
    print("->", cible, atlas.size, cible.stat().st_size // 1024, "Ko")


if __name__ == "__main__":
    main()
