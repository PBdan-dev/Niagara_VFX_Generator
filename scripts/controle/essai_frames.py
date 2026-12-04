"""Essai : mode frames (chrono, determinisme, amorce)."""
import base64, io, json, sys, time
from mcp_ue import Unreal
from PIL import Image, ImageChops, ImageStat
ue = Unreal()
code = open(__file__.replace("essai_frames.py", "banc_ue.py"), encoding="utf-8").read()
V = {"face": [{"x": -3500, "y": 20000, "z": 3500}, {"pitch": -5, "yaw": 0, "roll": 0}],
     "dessus": [{"x": 0, "y": 20000, "z": 7500}, {"pitch": -89.9, "yaw": 0, "roll": 0}]}
P = {"mode": "frames", "ns": "/Game/VFXCreator/Test/Exercice_02/NS_C_IceSpell_v2",
     "C": {"x": 0, "y": 20000, "z": 3000}, "L": 3000, "fond": "Dark", "tick": 1/60,
     "times": [1.0, 1.0], "vues": V, "amorce": int(sys.argv[1])}
t = time.time()
r = ue.script(code.replace("P = {}", "P = " + json.dumps(P), 1))
print(round(time.time() - t, 1), "s", r["frames"][0]["fov"])
ims = []
for k, f in enumerate(r["frames"]):
    for n, d in f["img"].items():
        im = Image.open(io.BytesIO(base64.b64decode(d))).convert("RGB")
        im.save("../../travail/controle/essai_%s_%d_a%s.png" % (n, k, sys.argv[1]))
        ims.append((n, k, im))
for n in V:
    a = [i for (m, k, i) in ims if m == n]
    print(n, "ecart moyen entre 2 poses :", [round(x, 2) for x in ImageStat.Stat(ImageChops.difference(a[0], a[1])).mean])
