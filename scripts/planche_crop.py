"""Planche recadree sur l'effet (centre de l'image) : une ligne par prefixe, captures VFX_Lab/Saved/<pfx>_<j>.txt.
Usage : planche_crop.py <sortie.png> <indices a,b,c> <pfx:Titre> [...] [--gif <sortie.gif> <pfx,pfx>] [--dt 0.1] [--box x0,y0,x1,y1]"""
import base64, io, pathlib, sys
from PIL import Image, ImageDraw
R = pathlib.Path(__file__).resolve().parent.parent
SAV = R / "VFX_Lab" / "Saved"
BOX = (0.36, 0.05, 0.70, 0.98)  # fraction de l'image : gauche, haut, droite, bas
def img(p, j):
    s = (SAV / ("%s_%d.txt" % (p, j))).read_text().strip()
    if "," in s[:100]:
        s = s.split(",", 1)[1]
    im = Image.open(io.BytesIO(base64.b64decode(s))).convert("RGB")
    w, h = im.size
    return im.crop((int(BOX[0] * w), int(BOX[1] * h), int(BOX[2] * w), int(BOX[3] * h)))
args = sys.argv[1:]
if "--box" in args:
    i = args.index("--box"); BOX = tuple(float(v) for v in args[i + 1].split(",")); args = args[:i] + args[i + 2:]
gif = None; dt = 0.1
if "--dt" in args:
    i = args.index("--dt"); dt = float(args[i + 1]); args = args[:i] + args[i + 2:]
if "--gif" in args:
    i = args.index("--gif"); gif = (args[i + 1], args[i + 2].split(",")); args = args[:i]
out, idx, rows = args[0], [int(x) for x in args[1].split(",")], [a.split(":", 1) for a in args[2:]]
W = 240
h0 = img(rows[0][0], idx[0]); H = int(W * h0.height / h0.width); TOP = 20
sheet = Image.new("RGB", (W * len(idx), (H + TOP) * len(rows)), (20, 20, 20))
d = ImageDraw.Draw(sheet)
for r, (p, title) in enumerate(rows):
    y0 = r * (H + TOP)
    d.text((6, y0 + 4), title, fill=(255, 220, 80))
    for c, j in enumerate(idx):
        sheet.paste(img(p, j).resize((W, H)), (c * W, y0 + TOP))
        d.text((c * W + W - 52, y0 + TOP + 4), "%.1f s" % (j * dt), fill=(255, 255, 255))
pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
sheet.save(out); print(out)
if gif:
    gout, pf = gif
    n = min(len([f for f in SAV.glob(p + "_*.txt") if f.stem.rsplit("_", 1)[1].isdigit()]) for p in pf)
    GW = 300; GH = int(GW * h0.height / h0.width)
    frames = []
    for j in range(n):
        fr = Image.new("RGB", (GW * len(pf), GH + 20), (20, 20, 20)); dd = ImageDraw.Draw(fr)
        for c, p in enumerate(pf):
            fr.paste(img(p, j).resize((GW, GH)), (c * GW, 20))
            dd.text((c * GW + 6, 4), dict(rows).get(p, p), fill=(255, 220, 80))
        dd.text((GW * len(pf) - 50, 4), "%.1f s" % (j * dt), fill=(255, 255, 255))
        frames.append(fr)
    frames[0].save(gout, save_all=True, append_images=frames[1:], duration=100, loop=0)
    print(gout)
