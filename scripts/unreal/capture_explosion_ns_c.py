# Script execute_tool_script (2026-12-03) : captures en Simulate d'une liste d'effets d'explosion, un par un, sur le banc
# sombre de /Temp/Untitled_1 (slot y = -20000), camera proche. Chaque capture fait avancer le temps (~0,1 s).
# ITEMS = [(chemin d'asset, prefixe, z)] ; ecrit VFX_Lab/Saved/<pfx>_<j>.txt (vue 3/4 legerement plongeante).
import json, time
A='editor_toolset.toolsets.asset.AssetTools.'
SC='editor_toolset.toolsets.scene.SceneTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
E='EditorToolset.EditorAppToolset.'
L='EditorToolset.LogsToolset.'
WS='/Temp/Untitled_1.Untitled_1:PersistentLevel.WorldSettings'
ITEMS=[('/Game/VFXCreator/Templates/3_Complexes/NS_C_Explosion','xc',2000)]
Y=-20000; N=16
CAM=({'x':-1150,'y':Y-450,'z':2330},{'pitch':-10,'yaw':21,'roll':0})
def call(n, k):
    r=execute_tool(n, json.dumps(k)); r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def nerr(): return len(call(L+'GetLogEntries',{'category':'','pattern':'Blueprint Runtime Error|effet non cree|Error initializing','maxEntries':5000}))
def run():
    o={}
    call(O+'set_properties', {'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.03})})
    for p,k,z in ITEMS:
        n0=nerr(); t=time.time()
        call(E+'SetCameraTransform', {'transform':{'location':CAM[0],'rotation':CAM[1]}})
        a=call(SC+'add_to_scene_from_asset', {'asset_path':p,'name':'EX_'+k,'xform':{'location':{'x':0,'y':Y,'z':z}}})
        call(E+'StartPIE', {'options':{'bSimulate':True,'playMode':'PlayMode_Simulate','warmupSeconds':0.02}})
        for j in range(N):
            c=call(E+'CaptureViewport', {'captureTransform':{'location':CAM[0],'rotation':CAM[1]},'annotations':{'gridSpacing':0,'gridExtent':0,'gridHeight':0,'maxLabelDistance':0,'classFilter':{'refPath':'/Script/Engine.Actor'},'maxLabels':0},'bShowUI':False})
            call(A+'write_file', {'file_path':'C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/%s_%d.txt'%(k,j),'content':c['image']['data']})
        call(E+'StopPIE', {})
        call(SC+'remove_from_scene', {'actor':a})
        o[k]={'err':nerr()-n0,'s':round(time.time()-t,1)}
    call(O+'set_properties', {'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.4})})
    return o
