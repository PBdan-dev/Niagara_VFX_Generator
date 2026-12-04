# Roche peinte Flux -> texture de detail raccordable en niveaux de gris + normal map douce (exercice 03).
# Usage : python roche_peinte_tile.py <image_flux.png> <dossier_sortie> <nom>
import sys, os
import numpy as np
from PIL import Image, ImageFilter

src, out, nom = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
N = 512
im = Image.open(src).convert('L').resize((1024, 1024), Image.LANCZOS)
a = np.asarray(im, np.float32) / 255.0
# passe-haut : on retire l'eclairage peint (grands aplats clairs/sombres), le matériau cel fait la lumiere
flou = np.asarray(im.filter(ImageFilter.GaussianBlur(48)), np.float32) / 255.0
a = a - flou
# raccord : melange avec la version decalee d'une demi-image, ponderee par un masque en croix
H = a.shape[0]
dec = np.roll(np.roll(a, H // 2, 0), H // 2, 1)
y = np.abs(np.linspace(-1, 1, H))
w1 = np.clip((1 - y) / 0.14, 0, 1)            # 1 au centre, 0 pres des bords
m = np.minimum(w1[:, None], w1[None, :])
a = a * m + dec * (1 - m)
# niveaux : moyenne 0,5, contraste reduit (detail discret), creux preserves
a = (a - a.mean()) / (a.std() + 1e-6)
a = np.clip(0.5 + a * 0.13, 0, 1)
img = Image.fromarray((a * 255).astype(np.uint8)).resize((N, N), Image.LANCZOS)
img.save(os.path.join(out, nom + '.png'))
# normal map douce depuis la hauteur (les creux sombres = bas)
h = np.asarray(img.filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255.0
dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * 2.5
dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * 2.5
nz = np.ones_like(h)
n = np.stack([-dx, dy, nz], -1)
n /= np.linalg.norm(n, axis=-1, keepdims=True)
Image.fromarray(((n * 0.5 + 0.5) * 255).astype(np.uint8), 'RGB').save(os.path.join(out, nom + '_N.png'))
# controle du raccord : 2x2
t = Image.new('L', (2 * N, 2 * N))
for i in range(2):
    for j in range(2):
        t.paste(img, (i * N, j * N))
t.resize((512, 512)).save(os.path.join(out, nom + '_controle_2x2.png'))
print('ok')
