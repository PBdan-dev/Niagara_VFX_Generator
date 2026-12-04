"""Apercu rapide d'une sequence de captures : une grille numerotee.

Usage : python apercu_sequence.py <prefixe> <source> <sortie.png> <i1,i2,...> [colonnes=4]
Lit VFX_Lab/Saved/<prefixe>_<i>_<source>.txt. N'ecrase jamais un fichier.
"""
import base64
import io
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

SAVED = pathlib.Path(__file__).resolve().parent.parent / "VFX_Lab" / "Saved"


def main():
    prefixe, source, sortie, indices = sys.argv[1:5]
    colonnes = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    cible = pathlib.Path(sortie)
    if cible.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {cible}")
    ims = []
    for i in indices.split(","):
        brut = (SAVED / f"{prefixe}_{i}_{source}.txt").read_text(encoding="utf-8-sig")
        ims.append((i, Image.open(io.BytesIO(base64.b64decode(brut))).convert("RGB")))
    w, h = 520, round(520 * ims[0][1].size[1] / ims[0][1].size[0])
    lignes = (len(ims) + colonnes - 1) // colonnes
    grille = Image.new("RGB", (w * colonnes, h * lignes), "black")
    d = ImageDraw.Draw(grille)
    police = ImageFont.truetype("segoeuib.ttf", 26)
    for n, (i, im) in enumerate(ims):
        x, y = (n % colonnes) * w, (n // colonnes) * h
        grille.paste(im.resize((w, h), Image.LANCZOS), (x, y))
        d.text((x + 8, y + 4), i, font=police, fill="yellow")
    grille.save(cible)
    print("->", cible, grille.size)


if __name__ == "__main__":
    main()
