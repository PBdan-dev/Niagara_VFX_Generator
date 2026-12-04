"""Brief 4 (finition) du slash unique : jeu final dans Test/Slash_Unique/captures_final/ (planche 8 instants, GIF 3 vues, GIF seed 7,
GIF Mirror = -1, GIF ArcAngle = 180, série frames_ref/f_00..f_17 en 3/4 de t = 0 à 0,567 s par pas de 1/30 s).
Usage : python planche_final.py [crop|full] [prefixe]"""
import base64, io, pathlib, sys
from PIL import Image, ImageDraw
R = pathlib.Path(__file__).resolve().parents[2]
SAV = R / "VFX_Lab" / "Saved"
OUT = R / "Test" / "Slash_Unique" / "captures_final"
OUT.mkdir(parents=True, exist_ok=True)
VUES = {"TQ": "3/4 (17°)", "TOP": "dessus", "PRO": "profil"}
# recadrage (fractions de l'image) par vue
BOX = {"TQ": (0.12, 0.10, 0.88, 0.90), "TOP": (0.18, 0.02, 0.82, 0.98), "PRO": (0.10, 0.25, 0.90, 0.75)}
N = 22
PFX = sys.argv[2] if len(sys.argv) > 2 else "slbf"
TEMPS = [0.03, 0.07, 0.10, 0.15, 0.25, 0.35, 0.45, 0.55]
def load(v, j):
    s = (SAV / (PFX + "_%s_%d.txt" % (v, j))).read_text().strip()
    if "," in s[:100]:
        s = s.split(",", 1)[1]
    return Image.open(io.BytesIO(base64.b64decode(s))).convert("RGB")
def crop(im, v):
    if len(sys.argv) > 1 and sys.argv[1] == "full":
        return im
    w, h = im.size; b = BOX[v]
    return im.crop((int(b[0] * w), int(b[1] * h), int(b[2] * w), int(b[3] * h)))
for v in VUES:
    frames = []
    for j in range(N):
        im = crop(load(v, j), v)
        (OUT / "frames").mkdir(exist_ok=True)
        im.save(OUT / "frames" / ("%s_%02d.png" % (v, j)))
        g = im.copy(); g.thumbnail((480, 480))
        ImageDraw.Draw(g).text((6, 6), "%s  t = %.3f s" % (VUES[v], j / 30), fill=(255, 255, 255))
        frames.append(g)
    frames[0].save(OUT / ("SlashFinal_%s.gif" % v), save_all=True, append_images=frames[1:], duration=100, loop=0)
# planche : 8 instants x 3 vues
W = 260
rows = []
for v in VUES:
    row = []
    for t in TEMPS:
        j = min(N - 1, int(t * 30 + 0.5))
        im = crop(load(v, j), v); H = int(W * im.height / im.width)
        im = im.resize((W, H)); ImageDraw.Draw(im).text((5, 4), "t=%.3f" % (j / 30), fill=(255, 255, 255))
        row.append(im)
    rows.append((v, row))
TOP = 18
Ht = sum(r[1][0].height + TOP for r in rows)
sheet = Image.new("RGB", (W * len(TEMPS), Ht), (12, 12, 14)); d = ImageDraw.Draw(sheet); y = 0
for v, row in rows:
    d.text((6, y + 3), VUES[v], fill=(255, 200, 80)); y += TOP
    for i, im in enumerate(row):
        sheet.paste(im, (i * W, y))
    y += row[0].height
sheet.save(OUT / "SlashFinal_planche_8_instants.png")
print("ok", OUT)
# GIF 3/4 supplémentaire avec User.Seed = 7 (captures <PFX>s7_TQ_<j>)
PFX = PFX + "s7"
fr = []
for j in range(N):
    g = crop(load("TQ", j), "TQ"); g.thumbnail((480, 480))
    ImageDraw.Draw(g).text((6, 6), "3/4 seed 7  t = %.3f s" % (j / 30), fill=(255, 255, 255)); fr.append(g)
fr[0].save(OUT / "SlashFinal_TQ_seed7.gif", save_all=True, append_images=fr[1:], duration=100, loop=0)
print("ok seed7")
# GIF 3/4 avec User.Mirror = -1 et avec User.ArcAngle = 180 (captures <PFX>mir_TQ_<j>, <PFX>a180_TQ_<j>)
BASE = PFX[:-2]
for suf, nom, lab in (("mir", "SlashFinal_TQ_mirror.gif", "Mirror -1"), ("a180", "SlashFinal_TQ_arc180.gif", "ArcAngle 180")):
    PFX = BASE + suf; fr = []
    for j in range(N):
        g = crop(load("TQ", j), "TQ"); g.thumbnail((480, 480))
        ImageDraw.Draw(g).text((6, 6), "3/4 %s  t = %.3f s" % (lab, j / 30), fill=(255, 255, 255)); fr.append(g)
    fr[0].save(OUT / nom, save_all=True, append_images=fr[1:], duration=100, loop=0)
    print("ok", suf)
# Série de référence : 18 images 3/4 (recadrage TQ, pleine résolution), f_00 = t 0 ... f_17 = t 17/30
PFX = BASE; (OUT / "frames_ref").mkdir(exist_ok=True)
for j in range(18):
    crop(load("TQ", j), "TQ").save(OUT / "frames_ref" / ("f_%02d.png" % j))
print("ok frames_ref")
