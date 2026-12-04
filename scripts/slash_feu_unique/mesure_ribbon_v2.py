"""Mesures ruban v2 (04/12) : python mesure_ribbon_v2.py <pfx> [j ...]
- Hauteur de profil (vue PRO : caméra 560 cm devant le centre, 50 cm de haut, tangage -5°, FOV horizontal 90°).
  Pour chaque colonne : bas des pixels de flamme = sol (z = 0) -> distance d ; haut -> z = 50 + d*tan(angle).
  On donne le max et le p90 sur les colonnes. Hypothèse : la base de chaque colonne est au sol (corps à z ~ 0).
- Part de l'arc enflammée (vue TOP : caméra à 620 cm au-dessus, FOV 90°).
  Secteurs de 5° autour du centre ; un secteur porte des flammes s'il a des pixels de flamme au-delà de 265 cm
  (projeté au sol, donc le corps, R = 250, est exclu) ; rapporté aux secteurs où le slash est présent (r > 150)."""
import base64, io, math, pathlib, sys
import numpy as np
from PIL import Image
R = pathlib.Path(__file__).resolve().parents[2]
SAV = R / "VFX_Lab" / "Saved"
def img(pfx, v, j):
    s = (SAV / ("%s_%s_%d.txt" % (pfx, v, j))).read_text().strip()
    if "," in s[:100]: s = s.split(",", 1)[1]
    return np.asarray(Image.open(io.BytesIO(base64.b64decode(s))).convert("RGB")).astype(int)
def flamme(a): return (a[:, :, 0] > 150) & (a[:, :, 0] > a[:, :, 2] + 60)
def profil(pfx, j):
    a = img(pfx, "PRO", j); h, w, _ = a.shape; f = w / 2; cy = h / 2; m = flamme(a); zs = []; clip = False
    for x in range(0, w, 4):
        yy = np.nonzero(m[:, x])[0]
        if len(yy) < 3: continue
        bas = math.atan((yy.max() - cy) / f) + math.radians(5)
        if bas <= math.radians(0.5): continue
        d = 50 / math.tan(bas); haut = math.radians(5) - math.atan((yy.min() - cy) / f)
        zs.append(50 + d * math.tan(haut)); clip |= yy.min() <= 1
    if not zs: return None
    return round(max(zs)), round(float(np.percentile(zs, 90))), clip
def arc(pfx, j):
    a = img(pfx, "TOP", j); h, w, _ = a.shape; f = w / 2; m = flamme(a)
    ys, xs = np.nonzero(m); r = np.hypot(xs - w / 2, ys - h / 2) * 620 / f
    ang = (np.degrees(np.arctan2(ys - h / 2, xs - w / 2)) // 5).astype(int)
    pres = set(ang[r > 150]); fl = set(ang[r > 265])
    return len(fl & pres), len(pres), round(100 * len(fl & pres) / max(1, len(pres)))
pfx = sys.argv[1]; js = [int(x) for x in sys.argv[2:]] or [5, 8]
for j in js:
    print("%s j=%d t=%.3f  profil (max, p90, coupé en haut) = %s   arc enflammé (secteurs, présents, %%) = %s" % (pfx, j, j / 30, profil(pfx, j), arc(pfx, j)))
