"""Sorties des briques : GIF par brique, GIF debris 2D/3D cote a cote, planche Briques.png.

Usage : python briques_sorties.py
Lit VFX_Lab/Saved (captures bg_*, dg_*, mi3_*, bk_*). N'ecrase jamais un fichier.
"""
import base64
import io
import pathlib

from PIL import Image, ImageDraw, ImageFont

RACINE = pathlib.Path(__file__).resolve().parent.parent
SAVED = RACINE / "VFX_Lab" / "Saved"
OUT = RACINE / "previews" / "final"


def police(t, gras=True):
    try:
        return ImageFont.truetype("segoeuib.ttf" if gras else "segoeui.ttf", t)
    except OSError:
        return ImageFont.load_default()


def charger(nom):
    for p in (SAVED / f"{nom}.txt", SAVED / f"{nom.lower()}.txt"):
        if p.exists():
            return Image.open(io.BytesIO(base64.b64decode(p.read_text(encoding="utf-8-sig")))).convert("RGB")
    raise FileNotFoundError(nom)


def libre(p):
    if p.exists():
        print("existe deja, ignore :", p)
        return None
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def gif(cible, images, pas):
    cible = libre(cible)
    if not cible:
        return
    images[0].save(cible, save_all=True, append_images=images[1:], duration=int(pas * 1000), loop=0, optimize=True)
    print("->", cible, cible.stat().st_size // 1024, "Ko")


def titre(im, texte):
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, im.size[0], 34), fill=(30, 34, 44))
    d.text((10, 17), texte, font=police(22), fill="white", anchor="lm")
    return im


def main():
    gifs = {"ElectricArc": ("bg_{}_ARC", 20, 0.05), "Trail": ("bg_{}_TRAIL", 20, 0.05), "Rising": ("bg_{}_RISE", 20, 0.05),
            "GroundGlow": ("bg_{}_GLOW", 20, 0.05), "Distortion": ("bg_{}_DIST", 20, 0.05), "Flash": ("dg_{}_FL", 8, 0.15)}
    for nom, (motif, n, pas) in gifs.items():
        ims = [titre(charger(motif.format(j)).resize((640, 360)), "NS_B_" + nom) for j in range(n)]
        gif(OUT / "briques" / f"NS_B_{nom}.gif", ims, pas)
    ims = []
    for j in range(10):
        a = titre(charger(f"dg_{j}_DS").resize((560, 315)), "2D : sprites")
        b = titre(charger(f"dg_{j}_DM").resize((560, 315)), "3D : meshes")
        im = Image.new("RGB", (1120, 315)); im.paste(a, (0, 0)); im.paste(b, (560, 0)); ims.append(im)
    gif(OUT / "briques" / "Debris_2D_vs_3D.gif", ims, 0.15)
    cases = [("NS_B_Flash", "bk_0_BFLASH", "lueur brève + lumière"), ("NS_B_ElectricArc", "bg_5_ARC", "arc entre 2 points"),
             ("NS_B_Trail", "bg_10_TRAIL", "traînée ruban qui défile"), ("NS_T_Mist", "mi3_1_MFB", "brume au sol"),
             ("NS_B_Debris_Sprite", "dg_1_DS", "débris 2D"), ("NS_B_Debris_Mesh", "dg_1_DM", "débris 3D"),
             ("NS_B_GroundMark_v2", "mk_2_MARK", "marque au sol"), ("NS_B_Distortion", "bg_10_DIST", "air chaud (distorsion)"),
             ("NS_B_Rising", "bg_10_RISE", "particules qui montent"), ("NS_B_GroundGlow", "bg_10_GLOW", "halo au sol")]
    cw, ch, tt, m, col = 480, 270, 80, 12, 5
    lignes = (len(cases) + col - 1) // col
    pl = Image.new("RGB", (m + col * (cw + m), 90 + lignes * (ch + tt + m)), (24, 26, 30))
    d = ImageDraw.Draw(pl)
    d.rectangle((0, 0, pl.size[0], 74), fill=(45, 70, 110))
    d.text((pl.size[0] // 2, 37), "BRIQUES DE BASE (Bricks/) : une fonction par système", font=police(40), fill="white", anchor="mm")
    for i, (nom, cap, sous) in enumerate(cases):
        x = m + (i % col) * (cw + m)
        y = 90 + (i // col) * (ch + tt + m)
        d.text((x + 4, y + 6), nom, font=police(28), fill=(255, 215, 120))
        d.text((x + 4, y + 42), sous, font=police(22, False), fill=(230, 230, 230))
        try:
            pl.paste(charger(cap).resize((cw, ch)), (x, y + tt))
        except FileNotFoundError:
            d.text((x + 20, y + tt + 100), "capture manquante", font=police(22), fill="red")
    cible = libre(OUT / "Briques.png")
    if cible:
        pl.save(cible)
        print("->", cible, pl.size)


if __name__ == "__main__":
    main()
