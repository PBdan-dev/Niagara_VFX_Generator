import numpy as np, os, math
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'); os.makedirs(OUT, exist_ok=True)
PHI = math.radians(285); TH0 = math.radians(-55); R = 250.0
VB = 0.42
NU, NVB, NVF = 256, 8, 18
L_FLAME = 150.0
def smooth_noise(n, k, seed):
    r = np.random.default_rng(seed)
    f = np.fft.rfft(r.standard_normal(n)); f[k:] = 0
    x = np.fft.irfft(f, n); return x / (np.abs(x).max() + 1e-9)
lenmul = 1 + 0.18 * smooth_noise(NU + 1, 7, 5)
tilt = 8 * smooth_noise(NU + 1, 6, 9)
V_, T_, F_ = [], [], []
NV = NVB + NVF
for i in range(NU + 1):
    u = i / NU; th = TH0 - u * PHI; c, s_ = math.cos(th), math.sin(th)
    prof = []
    for j in range(NVB + 1):
        rr = (0.55 + 0.45 * j / NVB) * R
        prof.append((rr, 0.0, VB * j / NVB))
    rr, zz = R, 0.0
    dl = L_FLAME * lenmul[i] / NVF
    for j in range(1, NVF + 1):
        q = (j - 0.5) / NVF
        a = math.radians(45 + 43 * q ** 0.8 + tilt[i])  # essai 2 (04/12) : 35 -> 45 (flanc trop couché, langues ~60-80 cm de profil)
        rr += math.cos(a) * dl; zz += math.sin(a) * dl
        prof.append((rr, zz, VB + (1 - VB) * j / NVF))
    for rr, zz, sv in prof:
        V_.append((rr * c, rr * s_, zz)); T_.append((u, 1 - sv))
for i in range(NU):
    for j in range(NV):
        a = i * (NV + 1) + j + 1; b = a + NV + 1
        F_ += [(a, a + 1, b), (b, a + 1, b + 1)]
with open(os.path.join(OUT, 'SM_FireSlash_Ribbon.obj'), 'w') as f:
    f.write('o SM_FireSlash_Ribbon\n')
    for p in V_: f.write('v %.3f %.3f %.3f\n' % p)
    for t in T_: f.write('vt %.6f %.6f\n' % t)
    for a, b, c in F_: f.write(f'f {a}/{a} {b}/{b} {c}/{c}\n')
print('ok', len(V_), 'verts', len(F_), 'tris')
