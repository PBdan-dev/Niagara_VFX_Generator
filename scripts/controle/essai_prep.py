"""Essai : mode prep de banc_ue.py sur un NS (mise au point du banc)."""
import json, sys, time
from mcp_ue import Unreal

ue = Unreal()
code = open(__file__.replace("essai_prep.py", "banc_ue.py"), encoding="utf-8").read()
P = {"mode": sys.argv[1] if len(sys.argv) > 1 else "prep",
     "ns": "/Game/VFXCreator/Test/Exercice_02/NS_C_IceSpell_v2",
     "C": {"x": 0, "y": 20000, "z": 3000}, "L": 3000, "fond": "Dark",
     "times": [0.2, 0.6, 1.0, 1.4, 2.0, 2.6, 3.4]}
if len(sys.argv) > 2:
    P.update(json.loads(sys.argv[2]))
t = time.time()
r = ue.script(code.replace("P = {}", "P = " + json.dumps(P), 1))
print(round(time.time() - t, 1), "s")
print(json.dumps(r)[:3000])
