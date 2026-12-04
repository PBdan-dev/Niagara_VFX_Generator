"""Planches individuelles des 12 types (lots 3 et 4) et planche recapitulative.

Lit les captures VFX_Lab/Saved/g3_*.txt (prise finale) :
  effets courts : g3_<tour>_<F|P|I><Type>, tours 0..9
  boucles       : g3_L<0|1>_<F|P|I><Type>
Sorties : previews/final/<Type>.png et previews/final/Recap_12_templates.png.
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
FINAL = RACINE / "previews" / "final"

# type : (nom affiche, boucle ?, notes {Pack, Flux}, version retenue, vue representative)
TYPES = {
    "Fire":        ("FEU STYLISÉ", True,  {"P": 2.8, "F": 3.4}, "F", "L1"),
    "Heal":        ("SOIN", False,        {"P": 3.8, "F": 3.4}, "P", "5"),
    "Shield":      ("BOUCLIER", True,     {"F": 3.6}, "F", "L1"),
    "Lightning":   ("ÉCLAIR", False,      {"P": 3.5, "F": 3.8}, "F", "0"),
    "Beam":        ("RAYON", True,        {"F": 3.4}, "F", "L1"),
    "MagicCircle": ("CERCLE MAGIQUE", True, {"P": 3.3, "F": 3.8}, "F", "L1"),
    "Portal":      ("PORTAIL", True,      {"P": 3.6, "F": 3.8}, "F", "L1"),
    "Pickup":      ("OBJET À RAMASSER", True, {"P": 3.2, "F": 3.7}, "F", "L1"),
    "LevelUp":     ("MONTÉE DE NIVEAU", False, {"P": 4.1, "F": 3.7}, "P", "3"),
    "Dust":        ("POUSSIÈRE / PAS", False, {"F": 3.6}, "F", "2"),
    "Water":       ("ÉCLABOUSSURE D'EAU", False, {"F": 3.8}, "F", "2"),
    "Ambient":     ("AMBIANCE (FEUILLES)", True, {"F": 3.3}, "F", "L1"),
}
COUL = {"P": "#ebebeb", "F": "#ffd778", "I": "#78c8ff"}
NOM = {"P": "VERSION PACK", "F": "VERSION FLUX", "I": "GLACE"}


def note(n):
    return f"{n:.1f}".replace(".", ",")


def libre(p):
    if p.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {p}")
    return p


def fiche(t):
    nom, boucle, notes, garde, _ = TYPES[t]
    lignes = []
    for s in ("P", "F"):
        if s in notes:
            sous = [NOM[s], f"NS_T_{t}" + ("_Flux" if s == "F" else ""), f"note {note(notes[s])} / 5" + (", retenue" if s == garde else "")]
            lignes.append([s + t, sous, COUL[s]])
    lignes.append(["I" + t, [NOM["I"] + (" (PACK)" if garde == "P" else " (FLUX)"), f"NS_{t}_{'Pack' if garde == 'P' else 'Flux'}_Ice_01", "bleu glacé, x1,2"], COUL["I"]])
    if boucle:
        cols = [["L0", "état stable, vue 1"], ["L1", "état stable, vue 2"]]
        cell = [640, 400]
        bandeau = f"{nom} (en boucle) : état stable"
    else:
        cols = [[str(j), f"tour {j}"] for j in (0, 1, 2, 3, 5, 7)]
        cell = [420, 300]
        bandeau = f"{nom} : déroulé (1 tour ≈ 0,12 s Flux et glace, ≈ 0,07 s Pack)"
    cfg = {"bandeau": bandeau, "motif": "g3_{moment}_{source}.txt", "cellule": cell, "zoom": 1.0, "colonnes": cols, "lignes": lignes}
    p = RACINE / "travail" / f"planche_{t}.json"
    p.write_text(json.dumps(cfg, ensure_ascii=False), encoding="utf-8")
    subprocess.run([sys.executable, str(RACINE / "scripts" / "planche.py"), str(p), str(libre(FINAL / f"{t}.png"))], check=True)


def charger(nom):
    brut = (SAVED / f"g3_{nom}.txt").read_text(encoding="utf-8-sig")
    return Image.open(io.BytesIO(base64.b64decode(brut))).convert("RGB")


def recap():
    cible = libre(FINAL / "Recap_12_templates.png")
    col, cw, ch, titre, marge, haut = 4, 640, 360, 96, 16, 120
    im = Image.new("RGB", (marge + col * (cw + marge), haut + 3 * (ch + titre + marge)), (28, 30, 34))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, im.size[0], haut - 20), fill=(45, 70, 110))
    d.text((im.size[0] // 2, (haut - 20) // 2), "12 TEMPLATES (LOTS 3 ET 4) : version retenue de chaque type",
           font=ImageFont.truetype("segoeuib.ttf", 50), fill="white", anchor="mm")
    f1, f2 = ImageFont.truetype("segoeuib.ttf", 38), ImageFont.truetype("segoeui.ttf", 30)
    for n, (t, (nom, boucle, notes, garde, vue)) in enumerate(TYPES.items()):
        x, y = marge + (n % col) * (cw + marge), haut + (n // col) * (ch + titre + marge)
        version = "Pack" if garde == "P" else "Flux"
        d.text((x + 6, y + 4), nom, font=f1, fill=COUL[garde])
        d.text((x + 6, y + 50), f"{version}, {note(notes[garde])} / 5" + ("  ·  boucle" if boucle else ""), font=f2, fill="white")
        src = charger(f"{vue}_{garde}{t}")
        lw, lh = src.size
        w = min(lw, round(lh * cw / ch)); h = min(lh, round(lw * ch / cw))
        g, s = (lw - w) // 2, (lh - h) // 2
        im.paste(src.crop((g, s, g + w, s + h)).resize((cw, ch), Image.LANCZOS), (x, y + titre))
    im.save(cible)
    print("->", cible, im.size)


def main():
    for t in TYPES:
        fiche(t)
    recap()


if __name__ == "__main__":
    main()
