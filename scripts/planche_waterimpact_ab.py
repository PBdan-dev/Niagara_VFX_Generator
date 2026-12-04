"""Planche avant/apres de BP_VFXC_WaterImpact (B2 -> A2) a partir de VFX_Lab/Saved/wi_<av|ap>_<j>_<SIDE|TOP>.txt.
Usage : planche_waterimpact_ab.py <sortie.png> <indices separes par des virgules>
Lignes : avant de cote, apres de cote, avant de dessus, apres de dessus. Croix rouge = position de l'acteur (centre)."""
import base64, io, pathlib, sys
from PIL import Image, ImageDraw
R = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1])
idx = [int(x) for x in sys.argv[2].split(",")]
W, H, TOPH = 400, 149, 22  # captures 3051 x 1135
rows = [("av", "SIDE", "AVANT (B2) - cote"), ("ap", "SIDE", "APRES (A2) - cote"),
        ("av", "TOP", "AVANT (B2) - dessus"), ("ap", "TOP", "APRES (A2) - dessus")]
sheet = Image.new("RGB", (W * len(idx), (H + TOPH) * len(rows)), (20, 20, 20))
d = ImageDraw.Draw(sheet)
for r, (k, v, lab) in enumerate(rows):
    y0 = r * (H + TOPH)
    d.text((6, y0 + 5), lab, fill=(255, 220, 80))
    for c, j in enumerate(idx):
        s = (R / "VFX_Lab" / "Saved" / ("wi_%s_%d_%s.txt" % (k, j, v))).read_text().strip()
        if "," in s[:100]:
            s = s.split(",", 1)[1]
        im = Image.open(io.BytesIO(base64.b64decode(s))).convert("RGB").resize((W, H))
        x = c * W
        sheet.paste(im, (x, y0 + TOPH))
        d.text((x + W - 40, y0 + 5), "#%d" % j, fill=(200, 200, 200))
        if v == "TOP":  # acteur au centre de l'image en vue de dessus
            cx, cy = x + W // 2, y0 + TOPH + H // 2
            d.line((cx - 6, cy, cx + 6, cy), fill=(255, 0, 0)); d.line((cx, cy - 6, cx, cy + 6), fill=(255, 0, 0))
out.parent.mkdir(parents=True, exist_ok=True)
sheet.save(out)
print(out)
