"""Passe de controle qualite d'un effet Niagara (banc reproductible).

Usage :
  python controle.py <chemin NS> [options]
  ex. python controle.py /Game/VFXCreator/Test/Exercice_02/NS_C_IceSpell_v2

Options :
  --fps 30            cadence de la video (fond sombre, 6 angles)
  --instants 8        nombre d'instants des planches pelure d'oignon (6 a 8)
  --duree-max 4       duree maximale cherchee pour l'effet (s) ; l'effet en boucle est coupe la
  --duree D           impose la duree au lieu de la detecter
  --clair-video       filme aussi le fond clair a la cadence complete (sinon : instants seuls)
  --ref FICHIER       video ou image de reference -> dossier comparaison/
  --ref-debut S       instant de la video de reference ou l'effet commence (s)
  --ref-vue joueur    angle mis a cote de la reference
  --ref-vitesse 1     2 si la reference est un ralenti x2 (elle est remise en temps reel)
  --origine x,y,z     ou poser l'effet (defaut : 0,20000,3000 dans un niveau temporaire,
                      0,0,0 dans L_VFXPreview_*)
  --restaurer         remet seulement warmupTime et le temps du monde (apres un arret brutal)

Sorties : Test/<NomNS>/controle/<AAAA-MM-JJ_HHhMM>/ (jamais d'ecrasement)
  images/sombre/<vue>/f000.jpg, images/clair/<vue>/i0.jpg
  video/<vue>_sombre.mp4, video/mosaique_sombre.mp4, video/mosaique_sombre.gif
  pelure/<vue>.png (sombre + clair, instants en titre), planche_6angles.png
  comparaison/ (si --ref), infos.json, RESUME.md
"""
import argparse
import base64
import datetime
import io
import json
import math
import pathlib
import subprocess
import sys
import time

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

from mcp_ue import Unreal

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent.parent
CODE_UE = (ICI / "banc_ue.py").read_text(encoding="utf-8")
ETAT = ICI / "etat_avant.json"
VUES = ["face", "trois_quarts_haute", "trois_quarts_basse", "profil_rasant", "dessus", "joueur"]
TITRES = {"face": "Face", "trois_quarts_haute": "3/4 haute", "trois_quarts_basse": "3/4 basse",
          "profil_rasant": "Profil rasant", "dessus": "Dessus", "joueur": "Vue joueur"}
LOT = 10          # instants par appel Unreal (un appel reste sous la minute)
SORTIE_W, SORTIE_H = 960, 540


# ---------------------------------------------------------------- appels Unreal
class Banc:
    def __init__(self, ns, C, L):
        self.ue, self.ns, self.C, self.L = Unreal(), ns, C, L

    def appel(self, **p):
        p.setdefault("ns", self.ns)
        p.setdefault("C", self.C)
        p.setdefault("L", self.L)
        return self.ue.script(CODE_UE.replace("\nP = {}\n", "\nP = " + json.dumps(p) + "\n", 1))

    def frames(self, times, vues, fond_nom=""):
        """Renvoie [(t, {vue: Image})]. times vide -> fond seul (t=None)."""
        res = []
        lots = [times[i:i + LOT] for i in range(0, len(times), LOT)] or [[]]
        for k, lot in enumerate(lots):
            r = self.appel(mode="frames", times=lot, vues=vues)
            for f in r["frames"]:
                res.append((f["t"], {n: Image.open(io.BytesIO(base64.b64decode(d))).convert("RGB")
                                     for n, d in f["img"].items()}))
            if len(lots) > 1:
                print(f"  {fond_nom} lot {k + 1}/{len(lots)}", flush=True)
        return res


# ---------------------------------------------------------------- geometrie
def axes(yaw, pitch):
    y, p = math.radians(yaw), math.radians(pitch)
    fwd = (math.cos(p) * math.cos(y), math.cos(p) * math.sin(y), math.sin(p))
    right = (-math.sin(y), math.cos(y), 0.0)
    up = (-math.sin(p) * math.cos(y), -math.sin(p) * math.sin(y), math.cos(p))
    return fwd, right, up


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def regard(pos, cible):
    d = [c - p for c, p in zip(cible, pos)]
    h = math.hypot(d[0], d[1])
    return math.degrees(math.atan2(d[1], d[0])), math.degrees(math.atan2(d[2], h))


