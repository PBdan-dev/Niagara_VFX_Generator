"""Ruban v2 (04/12) : planches et GIF dans Test/Slash_Unique/captures_ribbon_v2/.
python planche_ribbon_v2.py  -> comparatif Single / Ribbon v2 / Ribbon v2 + Glow (essai recoupé) à t = 0,167 et 0,267, 4 vues
                                + profil lointain (caméra 30 m) ; planche 8 instants 3/4 et 3/4 haute ; GIF 3/4, 3/4 haute, profil.
Captures : cmp_single_* (Single), v2e_* (Ribbon v2 retenu, Glow coupé), v2g_* (essai Glow corps seul 0,25)."""
import base64, io, pathlib
from PIL import Image, ImageDraw
R = pathlib.Path(__file__).resolve().parents[2]
SAV = R / "VFX_Lab" / "Saved"
OUT = R / "Test" / "Slash_Unique" / "captures_ribbon_v2"
OUT.mkdir(parents=True, exist_ok=True)
VUES = {"TQ": "3/4 (17 deg)", "TQH": "3/4 haute (45 deg, +60 deg)", "TOP": "dessus", "PRO": "profil", "PROF": "profil lointain (30 m, mesure)"}
BOX = {"TQ": (0.08, 0.0, 0.92, 0.92), "TQH": (0.05, 0.02, 0.95, 0.98), "TOP": (0.0, 0.0, 1.0, 1.0), "PRO": (0.04, 0.0, 0.96, 0.78), "PROF": (0.40, 0.40, 0.60, 0.56)}
LAB = {"cmp_single": "Single (V3)", "v2e": "Ribbon v2", "v2g": "Ribbon v2 + Glow (essai, recoupe)"}
def load(pfx, v, j):
    s = (SAV / ("%s_%s_%d.txt" % (pfx, v, j))).read_text().strip()
    if "," in s[:100]: s = s.split(",", 1)[1]
    im = Image.open(io.BytesIO(base64.b64decode(s))).convert("RGB"); w, h = im.size; b = BOX[v]
    return im.crop((int(b[0] * w), int(b[1] * h), int(b[2] * w), int(b[3] * h)))
def blank(v): return Image.new("RGB", load("v2e", v, 8).size, (12, 12, 14))
def tile(im, W, txt):
    im = im.resize((W, int(W * im.height / im.width))); ImageDraw.Draw(im).text((5, 4), txt, fill=(255, 255, 255)); return im
def grid(rows, W, path, head=18):
    H = sum(r[1][0].height + head for r in rows); n = max(len(r[1]) for r in rows)
    sh = Image.new("RGB", (W * n, H), (12, 12, 14)); d = ImageDraw.Draw(sh); y = 0
    for lab, ims in rows:
        d.text((6, y + 3), lab, fill=(255, 200, 80)); y += head
        for i, im in enumerate(ims): sh.paste(im, (i * W, y))
        y += ims[0].height
    sh.save(path); print(path, sh.size)
W = 420
for j in (5, 8):
    rows = []
    for v in VUES:
        ims = []
        for k in LAB:
            try: ims.append(tile(load(k, v, j), W, LAB[k]))
            except FileNotFoundError: ims.append(tile(blank(v), W, LAB[k] + " : non capture"))
        rows.append(("%s  t = %.3f s" % (VUES[v], j / 30), ims))
    grid(rows, W, OUT / ("comparatif_single_vs_ribbon_v2_t%03d.png" % round(j / 30 * 1000)))
TEMPS = [0.03, 0.07, 0.10, 0.15, 0.25, 0.35, 0.45, 0.55]
rows = []
for v in ("TQ", "TQH"):
    rows.append((VUES[v], [tile(load("v2e", v, min(21, int(t * 30 + 0.5))), 300, "t=%.3f" % (min(21, int(t * 30 + 0.5)) / 30)) for t in TEMPS]))
grid(rows, 300, OUT / "ribbon_v2_planche_8_instants.png")
for v in ("TQ", "TQH", "PRO"):
    fr = []
    for j in range(22):
        g = load("v2e", v, j); g.thumbnail((640, 640))
        ImageDraw.Draw(g).text((6, 6), "Ribbon v2  %s  t = %.3f s" % (VUES[v], j / 30), fill=(255, 255, 255)); fr.append(g)
    fr[0].save(OUT / ("ribbon_v2_%s.gif" % v), save_all=True, append_images=fr[1:], duration=100, loop=0); print("gif", v)
