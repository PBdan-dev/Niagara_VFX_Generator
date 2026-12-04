"""Capture de contrôle des matériaux maîtres : pose des meshes (un par instance) loin de tout (X=60000), un fond sombre,
capture la vue, retire tout. PNG dans previews/materiaux/<nom>.png (numéro libre si existe).
Usage : python capture_materiaux.py <nom_png> <json: [[mesh, materiau_instance, echelle], ...]> [fond]"""
import sys, json, base64, pathlib
sys.path.insert(0, r"C:\Users\pbdan\Claude_Files\Claude_Projects\Niagara VFX Creator\scripts\controle")
from mcp_ue import Unreal
R = pathlib.Path(r"C:\Users\pbdan\Claude_Files\Claude_Projects\Niagara VFX Creator")
CODE = r'''
import json
SC='editor_toolset.toolsets.scene.SceneTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
AT='editor_toolset.toolsets.actor.ActorTools.'
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def ref(p): return p if '.' in p.split('/')[-1] else p+'.'+p.split('/')[-1]
def poser(mesh,mat,loc,rot,sc,nom):
    a=call(SC+'add_to_scene_from_asset',{'asset_path':mesh,'name':nom,'xform':{'location':loc,'rotation':rot,'scale':{'x':sc,'y':sc,'z':sc}}})
    for c in call(AT+'get_components',{'actor':a}):
        if 'StaticMeshComponent' in c['refPath'].split('.')[-1]:
            call(O+'set_properties',{'instance':c,'values':json.dumps({'overrideMaterials':[ref(mat)],'castShadow':False})})
    return a
def run():
    X=60000.0; acteurs=[]
    try:
        n=len(ITEMS)
        for i,it in enumerate(ITEMS):
            mesh,mat,sc=it[0],it[1],it[2]
            rot=it[3] if len(it)>3 else [0,35,0]
            z=it[4] if len(it)>4 else 0
            y=(i-(n-1)/2.0)*260.0
            acteurs.append(poser(mesh,mat,{'x':X,'y':y,'z':z},{'pitch':rot[0],'yaw':rot[1],'roll':rot[2]},sc,'VFXM_Cap_%d'%i))
        pp=call(SC+'add_to_scene_from_class',{'actor_type':{'refPath':'/Script/Engine.PostProcessVolume'},'name':'VFXM_Cap_PP','xform':{'location':{'x':X-8000,'y':0,'z':0}}})
        acteurs.append(pp)
        call(O+'set_properties',{'instance':pp,'values':json.dumps({'bUnbound':True,'settings':{'bOverride_AutoExposureMinBrightness':True,'autoExposureMinBrightness':1.0,
            'bOverride_AutoExposureMaxBrightness':True,'autoExposureMaxBrightness':1.0,'bOverride_AutoExposureBias':True,'autoExposureBias':0.0}})})
        acteurs.append(poser('/Engine/BasicShapes/Plane',FOND,{'x':X+500,'y':0,'z':0},{'pitch':90,'yaw':0,'roll':0},40,'VFXM_Cap_Fond'))
        acteurs.append(poser('/Engine/BasicShapes/Plane',FOND,{'x':X,'y':0,'z':-60},{'pitch':0,'yaw':0,'roll':0},40,'VFXM_Cap_Sol'))
        d=max(500.0,n*230.0)
        c=call('EditorToolset.EditorAppToolset.CaptureViewport',{'captureTransform':{'location':{'x':X-d,'y':0,'z':d*0.45},'rotation':{'pitch':-22,'yaw':0,'roll':0}},
           'annotations':{'gridSpacing':0,'gridExtent':0,'gridHeight':0,'maxLabelDistance':0,'classFilter':{'refPath':'/Script/Engine.Actor'},'maxLabels':0},'bShowUI':False})
        c=call('EditorToolset.EditorAppToolset.CaptureViewport',{'captureTransform':{'location':{'x':X-d,'y':0,'z':d*0.45},'rotation':{'pitch':-22,'yaw':0,'roll':0}},
           'annotations':{'gridSpacing':0,'gridExtent':0,'gridHeight':0,'maxLabelDistance':0,'classFilter':{'refPath':'/Script/Engine.Actor'},'maxLabels':0},'bShowUI':False})
        return {'img':c['image']['data']}
    finally:
        for a in acteurs: call(SC+'remove_from_scene',{'actor':a})
'''
nom, items = sys.argv[1], json.loads(sys.argv[2])
fond = sys.argv[3] if len(sys.argv) > 3 else "/Game/VFXCreator/Materials/M_VFXC_BenchDark"
ue = Unreal()
r = ue.script("ITEMS=%s\nFOND=%r\n" % (json.dumps(items), fond) + CODE)
out = R / "previews" / "materiaux"; out.mkdir(parents=True, exist_ok=True)
f = out / (nom + ".png"); k = 2
while f.exists():
    f = out / ("%s_%02d.png" % (nom, k)); k += 1
f.write_bytes(base64.b64decode(r["img"]))
print(f)
