"""Planche recapitulative des reprises v2 : une vignette par version, avec la decision.

Usage : python recap_v2.py <sortie.png>. N'ecrase jamais un fichier.
"""
import base64
import io
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

RACINE = pathlib.Path(__file__).resolve().parent.parent
SAVED = RACINE / "VFX_Lab" / "Saved"
OR, VERT, GRIS = (255, 215, 120), (150, 230, 150), (235, 235, 235)

# (fichier, titre, version, decision, couleur)
CASES = [
    ("x1_2_XV2", "ÉCLAIR", "v2 (Flux)", "v2 RETENUE", VERT),
    ("w4_3_WV2", "EAU", "v2 (Flux)", "v2 RETENUE", VERT),
    ("f4_10_FV2", "FEU", "v2 (Pack reprise)", "v2 RETENUE", VERT),
    ("m2_3_MV2A", "CERCLE MAGIQUE", "v2 (à plat, alignement fixe)", "v2 RETENUE", VERT),
    ("b1_8_BV2", "RAYON", "v2 (texture qui défile)", "v2 RETENUE", VERT),
    ("w4_4_HV2", "SOIN", "v2 (Flux)", "v2 NON RETENUE", (255, 140, 120)),
    ("w4_4_HPK", "SOIN", "Pack NS_T_Heal", "PACK RETENUE", VERT),
    ("w4_1_LV2", "MONTÉE DE NIVEAU", "v2 (Flux)", "v2 NON RETENUE", (255, 140, 120)),
    ("w4_1_LPK", "MONTÉE DE NIVEAU", "Pack NS_T_LevelUp", "PACK RETENUE", VERT),
]


def police(t, gras=True):
    try:
        return ImageFont.truetype("segoeuib.ttf" if gras else "segoeui.ttf", t)
    except OSError:
        return ImageFont.load_default()


def charger(nom):
    for p in (SAVED / f"{nom}.txt", SAVED / f"{nom.lower()}.txt"):
        if p.exists():
            return Image.open(io.BytesIO(base64.b64decode(p.read_text(encoding="utf-8-sig")))).convert("RGB")
    raise FileNotFoundError(nom)


def main():
    sortie = pathlib.Path(sys.argv[1])
    if sortie.exists():
        raise SystemExit(f"existe deja : {sortie}")
    cw, ch, tt, m, col = 640, 400, 120, 16, 3
    lignes = (len(CASES) + col - 1) // col
    im = Image.new("RGB", (m + col * (cw + m), 100 + lignes * (ch + tt + m)), (24, 26, 30))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, im.size[0], 84), fill=(45, 70, 110))
    d.text((im.size[0] // 2, 42), "REPRISES v2 : versions finales et décision", font=police(46), fill="white", anchor="mm")
    for n, (f, titre, version, decision, coul) in enumerate(CASES):
        x = m + (n % col) * (cw + m)
        y = 100 + (n // col) * (ch + tt + m)
        d.text((x + 6, y + 6), titre, font=police(36), fill=OR)
        d.text((x + 6, y + 50), version, font=police(26, False), fill=GRIS)
        d.text((x + 6, y + 84), decision, font=police(28), fill=coul)
        v = charger(f)
        w, h = v.size
        cible = cw / ch
        if w / h > cible:
            nw = int(h * cible); v = v.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
        else:
            nh = int(w / cible); v = v.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
        im.paste(v.resize((cw, ch), Image.LANCZOS), (x, y + tt))
    im.save(sortie)
    print("->", sortie, im.size)


if __name__ == "__main__":
    main()
