"""Sonde : liste les acteurs du niveau courant et chronometre une capture."""
import base64, io, json, time, sys
from mcp_ue import Unreal

ue = Unreal()
S = "editor_toolset.toolsets.scene.SceneTools"
acteurs = ue.outil(S, "find_actors", {"name": "", "tag": "", "collision_channels": []})["returnValue"]
for a in acteurs:
    print(a["refPath"])
t = time.time()
c = ue.outil("EditorToolset.EditorAppToolset", "CaptureViewport", {"captureTransform": {"location": {"x": -1000, "y": -20000, "z": 2300}, "rotation": {"pitch": 0, "yaw": 0, "roll": 0}}, "annotations": {"gridSpacing": 0, "gridExtent": 0, "gridHeight": 0, "maxLabelDistance": 0, "classFilter": {"refPath": "/Script/Engine.Actor"}, "maxLabels": 0}, "bShowUI": False})
print("capture", round(time.time() - t, 2), "s")
rv = c.get("returnValue", c)
print(list(rv.keys()) if isinstance(rv, dict) else type(rv))
from PIL import Image
im = Image.open(io.BytesIO(base64.b64decode(rv["image"]["data"])))
print(im.size)
im.save(sys.argv[1] if len(sys.argv) > 1 else "sonde.png")
