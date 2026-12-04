"""Cree une seule fois le materiau de fond du banc et ses instances sombre / claire.

/Game/VFXCreator/Test/Banc/M_VFXC_BancFond (non eclaire, Emissive = parametre Couleur)
MI_VFXC_BancFond_Dark (gris presque noir) et MI_VFXC_BancFond_Light (gris clair neutre).
Ne refait rien si les assets existent deja.
"""
import json
from mcp_ue import Unreal

ue = Unreal()
A = "editor_toolset.toolsets.asset.AssetTools"
M = "editor_toolset.toolsets.material.MaterialTools"
MI = "editor_toolset.toolsets.material_instance.MaterialInstanceTools"
O = "editor_toolset.toolsets.object.ObjectTools"
DOS = "/Game/VFXCreator/Test/Banc"
MAT = DOS + "/M_VFXC_BancFond"

if not ue.outil(A, "exists", {"path": MAT})["returnValue"]:
    m = ue.outil(M, "create_material", {"folder_path": DOS, "asset_name": "M_VFXC_BancFond"})["returnValue"]
    ue.outil(O, "set_properties", {"instance": m, "values": json.dumps({"ShadingModel": "MSM_Unlit", "TwoSided": True})})
    e = ue.outil(M, "add_expression", {"material_or_function": m, "expression_class": {"refPath": "/Script/Engine.MaterialExpressionVectorParameter"}, "x": -400, "y": 0})["returnValue"]
    ue.outil(O, "set_properties", {"instance": e, "values": json.dumps({"ParameterName": "Couleur", "DefaultValue": {"R": 0.02, "G": 0.02, "B": 0.025, "A": 1}})})
    ue.outil(M, "connect_to_output", {"expression": e, "output_name": "", "material_property": "MP_EmissiveColor"})
    ue.outil(M, "recompile", {"material_or_function": m})
    print("materiau cree", m)

for nom, coul in (("Dark", (0.012, 0.012, 0.016)), ("Light", (0.55, 0.55, 0.55))):
    p = DOS + "/MI_VFXC_BancFond_" + nom
    if ue.outil(A, "exists", {"path": p})["returnValue"]:
        i = {"refPath": p + ".MI_VFXC_BancFond_" + nom}
    else:
        i = ue.outil(MI, "create", {"folder_path": DOS, "asset_name": "MI_VFXC_BancFond_" + nom, "parent": {"refPath": MAT + ".M_VFXC_BancFond"}})["returnValue"]
    print(ue.outil(MI, "set_vector_parameter", {"instance": i, "name": "Couleur", "value": {"r": coul[0], "g": coul[1], "b": coul[2], "a": 1}}))
    print("instance", i)

print(ue.outil(A, "save_assets", {"asset_paths": [MAT, DOS + "/MI_VFXC_BancFond_Dark", DOS + "/MI_VFXC_BancFond_Light"]}))
