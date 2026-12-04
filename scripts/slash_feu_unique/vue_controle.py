"""Assemble des captures (vue, image) en une ligne : python vue_controle.py <prefixe> <sortie relative à Test/Slash_Unique> VUE:j [VUE:j ...]"""
import base64, io, pathlib, sys
from PIL import Image, ImageDraw
R = pathlib.Path(__file__).resolve().parents[2]
SAV = R / "VFX_Lab" / "Saved"
BOX = {"TQ": (0.12, 0.10, 0.88, 0.90), "PRO": (0.05, 0.25, 0.95, 0.75), "TOP": (0.18, 0.02, 0.82, 0.98), "TQH": (0.05, 0.02, 0.95, 0.98)}
pfx, out = sys.argv[1], R / "Test" / "Slash_Unique" / sys.argv[2]
ims = []
for a in sys.argv[3:]:
    v, j = a.split(":"); j = int(j)
    s = (SAV / ("%s_%s_%d.txt" % (pfx, v, j))).read_text().strip()
    if "," in s[:100]: s = s.split(",", 1)[1]
    im = Image.open(io.BytesIO(base64.b64decode(s))).convert("RGB"); w, h = im.size; b = BOX[v]
    im = im.crop((int(b[0] * w), int(b[1] * h), int(b[2] * w), int(b[3] * h)))
    im.thumbnail((640, 640)); ImageDraw.Draw(im).text((6, 4), "%s t=%.3f" % (v, j / 30), fill=(255, 255, 255)); ims.append(im)
W = sum(i.width for i in ims); H = max(i.height for i in ims)
sh = Image.new("RGB", (W, H), (12, 12, 14)); x = 0
for i in ims: sh.paste(i, (x, 0)); x += i.width
out.parent.mkdir(parents=True, exist_ok=True); sh.save(out); print(out, sh.size)
