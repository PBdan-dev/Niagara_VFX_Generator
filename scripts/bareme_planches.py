"""Planches et GIF du barème des effets retenus (2026-12-03), à partir des captures VFX_Lab/Saved/<pfx>_<j>.txt.
Appelle planche_crop.py pour chaque effet, puis la planche récapitulative previews/final/Bareme_retenus.png."""
import subprocess, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
PC = str(ROOT / "scripts" / "planche_crop.py")
OUT = ROOT / "previews" / "final" / "bareme"
OUT.mkdir(parents=True, exist_ok=True)
BOX = "0.15,0.0,0.85,1.0"
EFF = [  # nom, préfixe, images, note
    ("NS_T_Lightning_Proc", "rLP", "2,5,8,12,16,22", "4,25"),
    ("NS_T_Lightning_Strike_Baked", "rLS", "1,3,5,8,12,18", "4,5"),
    ("NS_T_Lightning_Continuous_Flux", "rLC", "1,4,8,12,16,19", "2,5"),
    ("NS_T_Fire_Pack", "rFP", "2,6,10,14,17,19", "3,5"),
    ("NS_T_Fire_Candle_Baked", "rFC", "2,6,10,14,17,19", "3,5"),
    ("NS_T_Water_Flux", "rWF", "1,3,6,9,13,18", "4,0"),
    ("NS_T_Water_Splash_Flux", "rWS", "1,3,6,9,13,18", "4,0"),
    ("NS_C_Explosion", "rEX", "1,3,6,10,16,19", "4,25"),
]
for nom, p, idx, note in EFF:
    subprocess.run([sys.executable, PC, str(OUT / (nom + ".png")), idx,
                    p + "F:Face", p + "P:Profil", p + "T:Dessus", "--box", BOX,
                    "--gif", str(OUT / (nom + ".gif")), p + "F"], check=True)
rows = ["%sF:%s  (%s / 5)" % (p, nom, note) for nom, p, idx, note in EFF]
subprocess.run([sys.executable, PC, str(ROOT / "previews" / "final" / "Bareme_retenus.png"),
                "2,5,8,12,16,19"] + rows + ["--box", BOX], check=True)
print("ok")