class Optique:
    """Viewport W x H, FOV horizontal ; la sortie est la zone centrale 16:9."""

    def __init__(self, W, H, fov=90.0):
        self.W, self.H = W, H
        self.f = (W / 2) / math.tan(math.radians(fov) / 2)
        self.cw = min(W, H * 16 / 9)

    def projette(self, pos, yaw, pitch, Q):
        fwd, right, up = axes(yaw, pitch)
        d = [q - p for q, p in zip(Q, pos)]
        z = dot(d, fwd)
        if z < 5:
            return None
        return dot(d, right) / z * self.f, -dot(d, up) / z * self.f

    def tient(self, pos, yaw, pitch, coins, marge=0.92):
        for Q in coins:
            uv = self.projette(pos, yaw, pitch, Q)
            if uv is None or abs(uv[0]) > marge * self.cw / 2 or abs(uv[1]) > marge * self.H / 2:
                return False
        return True

    def recadre(self, im):
        g = round((im.size[0] - self.cw) / 2)
        return im.crop((g, 0, g + round(self.cw), im.size[1])).resize((SORTIE_W, SORTIE_H), Image.LANCZOS)


def cameras(boite, sol, opt):
    """6 cameras fixes calees sur la boite [(x0,x1),(y0,y1),(z0,z1)] de l'effet."""
    (x0, x1), (y0, y1), (z0, z1) = boite
    B = ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)
    coins = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    taille = max(x1 - x0, y1 - y0, z1 - z0)

    def place(yaw, pitch, zmin=None, zfixe=None, dmin=0.0):
        fwd, _, _ = axes(yaw, pitch)

        def pose(d):
            pos = [B[i] - fwd[i] * d for i in range(3)]
            if zfixe is not None:
                pos[2] = zfixe
            elif zmin is not None and pos[2] < zmin:
                pos[2] = zmin
            ya, pi = regard(pos, B)
            return pos, ya, pi

        lo, hi = 10.0, 1e6
        for _ in range(60):
            mid = (lo + hi) / 2
            pos, ya, pi = pose(mid)
            if opt.tient(pos, ya, pi, coins):
                hi = mid
            else:
                lo = mid
        pos, ya, pi = pose(max(hi, dmin))
        return [{"x": pos[0], "y": pos[1], "z": pos[2]}, {"pitch": pi, "yaw": ya, "roll": 0}]

    return {
        "face": place(0, 0),
        "trois_quarts_haute": place(45, -35),
        "trois_quarts_basse": place(-45, 10, zmin=sol + 15),
        "profil_rasant": place(90, 0, zfixe=sol + 25),
        "dessus": place(0, -89.9),
        "joueur": place(20, -15, zmin=sol + 300, dmin=900.0),
    }


# ---------------------------------------------------------------- detection
def masque(im, fond, seuil=12):
    """Boite des pixels qui different du fond (canal le plus ecarte), sans les points isoles,
    rognee a 1 % de chaque cote pour ne pas suivre un eclat perdu."""
    d = np.asarray(ImageChops.difference(im, fond)).max(axis=2)
    m = Image.fromarray(((d > seuil) * 255).astype(np.uint8))
    m = np.asarray(m.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))) > 0
    ys, xs = np.nonzero(m)
    if len(xs) < 30:
        return None
    return (float(np.percentile(xs, 1)), float(np.percentile(ys, 1)),
            float(np.percentile(xs, 99)) + 1, float(np.percentile(ys, 99)) + 1)


