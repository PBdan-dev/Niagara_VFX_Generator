# Brief 3, étape 4 : règle l'échelle de la lumière de Haze (K), refresh, compile, capture TQ aux images JS, enregistre.
import json, time
K='200000.0'; PFX='slb3k'; JS=(3,)
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
SC_='editor_toolset.toolsets.scene.SceneTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
AT='editor_toolset.toolsets.actor.ActorTools.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
T='/Game/VFXCreator/Test/Slash_Unique/NS_C_FireSlash_Single'; PP=T+'.NS_C_FireSlash_Single'
WS='/Temp/Untitled_1.Untitled_1:PersistentLevel.WorldSettings'
C={'x':0,'y':-60000,'z':7905}
TQ=({'x':-352,'y':-60352,'z':8057},{'pitch':-17,'yaw':45,'roll':0})
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ss(a,b,x): s='saturate(((%s) - %s) / %s)'%(x,a,b-a); return '(%s * %s * (3.0 - 2.0 * %s))'%(s,s,s)
TP='(Particles.Age * 0.6 / User.LifeTime)'
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary',{'system':sr(T)})['emitters']]
def comp():
    time.sleep(0.5)
    for _ in range(100):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    return {'err':cs['bHasErrors']}
def refresh():
    for e in ems():
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,'EmitterUpdateScript','SpawnBurst_Instantaneous'),'bEnabled':False}); comp()
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,'EmitterUpdateScript','SpawnBurst_Instantaneous'),'bEnabled':True}); comp()
def cap(name):
    c=call('EditorToolset.EditorAppToolset.CaptureViewport',{'captureTransform':{'location':TQ[0],'rotation':TQ[1]},'annotations':{'gridSpacing':0,'gridExtent':0,'gridHeight':0,'maxLabelDistance':0,'classFilter':{'refPath':'/Script/Engine.Actor'},'maxLabels':0},'bShowUI':False})
    if name: call(A+'write_file',{'file_path':'C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/%s.txt'%name,'content':c['image']['data']})
def clear():
    for a in call(SC_+'find_actors',{'name':'','tag':'','actor_type':{'refPath':'/Script/Niagara.NiagaraActor'},'collision_channels':[]}):
        call(SC_+'remove_from_scene',{'actor':a})
def frame(j):
    clear()
    call(O+'set_properties',{'instance':{'refPath':PP},'values':json.dumps({'warmupTime':j/30.0,'warmupTickDelta':1.0/120.0})})
    a=call(SC_+'add_to_scene_from_asset',{'asset_path':T,'name':'SLB','xform':{'location':C}})
    for c in call(AT+'get_components',{'actor':a}):
        if 'Niagara' not in c['refPath'].split('.')[-1]:
            try: call(O+'set_properties',{'instance':c,'values':json.dumps({'bVisible':False})})
            except Exception: pass
    call('EditorToolset.EditorAppToolset.SelectActors',{'actors':[]})
    cap(None); cap('%s_TQ_%d'%(PFX,j))
def run():
    o={}
    top=call(S+'GetScriptStackTopology',{'scriptRef':ref('Haze','ParticleUpdateScript')})
    m=[x['moduleName'] for x in top['modules'] if x['bIsSetParametersModule'] and any(i['name']=='Particles.Color' for i in x['inputs'])][0]
    pres='(step(0.02, %s) * (1.0 - %s))'%(TP,ss(0.35,0.5,TP))
    heat='(0.30 * %s * (1.0 - %s))'%(ss(0.03,0.09,TP),ss(0.13,0.21,TP))
    # Couleur (255,140,60) sRGB linéarisée (pow 2,2) : la couleur d'une lumière est lue en linéaire.
    x='float4(float3(1.0, 0.2674, 0.0415) * %s * %s * (0.35 + 1.2 * %s), 1.0)'%(K,pres,heat)
    call(S+'SetStackInputData',{'stackInputRef':ref('Haze','ParticleUpdateScript',m,['Particles.Color']),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
    o['c0']=comp(); refresh(); o['c']=comp(); o['m']=m
    if not o['c']['err']: call(A+'save_assets',{'asset_paths':[T]})
    call(O+'set_properties',{'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.0005})})
    try:
        for j in JS: frame(j)
    finally:
        call(O+'set_properties',{'instance':{'refPath':PP},'values':json.dumps({'warmupTime':0.0})})
        clear()
        call(O+'set_properties',{'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.4})})
        call(A+'save_assets',{'asset_paths':[T]})
    return o
