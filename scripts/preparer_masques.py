"""Prepare des masques VFX a partir d'images generees (blanc sur noir).

Usage : python preparer_masques.py <dossier_sources> <dossier_sortie> <prefixe>
Sorties, pour chaque image :
  <prefixe>_NN_gris.png  niveaux de gris (L), 512x512
  <prefixe>_NN_rgba.png  masque dans RGB et dans l'alpha, 512x512
et <prefixe>_vignettes.png. N'ecrase jamais un fichier existant.
"""
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

TAILLE = 512
MARGE = 0.08  # marge minimale de chaque cote
SEUIL_NOIR = 10  # niveaux <= seuil ramenes a 0
SEUIL_FORME = 24  # pour trouver la boite de la forme


def enregistrer(image, cible):
    if cible.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {cible}")
    image.save(cible)
    print("->", cible.name, image.mode, image.size)


def preparer(chemin):
    gris = Image.open(chemin).convert("L")
    echelle = 255 / (255 - SEUIL_NOIR)
    gris = gris.point(lambda v: max(0, min(255, round((v - SEUIL_NOIR) * echelle))))
    boite = gris.point(lambda v: 255 if v > SEUIL_FORME else 0).getbbox()
    if boite is None:
        raise SystemExit(f"Image vide : {chemin}")
    # Carre centre sur la forme, assez grand pour garder la marge.
    cx, cy = (boite[0] + boite[2]) / 2, (boite[1] + boite[3]) / 2
    cote = round(max(boite[2] - boite[0], boite[3] - boite[1]) / (1 - 2 * MARGE))
    x, y = round(cx - cote / 2), round(cy - cote / 2)
    carre = Image.new("L", (cote, cote), 0)
    carre.paste(gris, (-x, -y))
    return carre.resize((TAILLE, TAILLE), Image.LANCZOS)


def controler(masque):
    l = TAILLE
    bandes = [(0, 0, l, 8), (0, l - 8, l, l), (0, 0, 8, l), (l - 8, 0, l, l)]
    bord = max(masque.crop(b).getextrema()[1] for b in bandes)
    forme = masque.point(lambda v: 255 if v > SEUIL_FORME else 0).getbbox()
    print("   max bord :", bord, "| forme :", forme, "| min/max :", masque.getextrema())


def main():
    sources, sortie, prefixe = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
    sortie.mkdir(parents=True, exist_ok=True)
    masques = []
    for n, chemin in enumerate(sorted(sources.glob("*.png")), start=1):
        print(chemin.name)
        masque = preparer(chemin)
        controler(masque)
        enregistrer(masque, sortie / f"{prefixe}_{n:02d}_gris.png")
        rgba = Image.merge("RGBA", (masque, masque, masque, masque))
        enregistrer(rgba, sortie / f"{prefixe}_{n:02d}_rgba.png")
        masques.append(masque)

    t, entete = 320, 44
    planche = Image.new("RGB", (len(masques) * (t + 10), t + entete), (40, 44, 52))
    dessin = ImageDraw.Draw(planche)
    try:
        police = ImageFont.truetype("segoeui.ttf", 26)
    except OSError:
        police = ImageFont.load_default()
    for i, masque in enumerate(masques):
        dessin.text((i * (t + 10) + 8, 5), f"Masque {i + 1}", font=police, fill="white")
        planche.paste(masque.resize((t, t)).convert("RGB"), (i * (t + 10), entete))
    enregistrer(planche, sortie / f"{prefixe}_vignettes.png")


if __name__ == "__main__":
    main()
