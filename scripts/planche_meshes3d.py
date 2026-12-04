"""Planche des vignettes de meshes (VFX_Lab/Saved/m3d/*.txt, base64 PNG) -> previews/meshes3d/.

Usage : python planche_meshes3d.py <sortie.png> [filtre1,filtre2,...] [colonnes] [dossier Saved, defaut m3d]
Chaque case : vignette + nom court + pack. Decode aussi chaque PNG dans previews/meshes3d/vignettes/.
"""
import base64, io, pathlib, sys
from PIL import Image, ImageDraw, ImageFont

RACINE = pathlib.Path(__file__).resolve().parent.parent
SRC = RACINE / "VFX_Lab" / "Saved" / (sys.argv[4] if len(sys.argv) > 4 else "m3d")
OUT = RACINE / "previews" / "meshes3d"
VIG = OUT / ("vignettes_" + (sys.argv[4] if len(sys.argv) > 4 else "m3d"))
VIG.mkdir(parents=True, exist_ok=True)

sortie = OUT / sys.argv[1]
filtres = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] else []
cols = int(sys.argv[3]) if len(sys.argv) > 3 else 10

fichiers = sorted(SRC.glob("*.txt"))
if filtres:
    fichiers = [f for f in fichiers if any(x.lower() in f.stem.lower() for x in filtres)]
T = 160
try:
    font = ImageFont.truetype("arial.ttf", 11)
except OSError:
    font = ImageFont.load_default()
rows = (len(fichiers) + cols - 1) // cols
planche = Image.new("RGB", (cols * T, rows * (T + 28)), (40, 40, 40))
d = ImageDraw.Draw(planche)
for i, f in enumerate(fichiers):
    data = base64.b64decode(f.read_text(encoding="utf-8-sig"))
    im = Image.open(io.BytesIO(data)).convert("RGB")
    png = VIG / (f.stem + ".png")
    w, h = im.size
    if w != h:  # capture de viewport 16:9 : carre central, un peu resserre
        c = int(min(w, h) * 0.8)
        im = im.crop(((w - c) // 2, (h - c) // 2, (w + c) // 2, (h + c) // 2))
    im.save(png)  # vignette derivee du .txt courant
    im = im.resize((T, T))
    x, y = (i % cols) * T, (i // cols) * (T + 28)
    planche.paste(im, (x, y))
    parts = f.stem.split("__")
    d.text((x + 3, y + T + 1), parts[-1].replace('SM_VFX_', '')[:28], fill=(255, 255, 255), font=font)
    d.text((x + 3, y + T + 14), parts[0][:26], fill=(170, 170, 170), font=font)
planche.save(sortie)
print(sortie, len(fichiers))
