"""Planches finales des reprises v2 : une par type, trois lignes titrees.

Lignes : ANCIENNE VERSION / NOUVELLE VERSION v2 / MEILLEURE VERSION PACK (reference),
chacune avec une ligne "Structure : ...". Appelle planche.py. N'ecrase jamais un fichier.
"""
import json
import pathlib
import subprocess
import sys

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent
OR, GRIS, VERT = "#ffd778", "#ebebeb", "#9be39b"

# type : (bandeau, motif, colonnes, [(source, titre, nom, structure, couleur), ...])
PLANCHES = {
    "Lightning": ("ÉCLAIR : ancienne, v2, Pack", "x1_{moment}_{source}.txt", (0, 1, 2, 3, 4, 6, 8), [
        ("XOLD", "ANCIENNE VERSION", "NS_T_Lightning_Flux", "Structure : sprites", GRIS),
        ("XV2", "NOUVELLE VERSION v2", "NS_T_Lightning_v2", "Structure : 2 ribbons (beams) + sprites", OR),
        ("XPK", "MEILLEURE VERSION PACK (référence)", "NS_T_Lightning (Buff_Lightning)", "Structure : sprites + flipbook 3×3", GRIS)]),
    "Water": ("EAU : ancienne, v2, Pack", "w4_{moment}_{source}.txt", (0, 1, 2, 3, 4, 5, 6), [
        ("WOLD", "ANCIENNE VERSION", "NS_T_Water_Flux", "Structure : sprites", GRIS),
        ("WV2", "NOUVELLE VERSION v2", "NS_T_Water_v2", "Structure : sprites + flipbook 4×4 procédural", OR),
        ("WPK", "MEILLEURE VERSION PACK (référence)", "NS_ky_hit_water", "Structure : meshes + sprites", GRIS)]),
    "Fire": ("FEU : ancienne, v2 (Pack reprise), Pack", "f4_{moment}_{source}.txt", (4, 6, 8, 10, 12, 14), [
        ("FOLD", "ANCIENNE VERSION", "NS_T_Fire_Flux", "Structure : sprites", GRIS),
        ("FV2", "NOUVELLE VERSION v2", "NS_T_Fire_v2 (Pack reprise)", "Structure : flipbooks 8×4 et 10×6", OR),
        ("FPK", "MEILLEURE VERSION PACK (référence)", "NS_T_Fire", "Structure : flipbooks 8×4 et 10×6", GRIS)]),
    "Heal": ("SOIN : ancienne, v2, Pack", "w4_{moment}_{source}.txt", (0, 1, 2, 3, 4, 6, 8), [
        ("HOLD", "ANCIENNE VERSION", "NS_T_Heal_Flux", "Structure : sprites", GRIS),
        ("HV2", "NOUVELLE VERSION v2", "NS_T_Heal_v2", "Structure : sprites + mesh (colonne)", OR),
        ("HPK", "MEILLEURE VERSION PACK (référence)", "NS_T_Heal", "Structure : sprites + flipbook 8×8 + mesh", GRIS)]),
    "LevelUp": ("MONTÉE DE NIVEAU : ancienne, v2, Pack", "w4_{moment}_{source}.txt", (0, 1, 2, 3, 4, 6, 8), [
        ("LOLD", "ANCIENNE VERSION", "NS_T_LevelUp_Flux", "Structure : sprites", GRIS),
        ("LV2", "NOUVELLE VERSION v2", "NS_T_LevelUp_v2", "Structure : mesh (cylindre) + sprites", OR),
        ("LPK", "MEILLEURE VERSION PACK (référence)", "NS_T_LevelUp", "Structure : sprites + flipbook 3×3 + mesh", GRIS)]),
    "Beam": ("RAYON : ancienne, v2, Pack", "b1_{moment}_{source}.txt", (2, 4, 6, 8, 10, 11), [
        ("BOLD", "ANCIENNE VERSION", "NS_T_Beam_Flux (texture fixe)", "Structure : ribbon + sprites", GRIS),
        ("BV2", "NOUVELLE VERSION v2", "NS_T_Beam_v2 (texture qui défile)", "Structure : ribbon + sprites", OR),
        ("BPK", "MEILLEURE VERSION PACK (référence)", "NS_Mage_EnergyBeam", "Structure : non relevée", GRIS)]),
    "MagicCircle": ("CERCLE MAGIQUE : même instant, trois caméras", "m1_{moment}_{source}.txt", None, None),
}


def main():
    # Le feu ancien n'a ete filme qu'a la serie f2 (meme camera) : copie sous le nom f4.
    sv = RACINE / "VFX_Lab" / "Saved"
    for j in range(16):
        src, dst = sv / f"f2_{j}_FOLD.txt", sv / f"f4_{j}_FOLD.txt"
        if src.exists() and not dst.exists():
            dst.write_bytes(src.read_bytes())
    for typ, (bandeau, motif, moments, lignes) in PLANCHES.items():
        if lignes is None:
            continue
        cfg = {"bandeau": bandeau, "motif": motif, "cellule": [300, 210], "zoom": 1.0,
               "colonnes": [[str(m), str(m)] for m in moments],
               "lignes": [[s, [t, n, st], c] for s, t, n, st, c in lignes]}
        conf = ICI / "planches" / f"final_{typ}_v2.json"
        conf.write_text(json.dumps(cfg, ensure_ascii=False), encoding="utf-8")
        subprocess.run([sys.executable, str(ICI / "planche.py"), str(conf),
                        str(RACINE / "previews" / "final" / f"{typ}_v2.png")], check=True)


if __name__ == "__main__":
    main()
