"""Slash de feu unique : génère les textures et meshes pour Unreal (numpy + Pillow).
Usage : python slash_unique_assets.py sim 1   (puis 2, puis 3 : ~1 min chacun)
        python slash_unique_assets.py pack    (atlas flammes + textures + meshes, ~10 s)
Sortie : dossier ./out à côté du script."""
import numpy as np, os, sys, math
from PIL import Image, ImageDraw
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'); os.makedirs(OUT, exist_ok=True)
def clamp01(x): return np.clip(x, 0, 1)

def run_sim(seed):
    NX, NY = 1536, 128
    rng = np.random.default_rng(seed)
    K = 34
    FX = rng.uniform(0, NX, K); FW = rng.uniform(12, 26, K); FA = rng.uniform(0.7, 1.0, K)
    SCHED = []
    for k in range(K):
        t_ = -rng.uniform(0, 60); ev = []
        while t_ < 600:
            on = rng.uniform(22, 70); off = rng.uniform(12, 55); ev.append((t_, t_ + on)); t_ += on + off
        SCHED.append(ev)
    def env(k, step):
        for a, b in SCHED[k]:
            if a <= step <= b:
                x = (step - a) / (b - a); return min(1, x / 0.15) * min(1, (1 - x) / 0.2)
        return 0.0
    X, Yg = np.meshgrid(np.arange(NX), np.arange(NY))
    def adv(f, u, v):
        x = (X - u) % NX; y = np.clip(Yg - v, 0, NY - 1.001)
        x0 = np.floor(x).astype(int); y0 = np.floor(y).astype(int); fx = x - x0; fy = y - y0
        x1 = (x0 + 1) % NX; y1 = np.minimum(y0 + 1, NY - 1)
        return f[y0, x0] * (1 - fx) * (1 - fy) + f[y0, x1] * fx * (1 - fy) + f[y1, x0] * (1 - fx) * fy + f[y1, x1] * fx * fy
    kx = np.fft.fftfreq(NX)[None, :] * 2 * math.pi; ky = np.fft.fftfreq(NY * 2)[:, None] * 2 * math.pi
    k2 = kx ** 2 + ky ** 2; k2[0, 0] = 1
    LP = np.exp(-((kx / 1.6) ** 2 + (np.fft.fftfreq(NY)[:, None] * 2 * math.pi / 1.6) ** 2))
    def project(u, v):
        U = np.concatenate([u, u[::-1]], 0); V = np.concatenate([v, -v[::-1]], 0)
        Uf = np.fft.fft2(U); Vf = np.fft.fft2(V); div = kx * Uf + ky * Vf
        Uf -= kx * div / k2; Vf -= ky * div / k2
        return np.real(np.fft.ifft2(Uf))[:NY], np.real(np.fft.ifft2(Vf))[:NY]
    def curl(u, v, eps):
        w = (np.roll(v, -1, 1) - np.roll(v, 1, 1)) * 0.5 - (np.roll(u, -1, 0) - np.roll(u, 1, 0)) * 0.5
        aw = np.abs(w); gx = (np.roll(aw, -1, 1) - np.roll(aw, 1, 1)) * 0.5; gy = (np.roll(aw, -1, 0) - np.roll(aw, 1, 0)) * 0.5
        n = np.hypot(gx, gy) + 1e-6
        return eps * (gy / n) * w, -eps * (gx / n) * w
    u = np.zeros((NY, NX)); v = np.zeros((NY, NX)); d = np.zeros((NY, NX)); T = np.zeros((NY, NX))
    Y = Yg.astype(float); xs = np.arange(NX); frames = []
    for step in range(340):
        mod = np.zeros(NX)
        for k in range(K):
            e = env(k, step)
            if e <= 0: continue
            dx = np.minimum(np.abs(xs - FX[k]), NX - np.abs(xs - FX[k]))
            mod = np.maximum(mod, FA[k] * e * np.clip(1 - (dx / FW[k]) ** 2, 0, 1))
        src = (Y < 7) * (0.22 + 0.78 * mod[None, :])
        d = np.maximum(d, src); T = np.maximum(T, src)
        v += 0.13 * T; u += -0.035 * T
        fu, fv = curl(u, v, 0.06); u += fu; v += fv; v += src * 0.8
        u, v = project(u, v)
        u = np.real(np.fft.ifft2(np.fft.fft2(u) * LP)); v = np.real(np.fft.ifft2(np.fft.fft2(v) * LP))
        u *= 0.995; v *= 0.995
        u, v = adv(u, u, v), adv(v, u, v)
        d = adv(d, u, v); T = adv(T, u, v); d *= 0.99; T *= 0.975
        d *= np.clip((NY - 4 - Y) / 10, 0, 1)
        if step >= 180 and step % 5 == 0: frames.append(d.copy())
    frames = np.array(frames[:32])
    frames /= np.percentile(frames[:, 12:, :], 99.0)
    np.save(os.path.join(OUT, f'flame_sim_L{seed}.npy'), np.clip(frames, 0, 1.0).astype(np.float32))
    print('sim', seed, frames.shape)

