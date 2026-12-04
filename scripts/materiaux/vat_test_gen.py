"""Données de test du matériau maître 13 (lecture de VAT), convention du générateur :
- mesh : chaque sommet porte son index dans UV0.x = (i+0.5)/N (V = 0.5) ; un 2e canal UV n'est pas possible en .obj ;
- texture position : largeur N (un pixel par sommet), hauteur F (une ligne par image), RGB = décalage par rapport au repos,
  ramené dans [0,1] avec les bornes Bmin/Bmax (cm) : offset = Bmin + rgb*(Bmax-Bmin). PNG 8 bits, sans sRGB, filtre Nearest.
Sortie : meshes/SM_VFXM_VATTest_Grid.obj, textures/vat/T_VFXM_VATTest_Pos.png (+ .json des bornes)."""
import math, json, pathlib
import numpy as np
from PIL import Image
R = pathlib.Path(r"C:\Users\pbdan\Claude_Files\Claude_Projects\Niagara VFX Creator")
NX = NY = 16; TAILLE = 200.0; F = 32; BMIN, BMAX = -40.0, 40.0
pts = [((ix / (NX - 1) - 0.5) * TAILLE, (iy / (NY - 1) - 0.5) * TAILLE) for iy in range(NY) for ix in range(NX)]
N = len(pts)
lignes = ["# grille VAT de test, index de sommet dans u"]
for (x, y) in pts:
    lignes.append("v %.4f %.4f 0" % (x, y))
for i in range(N):
    lignes.append("vt %.6f 0.5" % ((i + 0.5) / N))
lignes.append("vn 0 0 1")
for iy in range(NY - 1):
    for ix in range(NX - 1):
        a = iy * NX + ix + 1; b = a + 1; c = a + NX; d = c + 1
        lignes.append("f %d/%d/1 %d/%d/1 %d/%d/1" % (a, a, b, b, d, d))
        lignes.append("f %d/%d/1 %d/%d/1 %d/%d/1" % (a, a, d, d, c, c))
(R / "meshes" / "SM_VFXM_VATTest_Grid.obj").write_text("\n".join(lignes) + "\n", encoding="utf-8")
img = np.zeros((F, N, 3), np.float32)
for f in range(F):
    t = f / F * 2 * math.pi
    for i, (x, y) in enumerate(pts):
        r = math.hypot(x, y)
        dz = 30.0 * math.sin(r / 25.0 - t) * max(0.0, 1 - r / 160.0)
        img[f, i] = (0.0, 0.0, dz)
rgb = np.clip((img - BMIN) / (BMAX - BMIN), 0, 1)
Image.fromarray((rgb * 255 + 0.5).astype(np.uint8), "RGB").save(R / "textures" / "vat" / "T_VFXM_VATTest_Pos.png")
(R / "textures" / "vat" / "T_VFXM_VATTest_Pos.json").write_text(json.dumps({"sommets": N, "images": F, "bornes_min": BMIN, "bornes_max": BMAX}), encoding="utf-8")
print(N, F)
