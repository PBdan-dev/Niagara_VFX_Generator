"""Planches lisibles "original / version Claude" (base C, NS_Sword_Impact).

Entrees : VFX_Lab/Saved/v4_<moment>_<source>.txt (PNG en base64)
Sorties : previews/compare_impact/<nom>.png
Usage   : python planche_original_vs_claude.py <planche|controle> <nom_sortie>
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

# Temps mesures : nombre d'images du log x 2 ms, pour la premiere capture.
MOMENTS = [("c1", "≈ 0,02 s"), ("c2", "≈ 0,06 s"), ("c3", "≈ 0,11 s"), ("c4", "≈ 0,18 s")]

LIGNE_ORIGINAL = ("ORIG", ["ORIGINAL", "NS_Sword_Impact", "(pack)"], (235, 235, 235))
PLANCHES = {
    "planche": (
        "Même effet, seuls 2 paramètres changent : couleur et échelle",
        [
            LIGNE_ORIGINAL,
            (
                "ICE2",
                ["VERSION CLAUDE", "NS_Impact_Ice_02", "bleu glacé, x1,2"],
                (120, 200, 255),
            ),
        ],
    ),
    "controle": (
        "Contrôle : le template par défaut doit ressembler à l'original",
        [
            LIGNE_ORIGINAL,
            ("TPL2", ["TEMPLATE", "NS_T_Impact", "par défaut"], (255, 215, 120)),
        ],
    ),
}


def police(taille, gras=False):
    noms = ("segoeuib.ttf", "arialbd.ttf") if gras else ("segoeui.ttf", "arial.ttf")
    for nom in noms:
        try:
            return ImageFont.truetype(nom, taille)
        except OSError:
            continue
    return ImageFont.load_default()


def charger(moment, source):
    texte = (SOURCE / f"v4_{moment}_{source}.txt").read_text(encoding="utf-8-sig")
    image = Image.open(io.BytesIO(base64.b64decode(texte))).convert("RGB")
    largeur, hauteur = image.size
    x = (largeur - hauteur) // 2
    return image.crop((x, 0, x + hauteur, hauteur))


def main():
    bandeau, lignes = PLANCHES[sys.argv[1]]
    cible = SORTIE / sys.argv[2]
    if cible.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {cible}")
    SORTIE.mkdir(parents=True, exist_ok=True)

    cellule, marge, gauche, haut_bandeau, haut_colonnes = 520, 12, 400, 100, 70
    largeur = gauche + len(MOMENTS) * (cellule + marge)
    haut = haut_bandeau + haut_colonnes
    planche = Image.new(
        "RGB", (largeur, haut + len(lignes) * (cellule + marge)), (24, 26, 30)
    )
    dessin = ImageDraw.Draw(planche)
    dessin.rectangle((0, 0, largeur, haut_bandeau - 10), fill=(45, 70, 110))
    dessin.text(
        (largeur // 2, (haut_bandeau - 10) // 2),
        bandeau,
        font=police(44, gras=True),
        fill="white",
        anchor="mm",
    )
    dessin.text((20, haut_bandeau + 18), "Temps écoulé →", font=police(30), fill="white")
    for c, (_, temps) in enumerate(MOMENTS):
        x = gauche + c * (cellule + marge) + cellule // 2
        dessin.text(
            (x, haut_bandeau + haut_colonnes // 2),
            temps,
            font=police(38, gras=True),
            fill="white",
            anchor="mm",
        )
    for r, (source, titre, couleur) in enumerate(lignes):
        y0 = haut + r * (cellule + marge)
        for i, texte in enumerate(titre):
            dessin.text(
                (20, y0 + cellule // 2 - 80 + i * 54),
                texte,
                font=police(42 if i == 0 else 34, gras=(i == 0)),
                fill=couleur,
            )
        for c, (moment, _) in enumerate(MOMENTS):
            vignette = charger(moment, source).resize((cellule, cellule), Image.LANCZOS)
            planche.paste(vignette, (gauche + c * (cellule + marge), y0))
    planche.save(cible)
    print("->", cible, planche.size)


if __name__ == "__main__":
    main()
