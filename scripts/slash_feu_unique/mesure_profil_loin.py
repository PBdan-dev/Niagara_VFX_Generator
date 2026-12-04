"""Hauteur de profil (04/12, ruban v2) sur capture quasi orthographique : caméra à 3000 cm, z = 75, tangage 0, FOV horizontal 90°.
python mesure_profil_loin.py <pfx> j [j ...]  (captures <pfx>_PROF_<j>). Échelle : f / 3000 px par cm (±10 % selon la profondeur, rayon ~320 cm).
Sortie : z du bas et du haut des pixels de flamme, hauteur totale, p90 des sommets par colonne ; recadrage agrandi dans _a_supprimer."""
import base64, io, pathlib, sys
import numpy as np
from PIL import Image
R = pathlib.Path(__file__).resolve().parents[2]
for j in sys.argv[2:]:
    s = (R / "VFX_Lab" / "Saved" / ("%s_PROF_%s.txt" % (sys.argv[1], j))).read_text().strip()
    if "," in s[:100]: s = s.split(",", 1)[1]
    im = Image.open(io.BytesIO(base64.b64decode(s))).convert("RGB"); a = np.asarray(im).astype(int); h, w, _ = a.shape
    k = (w / 2) / 3000; cy = h / 2
    m = (a[:, :, 0] > 150) & (a[:, :, 0] > a[:, :, 2] + 60)
    ys, xs = np.nonzero(m)
    if len(ys) == 0: print(j, "vide"); continue
    z = lambda r: 75 + (cy - r) / k
    tops = [z(np.nonzero(m[:, x])[0].min()) for x in range(xs.min(), xs.max() + 1) if m[:, x].any()]
    print("%s j=%s : bas %.0f cm, haut %.0f cm, hauteur %.0f cm, p90 sommets %.0f cm, largeur %.0f cm" % (sys.argv[1], j, z(ys.max()), z(ys.min()), (ys.max() - ys.min()) / k, np.percentile(tops, 90), (xs.max() - xs.min()) / k))
    im.crop((xs.min() - 20, ys.min() - 20, xs.max() + 20, ys.max() + 20)).resize(((xs.max() - xs.min() + 40) * 4, (ys.max() - ys.min() + 40) * 4)).save(R / "_a_supprimer" / ("prof_loin_%s_%s.png" % (sys.argv[1], j)))
