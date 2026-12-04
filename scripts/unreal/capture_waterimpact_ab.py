# Script execute_tool_script : avant/apres de BP_VFXC_WaterImpact (B2 -> A2), 2026-12-03.
# Banc sombre du niveau temporaire /Temp/Untitled_1 (slot y = -20000). Chaque BP est lance seul en Simulate,
# camera proche (sinon les systemes sont ecartes par la distance) ; on alterne vue de cote et vue de dessus
# (chaque capture fait avancer le temps). Ecrit VFX_Lab/Saved/wi_<av|ap>_<j>_<SIDE|TOP>.txt. Aucun asset modifie.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
SC='editor_toolset.toolsets.scene.SceneTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
E='EditorToolset.EditorAppToolset.'
L='EditorToolset.LogsToolset.'
WS='/Temp/Untitled_1.Untitled_1:PersistentLevel.WorldSettings'
BPS=[('/Game/VFXCreator/A_Supprimer/Composed/BP_VFXC_WaterImpact_avant_A2','av'),('/Game/VFXCreator/Templates/3_Complexes/BP_VFXC_WaterImpact','ap')]
Y=-20000; N=14
SIDE=({'x':-900,'y':Y,'z':2180},{'pitch':-6,'yaw':0,'roll':0})
TOP=({'x':0,'y':Y,'z':3100},{'pitch':-90,'yaw':0,'roll':0})
def call(n, k):
    r=execute_tool(n, json.dumps(k)); r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def cap(nm, v):
    c=call(E+'CaptureViewport', {'captureTransform':{'location':v[0],'rotation':v[1]},'annotations':{'gridSpacing':0,'gridExtent':0,'gridHeight':0,'maxLabelDistance':0,'classFilter':{'refPath':'/Script/Engine.Actor'},'maxLabels':0},'bShowUI':False})
    call(A+'write_file', {'file_path':'C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/'+nm+'.txt','content':c['image']['data']})
def nerr():
    return len(call(L+'GetLogEntries',{'category':'','pattern':'Blueprint Runtime Error|effet non cree|Error initializing','maxEntries':5000}))
def run():
    o={}
    call(O+'set_properties', {'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.03})})
    for p,k in BPS:
        n0=nerr()
        call(E+'SetCameraTransform', {'transform':{'location':SIDE[0],'rotation':SIDE[1]}})
        a=call(SC+'add_to_scene_from_asset', {'asset_path':p,'name':'WI_'+k,'xform':{'location':{'x':0,'y':Y,'z':2000}}})
        call(E+'StartPIE', {'options':{'bSimulate':True,'playMode':'PlayMode_Simulate','warmupSeconds':0.05}})
        for j in range(N):
            cap('wi_%s_%d_SIDE'%(k,j), SIDE)
            cap('wi_%s_%d_TOP'%(k,j), TOP)
        call(E+'StopPIE', {})
        call(SC+'remove_from_scene', {'actor':a})
        o[k]=nerr()-n0
    call(O+'set_properties', {'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.4})})
    return o
