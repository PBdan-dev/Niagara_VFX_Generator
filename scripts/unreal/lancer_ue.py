"""Lance un script execute_tool_script depuis un fichier, avec des remplacements optionnels.
Usage : python lancer_ue.py <script.py> [NOM=valeur ...]   (remplace la ligne 'NOM=...' en tete du script)"""
import sys, json, re
sys.path.insert(0, r"C:\Users\pbdan\Claude_Files\Claude_Projects\Niagara VFX Creator\scripts\controle")
from mcp_ue import Unreal

code = open(sys.argv[1], encoding="utf-8").read()
for a in sys.argv[2:]:
    k, v = a.split("=", 1)
    code = re.sub(r"(?m)^%s=.*$" % re.escape(k), "%s=%s" % (k, v), code, count=1)
r = Unreal().script(code)
print(json.dumps(r, ensure_ascii=False)[:6000] if not isinstance(r, str) else r[:6000])
