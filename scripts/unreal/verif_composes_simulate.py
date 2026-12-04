# Script execute_tool_script : verification apres rangement (2026-12-03). Place les 13 BP retenus
# (Templates/3_Complexes/BP_VFXC_* + Test/BP_Test_TrailDemo) dans le niveau temporaire /Temp/Untitled_1,
# lance Simulate, capture chacun en 3/4 apres ~0,6 s, arrete, retire les acteurs. Aucun asset modifie.
# Ecrit VFX_Lab/Saved/verif_<i>.txt (image base64).
import json
A='editor_toolset.toolsets.asset.AssetTools.'
SC='editor_toolset.toolsets.scene.SceneTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
E='EditorToolset.EditorAppToolset.'
WS='/Temp/Untitled_1.Untitled_1:PersistentLevel.WorldSettings'
C='/Game/VFXCreator/Templates/3_Complexes/'
BPS=[C+'BP_VFXC_'+n for n in ['Campfire','ChainLightning','ElectricBlast','FireExplosion','FireSlash','Fireball','HealSpell','MagicCircle','Meteor','PortalOpen','Summon','WaterImpact']]+['/Game/VFXCreator/Test/BP_Test_TrailDemo']
Y0=-20000; DY=4000
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def run():
    poses=[]; err={}
    for i,p in enumerate(BPS):
        try: poses.append(call(SC+'add_to_scene_from_asset', {'asset_path':p,'name':'VERIF_%d'%i,'xform':{'location':{'x':0,'y':Y0+DY*i,'z':2000}}}))
        except Exception as e: err[p]=str(e)[:200]
    call(O+'set_properties', {'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.03})})
    call(E+'StartPIE', {'options':{'bSimulate':True,'playMode':'PlayMode_Simulate','warmupSeconds':0.6}})
    for i,p in enumerate(BPS):
        c=call(E+'CaptureViewport', {'captureTransform':{'location':{'x':-650,'y':Y0+DY*i-650,'z':2450},'rotation':{'pitch':-25,'yaw':45,'roll':0}},'annotations':{'gridSpacing':0,'gridExtent':0,'gridHeight':0,'maxLabelDistance':0,'classFilter':{'refPath':'/Script/Engine.Actor'},'maxLabels':0},'bShowUI':False})
        call(A+'write_file', {'file_path':'C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/verif_%d.txt'%i,'content':c['image']['data']})
    call(E+'StopPIE', {})
    for a in poses: call(SC+'remove_from_scene', {'actor':a})
    call(O+'set_properties', {'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.4})})
    return {'n':len(poses),'err':err}
