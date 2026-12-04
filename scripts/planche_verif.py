"""Planche des captures de verification apres rangement (VFX_Lab/Saved/verif_<i>.txt, base64) -> previews/final/Verif_rangement_composes.png"""
import base64, io, pathlib
from PIL import Image, ImageDraw
R = pathlib.Path(__file__).resolve().parent.parent
NOMS = ["Campfire", "ChainLightning", "ElectricBlast", "FireExplosion", "FireSlash", "Fireball", "HealSpell",
        "MagicCircle", "Meteor", "PortalOpen", "Summon", "WaterImpact", "TrailDemo"]
W, H, COL = 320, 180, 5
rows = (len(NOMS) + COL - 1) // COL
sheet = Image.new("RGB", (W * COL, H * rows), "black")
d = ImageDraw.Draw(sheet)
for i, n in enumerate(NOMS):
    s = (R / "VFX_Lab" / "Saved" / ("verif_%d.txt" % i)).read_text().strip()
    if "," in s[:100]:
        s = s.split(",", 1)[1]
    im = Image.open(io.BytesIO(base64.b64decode(s))).convert("RGB")
    im.thumbnail((W, H))
    x, y = (i % COL) * W, (i // COL) * H
    sheet.paste(im, (x, y))
    d.text((x + 5, y + 5), n, fill="yellow")
out = R / "previews" / "final" / "Verif_rangement_composes.png"
sheet.save(out)
print(out)
