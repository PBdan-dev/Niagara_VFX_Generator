"""Decode les captures base64 (VFX_Lab/Saved/vfx_cap_N.txt) en PNG dans previews/.

Usage : python decoder_captures.py <prefixe> [motif, ex. vfx_cap_0.txt]
N'ecrase jamais un PNG existant : un numero libre est choisi.
"""
import base64
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
SOURCE = RACINE / "VFX_Lab" / "Saved"
SORTIE = RACINE / "previews"


def chemin_libre(prefixe):
    n = 1
    while True:
        cible = SORTIE / f"{prefixe}_{n:02d}.png"
        if not cible.exists():
            return cible
        n += 1


def main():
    prefixe = sys.argv[1] if len(sys.argv) > 1 else "capture"
    motif = sys.argv[2] if len(sys.argv) > 2 else "vfx_cap_*.txt"
    SORTIE.mkdir(exist_ok=True)
    for fichier in sorted(SOURCE.glob(motif)):
        donnees = base64.b64decode(fichier.read_text(encoding="utf-8-sig"))
        if not donnees.startswith(b"\x89PNG"):
            print("IGNORE (pas un PNG) :", fichier)
            continue
        cible = chemin_libre(prefixe)
        cible.write_bytes(donnees)
        print(fichier.name, "->", cible, len(donnees), "octets")


if __name__ == "__main__":
    main()
