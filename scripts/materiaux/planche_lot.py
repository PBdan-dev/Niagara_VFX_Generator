"""Planche des captures d'un lot de matériaux maîtres : python planche_lot.py <sortie.png> <img1> <titre1> <img2> <titre2> ..."""
import sys
from PIL import Image, ImageDraw, ImageFont
args = sys.argv[2:]
imgs = []
for i in range(0, len(args), 2):
    im = Image.open(args[i]).convert("RGB")
    w, h = im.size
    im = im.crop((int(w * 0.2), int(h * 0.15), int(w * 0.8), int(h * 0.85))).resize((900, int(900 * (h * 0.7) / (w * 0.6))))
    d = ImageDraw.Draw(im)
    try: f = ImageFont.truetype("arial.ttf", 28)
    except Exception: f = ImageFont.load_default()
    d.text((14, 10), args[i + 1], fill=(255, 255, 255), font=f)
    imgs.append(im)
W = 900 * 2; H = sum(im.size[1] for im in imgs[::2]) + 10
out = Image.new("RGB", (W, max(H, imgs[0].size[1])), (10, 10, 14))
y = 0
for k in range(0, len(imgs), 2):
    out.paste(imgs[k], (0, y))
    if k + 1 < len(imgs): out.paste(imgs[k + 1], (900, y))
    y += imgs[k].size[1]
out.save(sys.argv[1]); print(sys.argv[1])
