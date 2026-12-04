# NOTE 03/12 : apres usage, remettre maxUndilatedFrameTime a 0.4 (valeur par defaut) sur le niveau temporaire,
# sinon tout le niveau joue au ralenti (cause de la lenteur vue par PB sur l'eau Bake).
# Script pour execute_tool_script : captures A contre B sur le banc sombre (/Temp/Untitled_1), meme cadrage par exemple.
# Vue SIDE = l'angle de cuisson du flipbook ; vue TQ = 3/4 plongeant (montre la limite du flipbook a un seul angle).
# Temps deterministe : warmupTime sur l'asset systeme avant chaque apparition. K choisit le travail.
import json
K=0
A='editor_toolset.toolsets.asset.AssetTools.'
SC='editor_toolset.toolsets.scene.SceneTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
AT='editor_toolset.toolsets.actor.ActorTools.'
WS='/Temp/Untitled_1.Untitled_1:PersistentLevel.WorldSettings'
R0={'pitch':0,'yaw':0,'roll':0}
V1={'SIDE':({'x':-420,'y':-20000,'z':2126},R0),'TQ':({'x':-294,'y':-20294,'z':2300},{'pitch':-30,'yaw':45,'roll':0})}
V2={'SIDE':({'x':-1250,'y':-20000,'z':2405},R0),'TQ':({'x':-826,'y':-20826,'z':2875},{'pitch':-30,'yaw':45,'roll':0})}
W='/Game/VFXCreator/Generated/Water/'
JOBS=[(W+'NS_Water_A1_Petite','ca1',0.05,V1),(W+'NS_Water_B1_Petite','cb1',0.05,V1),
      (W+'NS_Water_A2_Plouf','ca2',0.066,V2),(W+'NS_Water_B2_Plouf','cb2',0.066,V2)]
N=32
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
    p,pfx,dt,vs=JOBS[K]
    P=p+'.'+p.split('/')[-1]
    for j in range(N):
        clear()
        call(O+'set_properties', {'instance':{'refPath':P},'values':json.dumps({'warmupTime':(j+1)*dt,'warmupTickDelta':1.0/60.0})})
        spawn(p)
        for src,v in vs.items():
            cap(None,0,'',v)
            cap(pfx,j,src,v)
    call(O+'set_properties', {'instance':{'refPath':P},'values':json.dumps({'warmupTime':0.0})})
    clear()
    return {'ok':pfx}
