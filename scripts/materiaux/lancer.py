"""Lance un script de construction de matériau maître dans Unreal : python lancer.py <fichier.py> (le fichier définit run())."""
import sys, json
sys.path.insert(0, r"C:\Users\pbdan\Claude_Files\Claude_Projects\Niagara VFX Creator\scripts\controle")
sys.path.insert(0, r"C:\Users\pbdan\Claude_Files\Claude_Projects\Niagara VFX Creator\scripts\materiaux")
from mcp_ue import Unreal
from commun_ue import CODE
ue = Unreal()
corps = open(sys.argv[1], encoding="utf-8").read()
print(json.dumps(ue.script(CODE + "\n" + corps), ensure_ascii=False)[:4000])
