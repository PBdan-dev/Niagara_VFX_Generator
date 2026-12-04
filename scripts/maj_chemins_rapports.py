"""Met a jour, dans les rapports Markdown, les chemins des NS deplaces dans Pack/ et Flux/.

/Game/VFXCreator/Templates/NS_T_X      -> Templates/Pack/NS_T_X (ou Flux/ si _Flux)
/Game/VFXCreator/Generated/NS_X        -> Generated/Pack/ ou Generated/Flux/
Ecrit une copie .avant_tri.md de chaque fichier modifie dans _a_supprimer (jamais d'ecrasement).
Usage : python maj_chemins_rapports.py <fichier.md> [...]
"""
import pathlib
import re
import shutil
import sys

POUBELLE = pathlib.Path(r"C:\Users\pbdan\Claude_Files\_a_supprimer\Niagara_VFX_Creator_2026-12-02\rapports_avant_tri")
MOTIF = re.compile(r"(/Game/VFXCreator/|(?<![\w/])|`)(Templates|Generated)/(NS_[A-Za-z0-9_]+)")


def remplace(m):
    debut, base, nom = m.group(1), m.group(2), m.group(3)
    return f"{debut}{base}/{'Flux' if '_Flux' in nom else 'Pack'}/{nom}"


def main():
    POUBELLE.mkdir(parents=True, exist_ok=True)
    for f in map(pathlib.Path, sys.argv[1:]):
        txt = f.read_text(encoding="utf-8")
        neuf, n = MOTIF.subn(remplace, txt)
        if n:
            copie = POUBELLE / (f.stem + ".avant_tri.md")
            if not copie.exists():
                shutil.copy2(f, copie)
            f.write_text(neuf, encoding="utf-8")
        print(f.name, ":", n, "chemin(s) mis a jour")


if __name__ == "__main__":
    main()
