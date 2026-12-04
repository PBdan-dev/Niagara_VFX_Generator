"""FireSlash v2 : tête de dragon en feu cel-shadé (ComfyUI/Flux 20261203-202500-dragon-flame-toon_01 et _04) -> textures pour M_VFXC_FireToonSprite.
Convention : R = niveau (0,15 liseré noir, 0,45 rouge-orange, 0,75 orange, 1 jaune / blanc), A = silhouette (fond blanc retiré par remplissage depuis le bord,
les dents et l'œil blancs restent). Image unique 1024² (SubImageSize 1 x 1).
Sortie : textures/feu/T_DragonToon_A.png, T_DragonToon_B.png + apercu_dragon_toon.png
Usage : python dragon_toon_texture.py"""
import pathlib
import numpy as np
from PIL import Image
from scipy.ndimage import binary_fill_holes, label, gaussian_filter, binary_dilation

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path("C:/Users/pbdan/Claude_Files/Claude_Projects/Claude_ComfyUI/Output_IMG")
OUT = ROOT / "textures" / "feu"
OUT.mkdir(parents=True, exist_ok=True)

def build(name, out):
    im = np.asarray(Image.open(SRC / name).convert("RGB"), np.float32) / 255.0
    lum = im.mean(2)
    sat = im.max(2) - im.min(2)
    white = (lum > 0.9) & (sat < 0.12)
    lab, n = label(white)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border))
    fg = ~bg
    fg = binary_fill_holes(fg) & ~bg | fg
    # niveaux : liseré noir / rouge / orange / jaune-blanc
    r, g = im[..., 0], im[..., 1]
    lvl = np.where(lum < 0.22, 0.15, np.where(g < 0.42, 0.45, np.where(g < 0.68, 0.75, 1.0)))
    lvl = np.where(white & fg, 1.0, lvl)
    a = gaussian_filter(fg.astype(np.float32), 0.8)
    ys, xs = np.where(a > 0.5)
    pad = 24
    y0, y1, x0, x1 = max(ys.min() - pad, 0), min(ys.max() + pad, a.shape[0]), max(xs.min() - pad, 0), min(xs.max() + pad, a.shape[1])
    side = max(y1 - y0, x1 - x0)
    canvas_l = np.zeros((side, side), np.float32); canvas_a = np.zeros((side, side), np.float32)
    oy, ox = (side - (y1 - y0)) // 2, (side - (x1 - x0)) // 2
    canvas_l[oy:oy + y1 - y0, ox:ox + x1 - x0] = lvl[y0:y1, x0:x1]
    canvas_a[oy:oy + y1 - y0, ox:ox + x1 - x0] = a[y0:y1, x0:x1]
    L = Image.fromarray((canvas_l * 255).astype(np.uint8)).resize((1024, 1024), Image.NEAREST)
    Al = Image.fromarray((canvas_a * 255).astype(np.uint8)).resize((1024, 1024), Image.LANCZOS)
    Image.merge("RGBA", (L, L, L, Al)).save(OUT / out)
    # aperçu : rampe du matériau sur fond sombre
    l = np.asarray(L, np.float32) / 255; al = np.asarray(Al, np.float32) / 255
    f = al * (0.25 + 0.75 * l)
    cols = [(0.10, 0.008, 0.0), (0.55, 0.03, 0.005), (1.0, 0.30, 0.02), (1.0, 0.72, 0.12), (1.0, 0.96, 0.72)]
    th = [0.16, 0.45, 0.68, 0.9]
    idx = np.digitize(f, th)
    c = np.array(cols)[idx]
    m = (f > 0.06)[..., None]
    prev = np.where(m, c, 0.08)
    return Image.fromarray((np.clip(prev, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8)).resize((384, 384))

pa = build("20261203-202500-dragon-flame-toon_01.png", "T_DragonToon_A.png")
pb = build("20261203-202500-dragon-flame-toon_04.png", "T_DragonToon_B.png")
s = Image.new("RGB", (768, 384)); s.paste(pa, (0, 0)); s.paste(pb, (384, 0)); s.save(OUT / "apercu_dragon_toon.png")
print("ok")
