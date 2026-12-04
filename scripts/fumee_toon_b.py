"""FireSlash v3 : variante de la fumée cel (T_SmokeToon_B_4x4) : R = 1 partout dans la silhouette, pour qu'avec une teinte
grise (0,14 / 0,145 / 0,19) le matériau feu donne un gris uni + liseré sombre (au lieu de bords orangés).
Source : textures/feu/T_SmokeToon_4x4.png (scripts/toon_formes_textures.py). Usage : python fumee_toon_b.py"""
import pathlib
import numpy as np
from PIL import Image
D = pathlib.Path(__file__).resolve().parent.parent / "textures" / "feu"
im = np.asarray(Image.open(D / "T_SmokeToon_4x4.png").convert("RGBA")).copy()
a = im[..., 3]
r = np.where(im[..., 0] >= 190, 255, 225).astype(np.uint8)   # cœur 1, bord 0,88 (même palier final)
r = np.where(a > 0, r, 0)
out = np.dstack([r, r, r, a])
Image.fromarray(out, "RGBA").save(D / "T_SmokeToon_B_4x4.png")
print("ok")
