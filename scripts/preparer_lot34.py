"""Prepare les masques Flux retenus pour les lots 3 et 4.

Pour chaque type : nettoyage du fond (nettoyer_flamme.py), puis preparer_sprite.py,
ou rendre_raccordable.py pour le rayon. Sorties dans textures/lot34/.
Usage : python preparer_lot34.py [type ...]   (sans argument : tous)
N'ecrase jamais un fichier (les scripts appeles le refusent).
"""
import pathlib
import subprocess
import sys

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent
SRC = RACINE / "textures" / "lot34" / "sources"
OUT = RACINE / "textures" / "lot34"
PY = sys.executable

# type : (image source, noir, fondu du bas, largeur, hauteur, garder_ratio, marge, flou)
TYPES = {
    "Fire":        ("20261201-235001-feu-langue_02", 40, 0.25, 256, 512, True, 0.05, 1.0),
    "Heal":        ("20261201-235002-soin-croix_02", 40, 0.0, 256, 256, True, 0.08, 0.8),
    "Shield":      ("20261201-235003-bouclier-bulle_03", 25, 0.0, 512, 512, True, 0.03, 0.8),
    "Lightning":   ("20261201-235004-eclair_02", 40, 0.0, 256, 512, True, 0.04, 0.6),
    "Portal":      ("20261201-235007-portail-spirale_03", 25, 0.0, 512, 512, True, 0.03, 0.8),
    "Pickup":      ("20261201-235008-objet-etoile_01", 40, 0.0, 256, 256, True, 0.04, 0.6),
    "LevelUp":     ("20261201-235009-niveau-colonne_03", 25, 0.0, 256, 512, True, 0.03, 0.8),
    "Dust":        ("20261201-235010-poussiere-volute_02", 40, 0.0, 512, 256, True, 0.05, 1.0),
    "Water":       ("20261201-235011-eau-gerbe_02", 40, 0.2, 512, 512, True, 0.05, 0.8),
    "Ambient":     ("20261201-235012-ambiance-feuille_02", 40, 0.0, 256, 512, True, 0.05, 0.8),
    "MagicCircle": (None, 40, 0.0, 512, 512, True, 0.03, 0.6),  # image a choisir
}


def lancer(*args):
    print(" ".join(str(a) for a in args[1:]))
    subprocess.run([PY, *map(str, args)], check=True)


def main():
    choix = sys.argv[1:] or list(TYPES)
    for t in choix:
        if t == "Beam":
            src = SRC / "20261201-235005-rayon-bande_03.png"
            lancer(ICI / "rendre_raccordable.py", src, OUT / "T_Beam_Flux_gris.png", 512, 128, "fondu=0.12", "gamma=1.0", "haut=0.30", "bas=0.70")
            continue
        nom, noir, fondu, l, h, garder, marge, flou = TYPES[t]
        if len(sys.argv) > 2 and t == "MagicCircle":
            nom = sys.argv[2]
        if nom is None:
            print("MagicCircle : image non choisie, ignore")
            continue
        net = OUT / f"{t}_net.png"
        lancer(ICI / "nettoyer_flamme.py", SRC / f"{nom}.png", net, f"noir={noir}", f"fondu={fondu}")
        opts = [f"marge={marge}", f"flou={flou}"] + (["garder_ratio"] if garder else [])
        lancer(ICI / "preparer_sprite.py", net, OUT / f"T_{t}_Flux_gris.png", l, h, *opts)


if __name__ == "__main__":
    main()
