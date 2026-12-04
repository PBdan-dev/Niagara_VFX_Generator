import json, time
# Captures du brief 2 (slash unique, 3 murs). Script inline pour execute_tool_script.
# Réglages en tête : VUE, PFX, J0, J1, SEED. Image j = t = j/30 s (warmup), banc sombre du niveau temporaire.
VUE='TQ'; PFX='slb2'; J0=0; J1=11; SEED=0
A='editor_toolset.toolsets.asset.AssetTools.'
SC='editor_toolset.toolsets.scene.SceneTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
AT='editor_toolset.toolsets.actor.ActorTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
WS='/Temp/Untitled_1.Untitled_1:PersistentLevel.WorldSettings'
P='/Game/VFXCreator/Test/Slash_Unique/NS_C_FireSlash_Single'
PP=P+'.NS_C_FireSlash_Single'
C={'x':0,'y':-60000,'z':7905}
def V(dx,dy,dz): return {'x':C['x']+dx,'y':C['y']+dy,'z':C['z']+dz}
VS={'TQ':(V(-352,-352,152),{'pitch':-17,'yaw':45,'roll':0}),'TOP':(V(0,0,430),{'pitch':-90,'yaw':0,'roll':0}),'PRO':(V(-560,0,50),{'pitch':-5,'yaw':0,'roll':0})}
FL='/Script/Niagara.NiagaraFloat'; IN='/Script/Niagara.NiagaraInt32'
def uv(n,t,v,d): return {'defaultValue':{'struct':{'refPath':t},'value':{'value':v}},'description':d,'name':n,'type':{'classStructOrEnum':{'refPath':t}}}
def call(n, k):
    r=execute_tool(n, json.dumps(k)); r=json.loads(json.dumps(r, default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def setseed(s):
    call(S+'AddUserVariables',{'system':{'refPath':PP},'variablesToAdd':[uv('User.Seed',IN,s,'Graine des tirages (forme des flammes, extinction)')]})
def cap(name,v):
    c=call('EditorToolset.EditorAppToolset.CaptureViewport', {'captureTransform':{'location':v[0],'rotation':v[1]},'annotations':{'gridSpacing':0,'gridExtent':0,'gridHeight':0,'maxLabelDistance':0,'classFilter':{'refPath':'/Script/Engine.Actor'},'maxLabels':0},'bShowUI':False})
    if name: call(A+'write_file', {'file_path':'C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/%s.txt'%name,'content':c['image']['data']})
def clear():
    for a in call(SC+'find_actors', {'name':'','tag':'','actor_type':{'refPath':'/Script/Niagara.NiagaraActor'},'collision_channels':[]}):
        call(SC+'remove_from_scene', {'actor':a})
def frame(j):
    clear()
    call(O+'set_properties', {'instance':{'refPath':PP},'values':json.dumps({'warmupTime':j/30.0,'warmupTickDelta':1.0/120.0})})
    a=call(SC+'add_to_scene_from_asset', {'asset_path':P,'name':'SLB','xform':{'location':C}})
    for c in call(AT+'get_components', {'actor':a}):
        if 'Niagara' not in c['refPath'].split('.')[-1]:
            try: call(O+'set_properties', {'instance':c,'values':json.dumps({'bVisible':False})})
            except Exception: pass
    call('EditorToolset.EditorAppToolset.SelectActors',{'actors':[]})
    cap(None,VS[VUE]); cap('%s_%s_%d'%(PFX,VUE,j),VS[VUE])
def run():
    o={}; t0=time.time()
    call(O+'set_properties', {'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.0005})})
    try:
        if SEED: setseed(SEED)
        for j in range(J0,J1): frame(j)
    finally:
        if SEED: setseed(0)
        call(O+'set_properties', {'instance':{'refPath':PP},'values':json.dumps({'warmupTime':0.0})})
        clear()
        call(O+'set_properties', {'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.4})})
        call(A+'save_assets',{'asset_paths':[P]})
    o['dt']=round(time.time()-t0,1)
    return o
