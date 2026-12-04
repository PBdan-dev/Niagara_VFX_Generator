"""Convertit un atlas gris (L) en RGBA : RGB = A = masque (le materiau lit le masque dans l'alpha).
Usage : python atlas_rgba.py <entree.png> <sortie.png> [noir=0]   (n'ecrase jamais)
noir : valeurs <= noir mises a zero, le reste re-etale sur 0..255 (supprime le bruit du fond soustrait)."""
import sys, pathlib
from PIL import Image
src, dst = map(pathlib.Path, sys.argv[1:3])
noir = int(sys.argv[3]) if len(sys.argv) > 3 else 0
if dst.exists(): raise SystemExit(f"Existe deja : {dst}")
m = Image.open(src).convert("L")
if noir:
    m = m.point([0 if v <= noir else round((v - noir) * 255 / (255 - noir)) for v in range(256)])
Image.merge("RGBA", (m, m, m, m)).save(dst, optimize=True)
print("->", dst, dst.stat().st_size // 1024, "Ko")