def spectral_noise(h, w, su, sv, seed):
    r = np.random.default_rng(seed).standard_normal((h, w))
    filt = np.exp(-(np.fft.fftfreq(w)[None, :] / su) ** 2 - (np.fft.fftfreq(h)[:, None] / sv) ** 2)
    n = np.real(np.fft.ifft2(np.fft.fft2(r) * filt)); return (n - n.mean()) / (n.std() + 1e-9)

def make_streaks():
    H, W = 128, 2048; acc = np.zeros((H, W)); yy = np.mgrid[0:H, 0:W][0] / (H - 1)
    for k, (amp, sd) in enumerate([(1.0, 1), (0.8, 2), (0.7, 3), (0.5, 4)]):
        wav = spectral_noise(1, W, 0.003, 1.0, 40 + sd)[0] * 0.10 + spectral_noise(1, W, 0.012, 1.0, 50 + sd)[0] * 0.035
        base = [0.12, 0.30, 0.50, 0.68][k]
        th = np.clip(0.045 + 0.025 * spectral_noise(1, W, 0.004, 1.0, 60 + sd)[0], 0.012, 0.09)
        gate = (spectral_noise(1, W, 0.002, 1.0, 70 + sd)[0] > -0.6).astype(float)
        dd = np.abs(yy - (base + wav)[None, :])
        acc = np.maximum(acc, amp * gate[None, :] * clamp01(1 - dd / th[None, :]) ** 0.6)
    return clamp01(acc)

def make_erode():
    n = spectral_noise(256, 256, 0.05, 0.05, 11) + 0.5 * spectral_noise(256, 256, 0.12, 0.12, 12)
    return (n - n.min()) / (n.max() - n.min())

def make_petals():
    S = 256; img = Image.new('RGBA', (S * 3, S * 2), (0, 0, 0, 0)); dr = ImageDraw.Draw(img)
    shapes = [[(0, -1.0), (0.45, -0.3), (0.55, 0.35), (0.1, 0.9), (-0.25, 0.4), (-0.6, 0.6), (-0.35, -0.1)],
              [(0, -1.0), (0.4, 0.0), (0.3, 0.6), (0, 0.8), (-0.3, 0.6), (-0.4, 0.0)],
              [(-0.2, -1.0), (0.2, -0.4), (0.7, -0.7), (0.5, 0.2), (0.0, 0.8), (-0.5, 0.3)]]
    fills = [(0xfa, 0x86, 0x2a), (0xd8, 0x3e, 0x16)]
    for row in range(2):
        for i, pts in enumerate(shapes):
            cx, cy = i * S + S / 2, row * S + S / 2; R = S * 0.42
            dr.polygon([(cx + x * R, cy + y * R) for x, y in pts], fill=(0x5e, 0x0e, 0x08, 255))
            dr.polygon([(cx + x * R * 0.78, cy + y * R * 0.78) for x, y in pts], fill=fills[row] + (255,))
            dr.polygon([(cx + x * R * 0.35 + R * 0.05, cy + y * R * 0.35 - R * 0.1) for x, y in pts],
                       fill=(0xfc, 0xab, 0x3e, 255) if row == 0 else (0xf6, 0x62, 0x1c, 255))
    return img

