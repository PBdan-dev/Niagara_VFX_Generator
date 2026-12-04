"""Prepare les masques Flux retenus pour les reprises v2 (textures/v2/).

Bandes raccordables (rendre_raccordable.py) pour l'eclair et le rayon, sprites
(nettoyer_flamme.py puis preparer_sprite.py) pour le reste, et un flipbook
procedural 4x4 de la couronne d'eau. N'ecrase jamais un fichier.
"""
import pathlib
import subprocess
import sys

ICI = pathlib.Path(__file__).resolve().parent
SRC = ICI.parent / "textures" / "v2" / "sources"
OUT = ICI.parent / "textures" / "v2"
PY = sys.executable
P = "20261202-"

BANDES = {
    "T_LightningStrip_Flux": (P + "184501-eclair-bande_01", "haut=0.25", "bas=0.75", "gamma=1.0", "fondu=0.10"),
    "T_BeamFlow_Flux": (P + "184509-rayon-flux_02", "haut=0.20", "bas=0.80", "gamma=1.2", "fondu=0.12"),
}
# nom : (source, noir, fondu du bas, largeur, hauteur, marge, flou)
SPRITES = {
    "T_LightningBranch_Flux": (P + "184502-eclair-branche_02", 30, 0.0, 256, 512, 0.04, 0.6),
    "T_WaterDrop_Flux": (P + "184503-eau-goutte_02", 30, 0.0, 128, 256, 0.05, 0.6),
    "T_WaterCrown_Flux": (P + "184504-eau-couronne_02", 30, 0.15, 512, 512, 0.04, 0.8),
    "T_WaterMist_Flux": (P + "184505-eau-bruine_02", 20, 0.0, 256, 256, 0.04, 0.6),
    "T_FireTongue_Flux": (P + "184506-feu-langues_02", 30, 0.25, 256, 512, 0.04, 0.8),
    "T_HealRing_Flux": (P + "184507-soin-anneau_02", 20, 0.0, 512, 512, 0.03, 0.6),
    "T_LevelShard_Flux": (P + "184510-niveau-eclat_02", 30, 0.0, 128, 256, 0.05, 0.6),
    "T_LevelRing_Flux": (P + "184511-niveau-anneau_02", 20, 0.0, 512, 512, 0.03, 0.6),
    "T_Ember_Flux": (P + "184512-feu-braises_01", 15, 0.0, 128, 128, 0.04, 0.4),
}


def lancer(*args):
    subprocess.run([PY, *map(str, args)], check=True)


def main():
    for nom, (src, *opts) in BANDES.items():
        lancer(ICI / "rendre_raccordable.py", SRC / f"{src}.png", OUT / f"{nom}_gris.png", 512, 128, *opts)
    for nom, (src, noir, fondu, l, h, marge, flou) in SPRITES.items():
        net = OUT / f"{nom}_net.png"
        lancer(ICI / "nettoyer_flamme.py", SRC / f"{src}.png", net, f"noir={noir}", f"fondu={fondu}")
        lancer(ICI / "preparer_sprite.py", net, OUT / f"{nom}_gris.png", l, h, f"marge={marge}", f"flou={flou}", "garder_ratio")
    lancer(ICI / "flipbook_procedural.py", OUT / "T_WaterCrown_Flux_gris.png", OUT / "T_WaterCrown_Flipbook_4x4_gris.png",
           "mode=eau", "grille=4", "cellule=256", "graine=7")


if __name__ == "__main__":
    main()
