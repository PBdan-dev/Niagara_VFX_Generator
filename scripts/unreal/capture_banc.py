# NOTE 03/12 : apres usage, remettre maxUndilatedFrameTime a 0.4 (valeur par defaut) sur le niveau temporaire,
# sinon tout le niveau joue au ralenti (cause de la lenteur vue par PB sur l'eau Bake).
# Script execute_tool_script generique : captures deterministes sur le banc sombre (/Temp/Untitled_1).
# Remplacer la ligne JOBS. Chaque travail : (asset NS, prefixe, pas de temps, nb d'images, {vue: (position, rotation)}).
# Vues FOUDRE : cote a 10 m, 3/4 plongeant a 11 m. Ecrit VFX_Lab/Saved/<pfx>_<j>_<vue>.txt.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
SC='editor_toolset.toolsets.scene.SceneTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
AT='editor_toolset.toolsets.actor.ActorTools.'
WS='/Temp/Untitled_1.Untitled_1:PersistentLevel.WorldSettings'
R0={'pitch':0,'yaw':0,'roll':0}
VF={'SIDE':({'x':-1000,'y':-20000,'z':2300},R0),'TQ':({'x':-731,'y':-20731,'z':2676},{'pitch':-20,'yaw':45,'roll':0})}
JOBS=[('/Game/VFXCreator/Templates/Flux/NS_T_Lightning_v3','cl3',0.0375,24,VF)]
C={'x':0,'y':-20000,'z':2000}
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def cap(pfx,j,src,v):
    c=call('EditorToolset.EditorAppToolset.CaptureViewport', {'captureTransform':{'location':v[0],'rotation':v[1]},'annotations':{'gridSpacing':0,'gridExtent':0,'gridHeight':0,'maxLabelDistance':0,'classFilter':{'refPath':'/Script/Engine.Actor'},'maxLabels':0},'bShowUI':False})
    if pfx: call(A+'write_file', {'file_path':'C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/%s_%d_%s.txt'%(pfx,j,src),'content':c['image']['data']})
def clear():
    for a in call(SC+'find_actors', {'name':'','tag':'','actor_type':{'refPath':'/Script/Niagara.NiagaraActor'},'collision_channels':[]}):
        call(SC+'remove_from_scene', {'actor':a})
def spawn(p):
    a=call(SC+'add_to_scene_from_asset', {'asset_path':p,'name':'BK','xform':{'location':C}})
    for c in call(AT+'get_components', {'actor':a}):
        if 'Niagara' not in c['refPath'].split('.')[-1]:
            try: call(O+'set_properties', {'instance':c,'values':json.dumps({'bVisible':False})})
            except Exception: pass
def run():
    call(O+'set_properties', {'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.0005})})
    for p,pfx,dt,n,vs in JOBS:
        P=p+'.'+p.split('/')[-1]
        for j in range(n):
            clear()
            call(O+'set_properties', {'instance':{'refPath':P},'values':json.dumps({'warmupTime':(j+1)*dt,'warmupTickDelta':1.0/120.0})})
            spawn(p)
            for src,v in vs.items():
                cap(None,0,'',v)
                cap(pfx,j,src,v)
        call(O+'set_properties', {'instance':{'refPath':P},'values':json.dumps({'warmupTime':0.0})})
    clear()
    return {'ok':[j[1] for j in JOBS]}
