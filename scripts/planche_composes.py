"""Planche des composes : une ligne par compose, quelques captures successives (Simulate, numeros de capture).
Usage : python planche_composes.py <sortie.png> <titre> "nom|pfx|j1,j2,...|note1/note2" [...]
pfx#TQ : autre vue que SIDE. pfx@0.3 : centre du recadrage carre a 30 % de la largeur (0.5 par defaut).
Lit VFX_Lab/Saved/<pfx>_<j>_SIDE.txt. N'ecrase jamais."""
import base64, io, pathlib, sys
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parent.parent
S = R / "VFX_Lab" / "Saved"
T = 230
out = R / sys.argv[1]
if out.exists(): raise SystemExit(f"Existe deja : {out}")
lignes = [a.split("|") for a in sys.argv[3:]]
nmax = max(len(l[2].split(",")) for l in lignes)
f1 = ImageFont.truetype("segoeuib.ttf", 28); f2 = ImageFont.truetype("segoeuib.ttf", 19); f3 = ImageFont.truetype("segoeui.ttf", 15)
lab = 250; W = lab + nmax * T + 20; H = 70 + len(lignes) * (T + 30) + 10
sh = Image.new("RGB", (W, H), (22, 24, 28)); d = ImageDraw.Draw(sh)
d.text((20, 18), sys.argv[2], font=f1, fill=(235, 235, 235))
for r, (nom, pfx, js, note) in enumerate(lignes):
    y = 70 + r * (T + 30)
    d.text((16, y + 60), nom, font=f2, fill=(235, 235, 235))
    for k, t in enumerate(note.split("/")): d.text((16, y + 92 + 20 * k), t, font=f3, fill=(170, 170, 170))
    cx = float(pfx.split("@")[1]) if "@" in pfx else 0.5
    pfx = pfx.split("@")[0]
    vue = pfx.split("#")[1] if "#" in pfx else "SIDE"
    pfx = pfx.split("#")[0]
    for i, j in enumerate(js.split(",")):
        im = Image.open(io.BytesIO(base64.b64decode((S / f"{pfx}_{j}_{vue}.txt").read_text(encoding="utf-8-sig")))).convert("RGB")
        w, h = im.size
        x0 = min(max(0, int(w * cx - h / 2)), w - h)
        im = im.crop((x0, 0, x0 + h, h)).resize((T, T), Image.LANCZOS)
        sh.paste(im, (lab + i * T, y))
        d.text((lab + i * T + 6, y + T + 4), f"capture {j}", font=f3, fill=(170, 170, 170))
sh.save(out, optimize=True)
print("->", out, sh.size)
