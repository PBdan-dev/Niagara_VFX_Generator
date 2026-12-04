"""Essai : prise large de face a t=1.4, boite detectee (mise au point du cadrage)."""
import sys
from controle import Banc, masque
C = {"x": 0.0, "y": 20000.0, "z": 3000.0}
b = Banc("/Game/VFXCreator/Test/Exercice_02/NS_C_IceSpell_v2", C, 8000.0)
e = b.appel(mode="prep", fond="Dark")
try:
    D0 = 4500.0
    V = {"face": [{"x": -D0, "y": 20000, "z": 3300}, {"pitch": 0, "yaw": 0, "roll": 0}]}
    vide = b.frames([], V)[0][1]["face"]
    im = b.frames([1.4], V)[0][1]["face"]
    print(im.size, masque(im, vide))
    im.save("../../travail/controle/large_face.png")
finally:
    b.appel(mode="fin", ns_avant={"warmupTime": 0, "warmupTickDelta": 0.06666667014360428}, monde_avant={"maxUndilatedFrameTime": 0.4})
