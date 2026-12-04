"""Recap visuel de la nuit du 2026-12-03 : une vignette par planche, avec titre et verdict.
Usage : python recap_nuit.py <sortie.png>. N'ecrase jamais."""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parent.parent
F = R / "previews" / "final"
out = R / sys.argv[1]
if out.exists(): raise SystemExit(f"Existe deja : {out}")
items = [("1. Eau : A procedural / B cuite", "Eau_comparaison_A_B.png", "B : dense, couronne + jet ; casse si la camera monte"),
         ("2. Foudre : v3 / v4A / v4B", "Foudre_comparaison_v3_v4A_v4B.png", "v4B (DBM cuit) : la plus belle et la moins chere"),
         ("3. Feu : Pack v2 / v4A / v4B", "Feu_comparaison_Pack_v4A_v4B.png", "v4B (fluide cuit) : vraies langues, 50 particules"),
         ("4a. Briques nouvelles", "Briques_nuit.png", "anneau, colonne de lumiere, fumee sombre"),
         ("4b. Composes", "Composes_nuit.png", "5 Blueprints, test IsValid sur chaque effet")]
W, TW, TH = 1800, 880, 540
f1 = ImageFont.truetype("segoeuib.ttf", 34); f2 = ImageFont.truetype("segoeuib.ttf", 22); f3 = ImageFont.truetype("segoeui.ttf", 18)
rows = (len(items) + 1) // 2
H = 90 + rows * (TH + 90)
sh = Image.new("RGB", (W, H), (22, 24, 28)); d = ImageDraw.Draw(sh)
d.text((20, 22), "Nuit du 3 decembre 2026 : methodes A (procedural) et B (simulation cuite), puis composes", font=f1, fill=(235, 235, 235))
for i, (t, fn, v) in enumerate(items):
    x = 20 + (i % 2) * (TW + 20); y = 90 + (i // 2) * (TH + 90)
    im = Image.open(F / fn).convert("RGB"); im.thumbnail((TW, TH), Image.LANCZOS)
    sh.paste(im, (x + (TW - im.width) // 2, y + 50))
    d.text((x, y + 4), t, font=f2, fill=(235, 235, 235))
    d.text((x, y + 54 + TH), v, font=f3, fill=(240, 180, 110))
sh.save(out, optimize=True)
print("->", out, sh.size)
