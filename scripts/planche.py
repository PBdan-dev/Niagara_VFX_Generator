"""Planche generique : une ligne par effet, une colonne par instant.

Usage : python planche.py <config.json> <sortie.png>
Config :
  bandeau   : texte du haut
  colonnes  : [[moment, titre], ...]
  lignes    : [[source, [titre, sous-titre, ...], "#couleur"], ...]
  motif     : nom du fichier base64, ex. "st_{moment}_{source}.txt"
  cellule   : [largeur, hauteur] (facultatif, 520 x 520)
  zoom      : part de la hauteur gardee au centre (facultatif, 1.0)
  decalage  : [dx, dy] en part de la hauteur (facultatif)
  bas       : [titre, image relative a la racine] (facultatif)
N'ecrase jamais un fichier existant.
"""
import base64
import io
import json
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

RACINE = pathlib.Path(__file__).resolve().parent.parent
SOURCE = RACINE / "VFX_Lab" / "Saved"


def police(taille, gras=False):
    noms = ("segoeuib.ttf", "arialbd.ttf") if gras else ("segoeui.ttf", "arial.ttf")
    for nom in noms:
        try:
            return ImageFont.truetype(nom, taille)
        except OSError:
            continue
    return ImageFont.load_default()


def ajuster(dessin, texte, largeur, taille, gras=False):
    while taille > 14 and dessin.textlength(texte, font=police(taille, gras)) > largeur:
        taille -= 1
    return police(taille, gras)


def charger(nom, cellule, zoom, decalage):
    texte = (SOURCE / nom).read_text(encoding="utf-8-sig")
    image = Image.open(io.BytesIO(base64.b64decode(texte))).convert("RGB")
    lw, lh = image.size
    h = lh * zoom
    w = h * cellule[0] / cellule[1]
    if w > lw:
        w, h = lw, lw * cellule[1] / cellule[0]
    cx, cy = lw / 2 + decalage[0] * lh, lh / 2 + decalage[1] * lh
    cadre = (round(cx - w / 2), round(cy - h / 2), round(cx + w / 2), round(cy + h / 2))
    return image.crop(cadre).resize(cellule, Image.LANCZOS)


def main():
    cfg = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    cible = pathlib.Path(sys.argv[2])
    if cible.exists():
        raise SystemExit(f"Existe deja, rien n'est ecrase : {cible}")
    cible.parent.mkdir(parents=True, exist_ok=True)

    cellule = tuple(cfg.get("cellule", (520, 520)))
    zoom, decalage = cfg.get("zoom", 1.0), cfg.get("decalage", (0, 0))
    marge, gauche, h_bandeau, h_col = 12, 430, 100, 70
    colonnes, lignes = cfg["colonnes"], cfg["lignes"]
    largeur = gauche + len(colonnes) * (cellule[0] + marge)
    haut = h_bandeau + h_col
    hauteur = haut + len(lignes) * (cellule[1] + marge)
    bas = None
    if cfg.get("bas"):
        bas = Image.open(RACINE / cfg["bas"][1]).convert("RGB")
        hauteur += bas.size[1] + 2 * marge

    planche = Image.new("RGB", (largeur, hauteur), (24, 26, 30))
    d = ImageDraw.Draw(planche)
    d.rectangle((0, 0, largeur, h_bandeau - 10), fill=(45, 70, 110))
    f = ajuster(d, cfg["bandeau"], largeur - 40, 44, True)
    d.text((largeur // 2, (h_bandeau - 10) // 2), cfg["bandeau"], font=f, fill="white", anchor="mm")
    d.text((20, h_bandeau + 18), "Temps écoulé →", font=police(30), fill="white")
    for c, (_, titre) in enumerate(colonnes):
        x = gauche + c * (cellule[0] + marge) + cellule[0] // 2
        d.text((x, h_bandeau + h_col // 2), titre, font=police(36, True), fill="white", anchor="mm")
    for r, (source, textes, couleur) in enumerate(lignes):
        y0 = haut + r * (cellule[1] + marge)
        y = y0 + cellule[1] // 2 - 27 * len(textes)
        for i, texte in enumerate(textes):
            f = ajuster(d, texte, gauche - 36, 42 if i == 0 else 30, i == 0)
            d.text((20, y), texte, font=f, fill=couleur)
            y += 56 if i == 0 else 44
        for c, (moment, _) in enumerate(colonnes):
            nom = cfg["motif"].format(moment=moment, source=source)
            image = charger(nom, cellule, zoom, decalage)
            planche.paste(image, (gauche + c * (cellule[0] + marge), y0))
    if bas is not None:
        y0 = hauteur - bas.size[1] - marge
        f = ajuster(d, cfg["bas"][0], gauche - 36, 36, True)
        d.text((20, y0 + bas.size[1] // 2 - 20), cfg["bas"][0], font=f, fill="white")
        planche.paste(bas, (gauche, y0))
    planche.save(cible)
    print("->", cible, planche.size)


if __name__ == "__main__":
    main()
