"""Planche annotee v2 : une camera par candidat, temps ralenti.

Entrees : VFX_Lab/Saved/v2_<moment>_<candidat>.txt (PNG en base64)
Sorties : previews/compare_impact/<prefixe>_*.png
Usage   : python planche_compare_impact_v2.py <prefixe> <moment:titre> [...]
Exemple : python planche_compare_impact_v2.py v2 "m1:Debut" "m3:Pic" "m4:Fin"
N'ecrase jamais un fichier existant.
"""
import base64
import io
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

RACINE = pathlib.Path(__file__).resolve().parent.parent
SOURCE = RACINE / "VFX_Lab" / "Saved"
SORTIE = RACINE / "previews" / "compare_impact"

CANDIDATS = [
    ("A", "NS_BasicHit", "sA_Megapack_v1 (StylizedAttacks)", "3 emitters CPU | 3 sprites | max ~253 part."),
    ("B", "NS_Hit", "sA_Megapack_v1 (Projectilevfx)", "6 emitters CPU | 6 sprites | max ~70 part."),
    ("C", "NS_Sword_Impact", "Hack_And_Slash_FX", "4 CPU + 2 GPU actifs | 6 sprites | max 34 part."),
    ("D", "NS_Hit_Ice_Once", "SlashTrail_SoftTofu", "1 CPU + 2 GPU | 2 sprites + 1 mesh | max ~104 part."),
]


def police(taille):
    for nom in ("segoeui.ttf", "arial.ttf"):
        try:
            return ImageFont.truetype(nom, taille)
        except OSError:
            continue
    return ImageFont.load_default()


def enregistrer(image, nom):
    cible = SORTIE / nom
    if cible.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {cible}")
    image.save(cible)
    print("->", cible, image.size)


def main():
    prefixe = sys.argv[1]
    moments = [argument.split(":", 1) for argument in sys.argv[2:]]
    SORTIE.mkdir(parents=True, exist_ok=True)
    cellule, marge, entete, gauche = 480, 10, 120, 150
    planche = Image.new(
        "RGB",
        (
            gauche + len(CANDIDATS) * (cellule + marge),
            entete + len(moments) * (cellule + marge),
        ),
        (24, 26, 30),
    )
    dessin = ImageDraw.Draw(planche)
    for c, (lettre, nom, pack, infos) in enumerate(CANDIDATS):
        x0 = gauche + c * (cellule + marge)
        dessin.text((x0 + 4, 10), f"{lettre}  {nom}", font=police(30), fill="white")
        dessin.text((x0 + 4, 52), pack, font=police(20), fill=(170, 180, 190))
        dessin.text((x0 + 4, 84), infos, font=police(19), fill=(230, 200, 120))
        for r, (moment, _) in enumerate(moments):
            y0 = entete + r * (cellule + marge)
            fichier = SOURCE / f"v2_{moment}_{lettre}.txt"
            brut = base64.b64decode(fichier.read_text(encoding="utf-8-sig"))
            image = Image.open(io.BytesIO(brut)).convert("RGB")
            largeur, hauteur = image.size
            x = (largeur - hauteur) // 2
            carre = image.crop((x, 0, x + hauteur, hauteur))
            enregistrer(carre, f"{prefixe}_{moment}_{lettre}_{nom}.png")
            planche.paste(carre.resize((cellule, cellule), Image.LANCZOS), (x0, y0))
    for r, (_, titre) in enumerate(moments):
        y0 = entete + r * (cellule + marge) + cellule // 2 - 14
        dessin.text((14, y0), titre, font=police(26), fill="white")
    enregistrer(planche, f"{prefixe}_planche.png")


if __name__ == "__main__":
    main()
