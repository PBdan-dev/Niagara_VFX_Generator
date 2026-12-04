"""Test « ruban continu » (04/12) : planches et GIF dans Test/Slash_Unique/captures_ribbon/.
Usage : python planche_ribbon.py cmp [pfx] [suffixe] -> planche comparative (Single / rb0 / rbE / rbEG) à j = 5 et 8, 4 vues
        (pfx des variantes Ribbon : cmp_ = essai 1 flanc 35° + Glow 0,6 ; cmp2_ = essai 2 flanc 45° + Glow 0,2 ; Single toujours cmp_single)
        python planche_ribbon.py full <pfx> <nom>   -> planche 8 instants x 4 vues + GIF TQ et TQH (captures <pfx>_<VUE>_<j>, j = 0..21)"""
import base64, io, pathlib, sys
from PIL import Image, ImageDraw
R = pathlib.Path(__file__).resolve().parents[2]
SAV = R / "VFX_Lab" / "Saved"
OUT = R / "Test" / "Slash_Unique" / "captures_ribbon"
OUT.mkdir(parents=True, exist_ok=True)
VUES = {"TQ": "3/4 (17°)", "TQH": "3/4 haute (45°, +60°)", "TOP": "dessus", "PRO": "profil"}
BOX = {"TQ": (0.08, 0.08, 0.92, 0.92), "TQH": (0.05, 0.02, 0.95, 0.98), "TOP": (0.0, 0.0, 1.0, 1.0), "PRO": (0.04, 0.22, 0.96, 0.78)}
LAB = {"single": "Single (actuel)", "rb0": "Ribbon brut", "rbE": "Ribbon + EdgeFade", "rbEG": "Ribbon + EdgeFade + Glow"}
def load(pfx, v, j):
    s = (SAV / ("%s_%s_%d.txt" % (pfx, v, j))).read_text().strip()
    if "," in s[:100]: s = s.split(",", 1)[1]
    im = Image.open(io.BytesIO(base64.b64decode(s))).convert("RGB"); w, h = im.size; b = BOX[v]
    return im.crop((int(b[0] * w), int(b[1] * h), int(b[2] * w), int(b[3] * h)))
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
if sys.argv[1] == "cmp":
    PX = sys.argv[2] if len(sys.argv) > 2 else "cmp_"; SUF = sys.argv[3] if len(sys.argv) > 3 else ""
    W = 300
    for j in (5, 8):
        rows = []
        for v in VUES:
            rows.append(("%s  t = %.3f s" % (VUES[v], j / 30), [tile(load(("cmp_" if k == "single" else PX) + k, v, j), W, LAB[k]) for k in LAB]))
        grid(rows, W, OUT / ("comparatif%s_t%03d.png" % (SUF, round(j / 30 * 1000))))
else:
    pfx, nom = sys.argv[2], sys.argv[3]
    TEMPS = [0.03, 0.07, 0.10, 0.15, 0.25, 0.35, 0.45, 0.55]
    W = 260; rows = []
    for v in VUES:
        rows.append((VUES[v], [tile(load(pfx, v, min(21, int(t * 30 + 0.5))), W, "t=%.3f" % (min(21, int(t * 30 + 0.5)) / 30)) for t in TEMPS]))
    grid(rows, W, OUT / ("%s_planche_8_instants.png" % nom))
    for v in ("TQ", "TQH"):
        fr = []
        for j in range(22):
            g = load(pfx, v, j); g.thumbnail((560, 560))
            ImageDraw.Draw(g).text((6, 6), "%s  t = %.3f s" % (VUES[v], j / 30), fill=(255, 255, 255)); fr.append(g)
        fr[0].save(OUT / ("%s_%s.gif" % (nom, v)), save_all=True, append_images=fr[1:], duration=100, loop=0)
        print("gif", v)
