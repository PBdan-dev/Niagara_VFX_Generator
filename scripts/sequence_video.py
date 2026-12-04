"""Planche titree, GIF et MP4 a partir d'une sequence de captures.

Usage : python sequence_video.py <config.json>
Config :
  prefixe, source : fichiers VFX_Lab/Saved/<prefixe>_<i>_<source>.txt
  nombre          : nombre de vues de la sequence
  pas             : duree reelle entre deux vues, en secondes
  bandeau         : titre de la planche
  moments         : [[vue, phase, "#couleur"], ...]
  colonnes        : nombre de colonnes de la planche
  planche, gif, mp4 : sorties (gif et mp4 facultatifs)
N'ecrase jamais un fichier existant.
"""
import base64
import io
import json
import pathlib
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

RACINE = pathlib.Path(__file__).resolve().parent.parent
SAVED = RACINE / "VFX_Lab" / "Saved"


def police(taille, gras=True):
    return ImageFont.truetype("segoeuib.ttf" if gras else "segoeui.ttf", taille)


def charger(cfg, i):
    brut = (SAVED / f"{cfg['prefixe']}_{i}_{cfg['source']}.txt").read_text(encoding="utf-8-sig")
    return Image.open(io.BytesIO(base64.b64decode(brut))).convert("RGB")


def libre(chemin):
    p = RACINE / chemin
    if p.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {p}")
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def faire_planche(cfg):
    cible = libre(cfg["planche"])
    col = cfg["colonnes"]
    cw, titre, marge, haut = 900, 74, 14, 110
    # Cellule au format des captures : rien n'est coupe.
    modele = charger(cfg, cfg["moments"][0][0]).size
    ch = round(cw * modele[1] / modele[0])
    lignes = (len(cfg["moments"]) + col - 1) // col
    im = Image.new("RGB", (col * (cw + marge) + marge, haut + lignes * (ch + titre + marge)), (24, 26, 30))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, im.size[0], haut - 16), fill=(45, 70, 110))
    d.text((im.size[0] // 2, (haut - 16) // 2), cfg["bandeau"], font=police(48), fill="white", anchor="mm")
    for n, (vue, phase, couleur) in enumerate(cfg["moments"]):
        x = marge + (n % col) * (cw + marge)
        y = haut + (n // col) * (ch + titre + marge)
        temps = f"≈ {vue * cfg['pas']:.2f} s".replace(".", ",")
        d.text((x + 6, y + titre // 2), f"{n + 1}. {phase}", font=police(40), fill=couleur, anchor="lm")
        d.text((x + cw - 6, y + titre // 2), temps, font=police(34, False), fill="white", anchor="rm")
        vue_im = charger(cfg, vue)
        lw, lh = vue_im.size
        w = min(lw, round(lh * cw / ch))
        h = min(lh, round(lw * ch / cw))
        g, t = (lw - w) // 2, (lh - h) // 2
        im.paste(vue_im.crop((g, t, g + w, t + h)).resize((cw, ch), Image.LANCZOS), (x, y + titre))
    im.save(cible)
    print("->", cible, im.size)


def faire_video(cfg):
    dossier = RACINE / "travail" / f"images_{cfg['prefixe']}_{cfg['source']}"
    dossier.mkdir(parents=True, exist_ok=True)
    for i in range(cfg["nombre"]):
        p = dossier / f"{i:03d}.png"
        if not p.exists():
            im = charger(cfg, i)
            im = im.resize((960, round(960 * im.size[1] / im.size[0] / 2) * 2), Image.LANCZOS)
            im.save(p)
    entree = ["-framerate", f"{1 / cfg['pas']:.3f}", "-i", str(dossier / "%03d.png")]
    if cfg.get("gif"):
        cible = libre(cfg["gif"])
        filtre = "split[a][b];[a]palettegen=stats_mode=full[p];[b][p]paletteuse=dither=sierra2_4a"
        subprocess.run(["ffmpeg", "-n", "-loglevel", "error", *entree, "-filter_complex", filtre,
                        "-loop", "0", str(cible)], check=True)
        print("->", cible, cible.stat().st_size // 1024, "Ko")
    if cfg.get("mp4"):
        cible = libre(cfg["mp4"])
        subprocess.run(["ffmpeg", "-n", "-loglevel", "error", *entree, "-c:v", "libx264", "-pix_fmt",
                        "yuv420p", "-crf", "16", str(cible)], check=True)
        print("->", cible, cible.stat().st_size // 1024, "Ko")


def main():
    cfg = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    faire_planche(cfg)
    if cfg.get("gif") or cfg.get("mp4"):
        faire_video(cfg)


if __name__ == "__main__":
    main()