def pack_flames():
    sims = [np.load(os.path.join(OUT, f'flame_sim_L{k}.npy')) for k in (1, 2, 3)]
    atlas = np.zeros((512, 4096, 3), np.uint8)
    for c, S in enumerate(sims):
        for i in range(32):
            fr = Image.fromarray((clamp01(S[i]) * 255).astype(np.uint8)).resize((1024, 64), Image.BILINEAR)
            col, row = i % 4, i // 4
            atlas[row * 64:(row + 1) * 64, col * 1024:(col + 1) * 1024, c] = np.array(fr)
    Image.fromarray(atlas).save(os.path.join(OUT, 'T_SlashFlameAtlas.png'))

PHI = math.radians(285); TH0 = math.radians(-55); R = 250.0
def write_obj(name, verts, uvs, normals, faces):
    with open(os.path.join(OUT, name + '.obj'), 'w') as f:
        f.write(f'# {name}\no {name}\n')
        for p in verts: f.write('v %.4f %.4f %.4f\n' % p)
        for t in uvs: f.write('vt %.6f %.6f\n' % t)
        for n in normals: f.write('vn %.4f %.4f %.4f\n' % n)
        for a, b, c in faces: f.write(f'f {a}/{a}/{a} {b}/{b}/{b} {c}/{c}/{c}\n')

def mesh_arc(NU=192, NV=8):
    V_, T_, N_, F_ = [], [], [], []
    for i in range(NU + 1):
        u = i / NU; th = TH0 - u * PHI
        for j in range(NV + 1):
            vv = j / NV; r = (0.55 + 0.65 * vv) * R
            V_.append((r * math.cos(th), r * math.sin(th), 0.0)); T_.append((u, 1 - vv)); N_.append((0, 0, 1))
    for i in range(NU):
        for j in range(NV):
            a = i * (NV + 1) + j + 1; b = a + NV + 1
            F_ += [(a, a + 1, b), (b, a + 1, b + 1)]
    write_obj('SM_FireSlash_Arc', V_, T_, N_, F_)

def mesh_wall(NU=192, NV=12):
    V_, T_, N_, F_ = [], [], [], []
    for i in range(NU + 1):
        u = i / NU; th = TH0 - u * PHI
        for j in range(NV + 1):
            h = j / NV; r = (1.0 + 0.08 * h ** 1.5) * R
            V_.append((r * math.cos(th), r * math.sin(th), h * 105.0)); T_.append((u, 1 - h))
            N_.append((math.cos(th), math.sin(th), 0.0))
    for i in range(NU):
        for j in range(NV):
            a = i * (NV + 1) + j + 1; b = a + NV + 1
            F_ += [(a, b, a + 1), (b, b + 1, a + 1)]
    write_obj('SM_FireSlash_Wall', V_, T_, N_, F_)

if __name__ == '__main__':
    if sys.argv[1] == 'sim':
        run_sim(int(sys.argv[2]))
    else:
        pack_flames()
        Image.fromarray((make_streaks() * 255).astype(np.uint8)).save(os.path.join(OUT, 'T_SlashStreaks.png'))
        Image.fromarray((make_erode() * 255).astype(np.uint8)).save(os.path.join(OUT, 'T_SlashErode.png'))
        make_petals().save(os.path.join(OUT, 'T_SlashPetals.png'))
        mesh_arc(); mesh_wall()
        print('pack ok :', sorted(os.listdir(OUT)))
