"""Planche 2x2 A contre B : lignes = exemples, colonnes = pistes ; chaque case = bande de moments (vue de cote)
plus une vignette 3/4 en fin de bande. Usage : python planche_ab.py <sortie.png> <titre>
  puis des lignes 'nom|pfxA|pfxB|dt|j1,j2,j3,j4' passees en arguments. N'ecrase jamais."""
import base64, io, pathlib, sys
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parent.parent
S = R / "VFX_Lab" / "Saved"
T = 230
def img(p, src, j):
    im = Image.open(io.BytesIO(base64.b64decode((S / f"{p}_{j}_{src}.txt").read_text(encoding="utf-8-sig")))).convert("RGB")
    w, h = im.size
    return im.crop(((w - h) // 2, 0, (w - h) // 2 + h, h)).resize((T, T), Image.LANCZOS)
def main():
    out = R / sys.argv[1]
    if out.exists(): raise SystemExit(f"Existe deja : {out}")
    titre = sys.argv[2]; lignes = [a.split("|") for a in sys.argv[3:]]
    f1 = ImageFont.truetype("segoeuib.ttf", 30); f2 = ImageFont.truetype("segoeuib.ttf", 20); f3 = ImageFont.truetype("segoeui.ttf", 16)
    nb = len(lignes[0][4].split(",")) + 1
    cw = nb * T + 10; hh = 70; lab = 215
    W = lab + 2 * cw + 30; H = hh + 40 + len(lignes) * (T + 50)
    sh = Image.new("RGB", (W, H), (22, 24, 28)); d = ImageDraw.Draw(sh)
    d.text((20, 18), titre, font=f1, fill=(235, 235, 235))
    for c, t in enumerate(["A : procedural temps reel", "B : simulation dense cuite en flipbook"]):
        d.text((lab + c * (cw + 10), hh), t, font=f2, fill=(150, 200, 255) if c == 0 else (255, 200, 140))
    for r, (nom, pa, pb, dt, js) in enumerate(lignes):
        y = hh + 40 + r * (T + 50)
        d.text((16, y + T // 2 - 12), nom, font=f2, fill=(235, 235, 235))
        js = [int(x) for x in js.split(",")]
        for c, p in enumerate((pa, pb)):
            x0 = lab + c * (cw + 10)
            for k, j in enumerate(js):
                sh.paste(img(p, "SIDE", j), (x0 + k * T, y)); d.text((x0 + k * T + 6, y + T + 4), "cote %.2f s" % ((j + 1) * float(dt)), font=f3, fill=(190, 190, 190))
            k = len(js); sh.paste(img(p, "TQ", js[1]), (x0 + k * T + 10, y)); d.text((x0 + k * T + 16, y + T + 4), "3/4 %.2f s" % ((js[1] + 1) * float(dt)), font=f3, fill=(255, 170, 120))
    sh.save(out, optimize=True); print("->", out, sh.size)
main()
