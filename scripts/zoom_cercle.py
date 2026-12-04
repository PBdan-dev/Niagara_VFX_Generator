"""Planche zoomee du cercle magique : meme instant, trois cameras.

Usage : python zoom_cercle.py <prefixe> <instant> <sortie.png> <source1> [source2 ...]
Une source peut porter des titres : MV2="TITRE|sous-titre|structure".
Chaque ligne = une source (ex. MV2, MOLD), colonnes = vues A, B, C.
Recadre le centre de chaque capture. N'ecrase jamais un fichier.
"""
import base64
import io
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

RACINE = pathlib.Path(__file__).resolve().parent.parent
SOURCE = RACINE / "VFX_Lab" / "Saved"
VUES = (("A", "face"), ("B", "cote 90"), ("C", "diagonale"))


def charger(nom):
    for chemin in (SOURCE / nom, SOURCE / nom.lower()):
        if chemin.exists():
            return Image.open(io.BytesIO(base64.b64decode(chemin.read_text()))).convert("RGB")
    raise FileNotFoundError(nom)


def main():
    prefixe, instant, sortie = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3])
    sources = sys.argv[4:]
    if sortie.exists():
        raise SystemExit(f"existe deja : {sortie}")
    cell, gauche = 420, 600
    titres = [x.split("=", 1)[1].split("|") if "=" in x else [x] for x in sources]
    sources = [x.split("=", 1)[0] for x in sources]
    planche = Image.new("RGB", (gauche + cell * 3, 110 + cell * len(sources)), (28, 28, 32))
    d = ImageDraw.Draw(planche)
    try:
        f = ImageFont.truetype("segoeuib.ttf", 30)
        g = ImageFont.truetype("segoeui.ttf", 26)
    except OSError:
        f = g = ImageFont.load_default()
    d.rectangle((0, 0, planche.size[0], 56), fill=(45, 70, 110))
    d.text((planche.size[0] // 2, 28), "CERCLE MAGIQUE : même instant, trois caméras (face, côté 90°, diagonale)", fill="white", font=f, anchor="mm")
    for j, (v, titre) in enumerate(VUES):
        d.text((gauche + j * cell + 10, 70), "vue " + titre, fill="white", font=f)
    for i, s in enumerate(sources):
        y0 = 110 + i * cell + cell // 2 - 60
        for k, t in enumerate(titres[i]):
            d.text((14, y0 + k * 44), t, fill=(255, 215, 120) if "v2" in titres[i][0] else "white", font=f if k == 0 else g)
        for j, (v, _) in enumerate(VUES):
            im = charger(f"{prefixe}_{instant}_{s}{v}.txt")
            w, h = im.size
            c = min(w, h) * 0.55
            im = im.crop((w / 2 - c / 2, h / 2 - c / 2, w / 2 + c / 2, h / 2 + c / 2)).resize((cell - 8, cell - 8))
            planche.paste(im, (gauche + j * cell, 110 + i * cell))
    planche.save(sortie)
    print("->", sortie)


if __name__ == "__main__":
    main()