def detecter(banc, C, sol, duree_max, duree, D0=1500.0):
    """Prises face (axe X) et profil (axe Y), camera horizontale a D0 : boite visible et duree.
    Les effets sont souvent coupes au-dela de 20 a 40 m (Effect Type) : on regarde de pres,
    et on recule (D0 x 2) si l'effet touche le bord de l'image."""
    h = 400.0
    V = {"face": [{"x": C["x"] - D0, "y": C["y"], "z": C["z"] + h}, {"pitch": 0, "yaw": 0, "roll": 0}],
         "profil": [{"x": C["x"], "y": C["y"] - D0, "z": C["z"] + h}, {"pitch": 0, "yaw": 90, "roll": 0}]}
    vide = banc.frames([], V)[0][1]
    opt = Optique(*vide["face"].size)
    W, H, f = opt.W, opt.H, opt.f
    pas = 0.2
    times = [round(0.05 + k * pas, 3) for k in range(int(duree_max / pas) + 1)]
    vus, boites, fin = [], [], None
    for i in range(0, len(times), 5):
        for t, ims in banc.frames(times[i:i + 5], V, "detection"):
            bf, bp = masque(ims["face"], vide["face"]), masque(ims["profil"], vide["profil"])
            if bf or bp:
                vus.append(t)
                boites.append((bf, bp))
        dernier = times[min(i + 4, len(times) - 1)]
        if vus and dernier - vus[-1] >= 2 * pas - 1e-6:
            fin = vus[-1] + pas
            break
    if not vus:
        raise SystemExit("Rien de visible sur le banc entre 0 et %.1f s." % duree_max)
    bord = any(b and (b[0] < 3 or b[1] < 3 or b[2] > W - 3 or b[3] > H - 3) for bb in boites for b in bb)
    if bord and D0 < 6000:
        print(f"  l'effet touche le bord a {D0 / 100:.0f} m : je recule", flush=True)
        return detecter(banc, C, sol, duree_max, duree, 2 * D0)
    debut = vus[0]
    fin = duree if duree else (fin if fin else duree_max)
    xs, ys, zs = [], [], []
    for bf, bp in boites:
        for b, lat in ((bf, ys), (bp, xs)):
            if not b:
                continue
            # face : droite de l'image = +Y ; profil (regard vers +Y) : droite = -X
            sgn = 1 if lat is ys else -1
            centre = C["y"] if lat is ys else C["x"]
            lat += [centre + sgn * (b[0] - W / 2) / f * D0, centre + sgn * (b[2] - W / 2) / f * D0]
            zs += [C["z"] + h - (b[1] - H / 2) / f * D0, C["z"] + h - (b[3] - H / 2) / f * D0]
    if not xs:
        xs = [C["x"] - 100, C["x"] + 100]
    if not ys:
        ys = [C["y"] - 100, C["y"] + 100]
    m = 20.0
    boite = ((min(xs) - m, max(xs) + m), (min(ys) - m, max(ys) + m), (max(sol, min(zs) - m), max(zs) + m))
    return boite, debut, fin, opt


def choisir_instants(sombre, t_video, n):
    """Instants des planches : repartis selon la quantite de changement image a image
    (vues face + joueur) plus une part reguliere : les moments rapides (eclatement, impact)
    sont resserres sans laisser de trou dans les phases lentes."""
    pet = [np.concatenate([np.asarray(ims[v].resize((160, 90)), dtype=np.float32) for v in ("face", "joueur")])
           for ims in sombre]
    act = [0.0] + [float(np.abs(pet[k] - pet[k - 1]).mean()) for k in range(1, len(pet))]
    act = np.array(act)
    cumul = np.cumsum(act + act.mean())  # moitie selon le changement, moitie reguliere
    if cumul[-1] <= 0:
        ks = [round((i + 0.5) * (len(pet) - 1) / n) for i in range(n)]
    else:
        ks = [int(np.searchsorted(cumul, (i + 0.5) / n * cumul[-1])) for i in range(n)]
    ks = sorted(set(min(k, len(pet) - 1) for k in ks))
    return [(t_video[k], k) for k in ks]


# ---------------------------------------------------------------- mise en page
def police(t, gras=True):
    try:
        return ImageFont.truetype("segoeuib.ttf" if gras else "segoeui.ttf", t)
    except OSError:
        return ImageFont.load_default()


def libre(p):
    if p.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {p}")
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def secondes(t):
    return f"{t:.2f} s".replace(".", ",")


