"""(Copie pour le test ruban, 04/12 : sans masque de boîte filaire, les captures sont faites avec ShowFlag.Volumes 0.)
Mesure approximative de la hauteur des flammes sur une capture de profil (vue PRO).
Usage : python mesure_hauteur.py <prefixe> <j> [<prefixe_ref> <j_ref>]
Échelle : la largeur éclairée de l'arc sur la capture de référence (arc entier, défaut même capture) vaut 600 cm
(arc OBJ en Y de −300 à +300). La base est la ligne de l'arc (rangée la plus remplie)."""
import base64, io, pathlib, sys
import numpy as np
from PIL import Image
R = pathlib.Path(__file__).resolve().parents[2]
SAV = R / "VFX_Lab" / "Saved"
def load(p, j):
    s = (SAV / ("%s_PRO_%d.txt" % (p, j))).read_text().strip()
    if "," in s[:100]: s = s.split(",", 1)[1]
    return np.asarray(Image.open(io.BytesIO(base64.b64decode(s))).convert("RGB")).astype(int)
def mask(a):
    # flammes : rouge dominant et assez lumineux ; exclut le fond et la boîte filaire fine (on filtre par colonnes plus loin)
    return (a[..., 0] > 90) & (a[..., 0] > a[..., 2] + 50)
p, j = sys.argv[1], int(sys.argv[2])
pr, jr = (sys.argv[3], int(sys.argv[4])) if len(sys.argv) > 4 else (p, j)
# boîte filaire : masque pris sur une image vide (slb2 j=21, tout est éteint), dilaté de 3 px
bd = np.zeros_like(mask(load(p, j)))
m = mask(load(p, j)) & ~bd; mr = mask(load(pr, jr)) & ~bd
H, W = m.shape
cols = np.where(mr.sum(0) > 2)[0]
pxcm = (cols.max() - cols.min()) / 600.0
rows = m.sum(1); base = int(np.argmax(rows))
tops = []
for x in range(W):
    ys = np.where(m[:base, x])[0]
    if len(ys) > 3: tops.append(base - ys.min())
tops = np.array(tops) / pxcm
print("px/cm %.3f  base y=%d  colonnes %d" % (pxcm, base, len(tops)))
if len(tops):
    print("hauteur (cm) : médiane %.0f  p90 %.0f  max %.0f" % (np.median(tops), np.percentile(tops, 90), tops.max()))
