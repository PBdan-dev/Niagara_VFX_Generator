"""Planche de sequences de captures (VFX_Lab/Saved/<pfx>_<j>.txt, base64) : une ligne par prefixe.
Usage : planche_seq.py <sortie.png> <indices a,b,c> <pfx:Titre> [<pfx:Titre> ...]  (option --gif <sortie.gif> <pfx,...>)"""
import base64, io, pathlib, sys
from PIL import Image, ImageDraw
R = pathlib.Path(__file__).resolve().parent.parent
SAV = R / "VFX_Lab" / "Saved"
def img(p, j):
    s = (SAV / ("%s_%d.txt" % (p, j))).read_text().strip()
    if "," in s[:100]:
        s = s.split(",", 1)[1]
    return Image.open(io.BytesIO(base64.b64decode(s))).convert("RGB")
args = sys.argv[1:]
gif = None
if "--gif" in args:
    i = args.index("--gif"); gif = (args[i + 1], args[i + 2].split(",")); args = args[:i]
out, idx, rows = args[0], [int(x) for x in args[1].split(",")], [a.split(":", 1) for a in args[2:]]
W = 400
h0 = img(rows[0][0], idx[0])
H = int(W * h0.height / h0.width); TOP = 22
sheet = Image.new("RGB", (W * len(idx), (H + TOP) * len(rows)), (20, 20, 20))
d = ImageDraw.Draw(sheet)
for r, (p, title) in enumerate(rows):
    y0 = r * (H + TOP)
    d.text((6, y0 + 5), title, fill=(255, 220, 80))
    for c, j in enumerate(idx):
        sheet.paste(img(p, j).resize((W, H)), (c * W, y0 + TOP))
        d.text((c * W + W - 40, y0 + 5), "#%d" % j, fill=(200, 200, 200))
pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
sheet.save(out); print(out)
if gif:
    gout, pf = gif
    n = min(len([f for f in SAV.glob(p + "_*.txt") if f.stem.rsplit("_", 1)[1].isdigit()]) for p in pf)
    GW = 360; GH = int(GW * h0.height / h0.width)
    frames = []
    for j in range(n):
        fr = Image.new("RGB", (GW * len(pf), GH + 20), (20, 20, 20)); dd = ImageDraw.Draw(fr)
        for c, p in enumerate(pf):
            fr.paste(img(p, j).resize((GW, GH)), (c * GW, 20))
            dd.text((c * GW + 6, 4), dict(rows).get(p, p), fill=(255, 220, 80))
        frames.append(fr)
    frames[0].save(gout, save_all=True, append_images=frames[1:], duration=120, loop=0)
    print(gout)