def grille(lignes, titre, cw=480, entete=46):
    """lignes : [(libelle, [(image, legende), ...])]"""
    ch = round(cw * 9 / 16)
    ncol = max(len(c) for _, c in lignes)
    gauche, haut, marge = 190, 70, 6
    im = Image.new("RGB", (gauche + ncol * (cw + marge), haut + len(lignes) * (ch + entete + marge)), (22, 24, 28))
    d = ImageDraw.Draw(im)
    d.text((14, haut // 2), titre, font=police(34), fill="white", anchor="lm")
    for r, (lib, cellules) in enumerate(lignes):
        y = haut + r * (ch + entete + marge)
        d.text((10, y + entete + ch // 2), lib, font=police(26), fill=(200, 210, 230), anchor="lm")
        for c, (vue, leg) in enumerate(cellules):
            x = gauche + c * (cw + marge)
            d.text((x + 6, y + entete // 2), leg, font=police(24, False), fill="white", anchor="lm")
            im.paste(vue.resize((cw, ch), Image.LANCZOS), (x, y + entete))
    return im


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], check=True)


def video(dossier_images, motif, fps, sortie):
    ffmpeg("-framerate", str(fps), "-i", str(dossier_images / motif), "-c:v", "libx264",
           "-pix_fmt", "yuv420p", "-crf", "18", str(libre(sortie)))


# ---------------------------------------------------------------- comparaison
def comparer(args, dos, fps, t_video, sombre, instants, vue):
    comp = dos / "comparaison"
    ref = pathlib.Path(args.ref)
    imgs_ref = comp / "ref_images"
    imgs_ref.mkdir(parents=True, exist_ok=True)
    est_video = ref.suffix.lower() in (".mp4", ".mov", ".webm", ".gif", ".mkv", ".avi")
    if est_video:
        v = args.ref_vitesse  # 2 = la reference est filmee au ralenti x2
        ffmpeg("-ss", str(args.ref_debut), "-i", str(ref), "-t", str((t_video[-1] + 1 / fps) * v),
               "-vf", f"setpts=PTS/{v},fps={fps},scale={SORTIE_W}:{SORTIE_H}:force_original_aspect_ratio=decrease,"
                      f"pad={SORTIE_W}:{SORTIE_H}:(ow-iw)/2:(oh-ih)/2", str(imgs_ref / "r%03d.png"))
        refs = sorted(imgs_ref.glob("r*.png"))
    else:
        fixe = Image.open(ref).convert("RGB")
        fixe.thumbnail((SORTIE_W, SORTIE_H))
        fond = Image.new("RGB", (SORTIE_W, SORTIE_H), (0, 0, 0))
        fond.paste(fixe, ((SORTIE_W - fixe.size[0]) // 2, (SORTIE_H - fixe.size[1]) // 2))
        refs = []
    cote = comp / "cote_a_cote"
    cote.mkdir(exist_ok=True)
    f_t, f_l = police(30), police(26, False)
    for k, t in enumerate(t_video):
        r = Image.open(refs[min(k, len(refs) - 1)]).convert("RGB") if refs else fond
        im = Image.new("RGB", (2 * SORTIE_W + 8, SORTIE_H + 44), (22, 24, 28))
        im.paste(r, (0, 44))
        im.paste(sombre[k][vue], (SORTIE_W + 8, 44))
        d = ImageDraw.Draw(im)
        d.text((10, 22), "Reference", font=f_t, fill="white", anchor="lm")
        d.text((SORTIE_W + 18, 22), f"Effet ({TITRES[vue]})", font=f_t, fill="white", anchor="lm")
        d.text((2 * SORTIE_W, 22), secondes(t), font=f_l, fill="white", anchor="rm")
        im.save(cote / f"c{k:03d}.jpg", quality=90)
    video(cote, "c%03d.jpg", fps, comp / "cote_a_cote.mp4")
    lignes = [("Référence", []), ("Effet", [])]
    for t, k in instants:
        r = Image.open(refs[min(k, len(refs) - 1)]).convert("RGB") if refs else fond
        lignes[0][1].append((r, secondes(t)))
        lignes[1][1].append((sombre[k][vue], secondes(t)))
    grille(lignes, f"Comparaison avec la référence ({ref.name}, vue {TITRES[vue]})").save(libre(comp / "cote_a_cote.png"))


# ---------------------------------------------------------------- passe
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ns")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--instants", type=int, default=8)
    ap.add_argument("--duree-max", type=float, default=4.0)
    ap.add_argument("--duree", type=float)
    ap.add_argument("--clair-video", action="store_true")
    ap.add_argument("--ref")
    ap.add_argument("--ref-debut", type=float, default=0.0)
    ap.add_argument("--ref-vue", default="joueur", choices=VUES)
    ap.add_argument("--ref-vitesse", type=float, default=1.0)
    ap.add_argument("--origine")
    ap.add_argument("--restaurer", action="store_true")
    a = ap.parse_args()
    ns = a.ns.split(".")[0].replace("\\", "/")
    if "/Game/" in ns:  # Git Bash transforme /Game/... en chemin Windows
        ns = "/Game/" + ns.split("/Game/", 1)[1]
    nom = ns.split("/")[-1]

    if a.restaurer:
        e = json.loads(ETAT.read_text(encoding="utf-8"))
        Banc(e["ns_chemin"], e["C"], e["L"]).appel(mode="fin", ns_avant=e["ns"], monde_avant=e["monde"])
        print("Restaure :", e)
        return

    debut_passe = time.time()
    niveau = Unreal().outil("editor_toolset.toolsets.scene.SceneTools", "get_current_level")["returnValue"]
    if a.origine:
        x, y, z = (float(v) for v in a.origine.split(","))
    else:
        x, y, z = (0.0, 0.0, 0.0) if "L_VFXPreview" in niveau else (0.0, 20000.0, 3000.0)
    C = {"x": x, "y": y, "z": z}
    L = 8000.0
    banc = Banc(ns, C, L)
    dos = RACINE / "Test" / nom / "controle" / datetime.datetime.now().strftime("%Y-%m-%d_%Hh%M")
    if dos.exists():
        raise SystemExit(f"Existe deja : {dos}")
    print("Niveau", niveau, "| effet", ns, "| sortie", dos, flush=True)

    e = banc.appel(mode="prep", fond="Dark")
    if ETAT.exists():  # passe precedente interrompue : ses valeurs d'origine font foi
        ancien = json.loads(ETAT.read_text(encoding="utf-8"))
        if ancien.get("en_cours") and ancien["ns_chemin"] == ns:
            e["ns"], e["monde"] = ancien["ns"], ancien["monde"]
    if e["monde"].get("maxUndilatedFrameTime", 0.4) < 0.01:  # deja fige par un autre script
        e["monde"] = {"maxUndilatedFrameTime": 0.4}
    ETAT.write_text(json.dumps({"ns_chemin": ns, "C": C, "L": L, "ns": e["ns"], "monde": e["monde"], "en_cours": True}), encoding="utf-8")
    try:
        t0 = time.time()
        boite, t_deb, t_fin, opt = detecter(banc, C, z, a.duree_max, a.duree)
        print(f"Detection {time.time() - t0:.0f} s : visible de {t_deb:.2f} a {t_fin:.2f} s, boite {boite}", flush=True)
        cams = cameras(boite, z, opt)
        loin = max(math.dist((c[0]["x"], c[0]["y"], c[0]["z"]), (x, y, z)) for c in cams.values())
        if loin > L - 200:
            banc.L = L = math.ceil((loin + 1000) / 1000) * 1000
            banc.appel(mode="prep", fond="Dark", reconstruire=True)

        n = math.ceil(t_fin * a.fps)
        t_video = [round(k / a.fps, 4) for k in range(n + 1)]
        t0 = time.time()
        sombre = [{v: opt.recadre(im) for v, im in ims.items()} for _, ims in banc.frames(t_video, cams, "sombre")]
        print(f"Video sombre {len(t_video)} instants x 6 vues : {time.time() - t0:.0f} s", flush=True)
        instants = choisir_instants(sombre, t_video, a.instants)
        banc.appel(mode="fond", fond="Light")
        t0 = time.time()
        t_clair = t_video if a.clair_video else [t for t, _ in instants]
        clair = [{v: opt.recadre(im) for v, im in ims.items()} for _, ims in banc.frames(t_clair, cams, "clair")]
        print(f"Fond clair {len(t_clair)} instants : {time.time() - t0:.0f} s", flush=True)
        banc.appel(mode="fond", fond="Dark")
    finally:
        banc.appel(mode="fin", ns_avant=e["ns"], monde_avant=e["monde"])
        etat = json.loads(ETAT.read_text(encoding="utf-8"))
        etat["en_cours"] = False
        ETAT.write_text(json.dumps(etat), encoding="utf-8")

    # ---- fichiers
    for v in VUES:
        (dos / "images" / "sombre" / v).mkdir(parents=True, exist_ok=True)
        (dos / "images" / "clair" / v).mkdir(parents=True, exist_ok=True)
        for k, ims in enumerate(sombre):
            ims[v].save(dos / "images" / "sombre" / v / f"f{k:03d}.jpg", quality=92)
        for k, ims in enumerate(clair):
            ims[v].save(dos / "images" / "clair" / v / f"{'f' if a.clair_video else 'i'}{k:03d}.jpg", quality=92)
    (dos / "video").mkdir()
    for v in VUES:
        video(dos / "images" / "sombre" / v, "f%03d.jpg", a.fps, dos / "video" / f"{v}_sombre.mp4")
        if a.clair_video:
            video(dos / "images" / "clair" / v, "f%03d.jpg", a.fps, dos / "video" / f"{v}_clair.mp4")
    mos = dos / "images" / "mosaique"
    mos.mkdir()
    f_m = police(22)
    gifs = []
    for k, ims in enumerate(sombre):
        m = Image.new("RGB", (3 * 640, 2 * 360), (0, 0, 0))
        d = ImageDraw.Draw(m)
        for i, v in enumerate(VUES):
            m.paste(ims[v].resize((640, 360), Image.LANCZOS), ((i % 3) * 640, (i // 3) * 360))
            d.text(((i % 3) * 640 + 8, (i // 3) * 360 + 6), TITRES[v], font=f_m, fill="white")
        d.text((3 * 640 - 10, 6), secondes(t_video[k]), font=f_m, fill="white", anchor="ra")
        m.save(mos / f"m{k:03d}.jpg", quality=90)
        if k % 2 == 0:
            gifs.append(m.resize((960, 360), Image.LANCZOS).quantize(colors=128, method=Image.Quantize.MEDIANCUT))
    video(mos, "m%03d.jpg", a.fps, dos / "video" / "mosaique_sombre.mp4")
    gifs[0].save(libre(dos / "video" / "mosaique_sombre.gif"), save_all=True, append_images=gifs[1:],
                 duration=round(2000 / a.fps), loop=0, optimize=True)

    (dos / "pelure").mkdir()
    for v in VUES:
        ls = [("Fond sombre", [(sombre[k][v], secondes(t)) for t, k in instants]),
              ("Fond clair", [(clair[k if a.clair_video else i][v], secondes(t)) for i, (t, k) in enumerate(instants)])]
        grille(ls, f"{nom} — {TITRES[v]} — {len(instants)} instants").save(dos / "pelure" / f"{v}.png")
    grille([(TITRES[v], [(sombre[k][v], secondes(t)) for t, k in instants]) for v in VUES],
           f"{nom} — 6 angles, fond sombre", cw=360).save(dos / "planche_6angles.png")

    if a.ref:
        comparer(a, dos, a.fps, t_video, sombre, instants, a.ref_vue)

    duree = time.time() - debut_passe
    infos = {"ns": ns, "niveau": niveau, "origine": C, "boite_cm": boite, "visible_s": [t_deb, t_fin],
             "fps": a.fps, "images_video": len(t_video), "instants_s": [t for t, _ in instants],
             "cameras": cams, "duree_passe_s": round(duree), "reference": a.ref, "ref_debut": a.ref_debut}
    (dos / "infos.json").write_text(json.dumps(infos, indent=1, ensure_ascii=False), encoding="utf-8")
    (dos / "RESUME.md").write_text(
        f"# Contrôle de {nom}\n\n"
        f"- Effet visible de {secondes(t_deb)} à {secondes(t_fin)} ; boîte {[(round(p), round(q)) for p, q in boite]} cm.\n"
        f"- Vidéo fond sombre : {len(t_video)} images à {a.fps} i/s, 6 angles (`video/`).\n"
        f"- Planches pelure d'oignon : `pelure/<angle>.png` ({len(instants)} instants, sombre et clair) ; vue d'ensemble `planche_6angles.png`.\n"
        + (f"- Comparaison avec `{a.ref}` : `comparaison/`.\n" if a.ref else "")
        + f"- Durée de la passe : {duree / 60:.1f} min.\n", encoding="utf-8")
    print(f"Termine en {duree / 60:.1f} min -> {dos}")


if __name__ == "__main__":
    main()
