"""GIF leger : plusieurs sequences de captures cote a cote, recadrees, avec un titre par colonne.

Usage : python gif_cote_a_cote.py <sortie.gif> <largeur_colonne> <nb_vues> <pas_s>[x<saut>] <pfx:src:titre:zoom> [...]
zoom = part centrale gardee (1.0 = image entiere, 0.6 = 60 % central).
Lit VFX_Lab/Saved/<pfx>_<i>_<src>.txt. N'ecrase jamais un fichier.
"""
import base64
import io
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

RACINE = pathlib.Path(__file__).resolve().parent.parent
SAVED = RACINE / "VFX_Lab" / "Saved"


def vue(pfx, src, i, zoom, w):
    brut = (SAVED / f"{pfx}_{i}_{src}.txt").read_text(encoding="utf-8-sig")
    im = Image.open(io.BytesIO(base64.b64decode(brut))).convert("RGB")
    lw, lh = im.size
    c = round(min(lw, lh) * zoom)
    g, t = (lw - c) // 2, (lh - c) // 2
    return im.crop((g, t, g + c, t + c)).resize((w, w), Image.LANCZOS)


def main():
    sortie = RACINE / sys.argv[1]
    if sortie.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {sortie}")
    w, n = int(sys.argv[2]), int(sys.argv[3])
    pas, _, saut = sys.argv[4].partition("x")
    saut = int(saut or 1)
    pas = float(pas) * saut
    cols = [a.split(":") for a in sys.argv[5:]]
    police = ImageFont.truetype("segoeuib.ttf", 22)
    bande = 36
    images = []
    for i in range(0, n, saut):
        im = Image.new("RGB", (w * len(cols), w + bande), (24, 26, 30))
        d = ImageDraw.Draw(im)
        for k, (pfx, src, titre, zoom) in enumerate(cols):
            im.paste(vue(pfx, src, i, float(zoom), w), (k * w, bande))
            d.text((k * w + w // 2, bande // 2), titre, font=police, fill="white", anchor="mm")
        images.append(im.quantize(colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG))
    images[0].save(sortie, save_all=True, append_images=images[1:], duration=round(pas * 1000), loop=0, optimize=True)
    print("->", sortie, sortie.stat().st_size // 1024, "Ko")


if __name__ == "__main__":
    main()
