"""Planche de comparaison de versions : une ligne par version, des moments en vue de cote + une vue 3/4.
Usage : python planche_versions.py <sortie.png> <titre> <dt> <j1,j2,...> <j_34> "nom|pfx|note" [...]
Lit VFX_Lab/Saved/<pfx>_<j>_SIDE.txt et _TQ.txt. N'ecrase jamais."""
import base64, io, pathlib, sys
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parent.parent
S = R / "VFX_Lab" / "Saved"
T = 220
def img(p, src, j):
    im = Image.open(io.BytesIO(base64.b64decode((S / f"{p}_{j}_{src}.txt").read_text(encoding="utf-8-sig")))).convert("RGB")
    w, h = im.size
    return im.crop(((w - h) // 2, 0, (w - h) // 2 + h, h)).resize((T, T), Image.LANCZOS)
out = R / sys.argv[1]
if out.exists(): raise SystemExit(f"Existe deja : {out}")
titre, dt = sys.argv[2], float(sys.argv[3]); js = [int(x) for x in sys.argv[4].split(",")]; j34 = int(sys.argv[5])
lignes = [a.split("|") for a in sys.argv[6:]]
f1 = ImageFont.truetype("segoeuib.ttf", 28); f2 = ImageFont.truetype("segoeuib.ttf", 19); f3 = ImageFont.truetype("segoeui.ttf", 15)
lab = 230; W = lab + (len(js) + 1) * T + 30; H = 70 + len(lignes) * (T + 34) + 10
sh = Image.new("RGB", (W, H), (22, 24, 28)); d = ImageDraw.Draw(sh)
d.text((20, 18), titre, font=f1, fill=(235, 235, 235))
for r, (nom, p, note) in enumerate(lignes):
    y = 70 + r * (T + 34)
    d.text((16, y + 60), nom, font=f2, fill=(235, 235, 235))
    for k, line in enumerate(note.split("/")):
        d.text((16, y + 92 + k * 20), line.strip(), font=f3, fill=(170, 170, 170))
    for k, j in enumerate(js):
        sh.paste(img(p, "SIDE", j), (lab + k * T, y)); d.text((lab + k * T + 6, y + T + 3), "cote %.2f s" % ((j + 1) * dt), font=f3, fill=(190, 190, 190))
    x = lab + len(js) * T + 12
    sh.paste(img(p, "TQ", j34), (x, y)); d.text((x + 6, y + T + 3), "3/4 %.2f s" % ((j34 + 1) * dt), font=f3, fill=(255, 170, 120))
sh.save(out, optimize=True); print("->", out, sh.size)
