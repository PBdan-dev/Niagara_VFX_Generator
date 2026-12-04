"""Planche de contrôle du brief 2b : python controle_b2b.py <prefixe> <sortie.png> [j1 j2 ...]
Assemble les captures TQ puis PRO des images j (défaut 6 et 12), recadrées, en une ligne par vue."""
import base64, io, pathlib, sys
from PIL import Image, ImageDraw
R = pathlib.Path(__file__).resolve().parents[2]
SAV = R / "VFX_Lab" / "Saved"
PFX, OUT = sys.argv[1], R / "Test" / "Slash_Unique" / sys.argv[2]
JS = [int(x) for x in sys.argv[3:]] or [6, 12]
BOX = {"TQ": (0.12, 0.10, 0.88, 0.90), "PRO": (0.05, 0.25, 0.95, 0.75)}
def load(v, j):
    s = (SAV / ("%s_%s_%d.txt" % (PFX, v, j))).read_text().strip()
    if "," in s[:100]: s = s.split(",", 1)[1]
    im = Image.open(io.BytesIO(base64.b64decode(s))).convert("RGB"); w, h = im.size; b = BOX[v]
    return im.crop((int(b[0] * w), int(b[1] * h), int(b[2] * w), int(b[3] * h)))
ims = [[load(v, j) for j in JS] for v in BOX]
W = max(i.width for r in ims for i in r); H = sum(r[0].height for r in ims)
sh = Image.new("RGB", (W * len(JS), H), (12, 12, 14)); d = ImageDraw.Draw(sh); y = 0
for v, r in zip(BOX, ims):
    for k, im in enumerate(r):
        sh.paste(im, (k * W, y)); d.text((k * W + 6, y + 4), "%s t=%.3f" % (v, JS[k] / 30), fill=(255, 255, 255))
    y += r[0].height
OUT.parent.mkdir(parents=True, exist_ok=True)
sh.save(OUT); print(OUT, sh.size)
