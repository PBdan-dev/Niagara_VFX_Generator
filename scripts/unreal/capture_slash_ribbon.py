import json, time
# Captures du test « ruban continu » (04/12). Dérivé de capture_slash_brief4.py.
# JOBS = liste (variante, vue, préfixe, liste de j) ; t = j/30 s.
# Variantes : 'single' = NS_C_FireSlash_Single (original : warmupTime remis à 0, JAMAIS enregistré ici),
#   'rb0' = Ribbon sans EdgeFade ni Glow, 'rbE' = Ribbon + EdgeFade, 'rbEG' = Ribbon + EdgeFade + Glow.
#   EdgeFade = paramètre scalaire des MI_SlashRibbon_Main/_Back ; Glow = renderer de l'émetteur RibbonGlow (bIsEnabled).
# Vues : TQ (3/4 17°), TOP (dessus, monté à 620 au lieu de 430 pour voir toute la couronne), PRO (profil), TQH (3/4 haute : élévation 45°, azimut TQ + 60°, cible z 30, distance 700).
# SHOWFLAGS : tape « ShowFlag.Volumes 0 » et « ShowFlag.Game 1 » dans la console de l'éditeur (SlateInspector), puis remet 2 à la fin.
JOBS=[('rbE','TQ','v2e',list(range(22))),('rbE','TQH','v2e',list(range(22))),('rbE','TOP','v2e',list(range(22))),('rbE','PRO','v2e',list(range(22)))]
FINAL='rbE'  # v2 : Glow recoupé après essai (bande rouge lisible à l'intérieur de l'anneau)
A='editor_toolset.toolsets.asset.AssetTools.'
SC='editor_toolset.toolsets.scene.SceneTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
AT='editor_toolset.toolsets.actor.ActorTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
MI='editor_toolset.toolsets.material_instance.MaterialInstanceTools.'
SI='SlateInspectorToolset.SlateInspectorToolset.'
WS='/Temp/Untitled_1.Untitled_1:PersistentLevel.WorldSettings'
F='/Game/VFXCreator/Test/Slash_Unique/'
SYS={'single':'NS_C_FireSlash_Single','rb0':'NS_C_FireSlash_Ribbon','rbE':'NS_C_FireSlash_Ribbon','rbEG':'NS_C_FireSlash_Ribbon'}
VAR={'rb0':(0.0,False),'rbE':(1.0,False),'rbEG':(1.0,True)}
C={'x':0,'y':-60000,'z':7905}
def V(dx,dy,dz): return {'x':C['x']+dx,'y':C['y']+dy,'z':C['z']+dz}
VS={'TQ':(V(-352,-352,152),{'pitch':-17,'yaw':45,'roll':0}),'TOP':(V(0,0,620),{'pitch':-90,'yaw':0,'roll':0}),'PRO':(V(-560,0,50),{'pitch':-5,'yaw':0,'roll':0}),
    'TQH':(V(128,-478,525),{'pitch':-45,'yaw':105,'roll':0})}
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def call(n, k):
    r=execute_tool(n, json.dumps(k)); r=json.loads(json.dumps(r, default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def console(cmd):
    s=call(SI+'Snapshot',{'ref':'','maxDepth':40}).split('\n')
    i=[k for k,l in enumerate(s) if 'text "Cmd"' in l][0]
    tb=[l for l in s[i:i+4] if 'textbox' in l][0].split('[ref=')[1].split(']')[0]
    return call(SI+'Type',{'ref':tb,'text':cmd,'submit':True})
def cap(name,v):
    c=call('EditorToolset.EditorAppToolset.CaptureViewport', {'captureTransform':{'location':v[0],'rotation':v[1]},'annotations':{'gridSpacing':0,'gridExtent':0,'gridHeight':0,'maxLabelDistance':0,'classFilter':{'refPath':'/Script/Engine.Actor'},'maxLabels':0},'bShowUI':False})
    if name: call(A+'write_file', {'file_path':'C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/%s.txt'%name,'content':c['image']['data']})
def clear():
    for a in call(SC+'find_actors', {'name':'','tag':'','actor_type':{'refPath':'/Script/Niagara.NiagaraActor'},'collision_channels':[]}):
        call(SC+'remove_from_scene', {'actor':a})
def variant(v):
    if v not in VAR: return
    ef,gl=VAR[v]
    for m in ('MI_SlashRibbon_Main','MI_SlashRibbon_Back'): call(MI+'set_scalar_parameter',{'instance':sr(F+m),'name':'EdgeFade','value':ef})
    rr={'system':sr(F+'NS_C_FireSlash_Ribbon'),'emitterName':'RibbonGlow','scriptName':'','moduleName':'','rendererIndex':0,'inputNameStack':[]}
    call(S+'SetRendererData',{'renderer':rr,'rendererData':{'propertyValues':json.dumps({'bIsEnabled':gl})}})
    # basculer le renderer relance une compilation : sans attente, les ~4 premières images sortaient vides
    time.sleep(0.5)
    for _ in range(150):
        cs=call(S+'GetSystemCompileState',{'system':sr(F+'NS_C_FireSlash_Ribbon')})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    time.sleep(1.0)
def frame(sysn,vue,pfx,j):
    P=F+sysn; PP=P+'.'+sysn
    clear()
    call(O+'set_properties', {'instance':{'refPath':PP},'values':json.dumps({'warmupTime':j/30.0,'warmupTickDelta':1.0/120.0})})
    a=call(SC+'add_to_scene_from_asset', {'asset_path':P,'name':'SLB','xform':{'location':C}})
    for c in call(AT+'get_components', {'actor':a}):
        if 'Niagara' not in c['refPath'].split('.')[-1]:
            try: call(O+'set_properties', {'instance':c,'values':json.dumps({'bVisible':False})})
            except Exception: pass
    call('EditorToolset.EditorAppToolset.SelectActors',{'actors':[]})
    cap(None,VS[vue]); cap('%s_%s_%d'%(pfx,vue,j),VS[vue])
def run():
    o={}; t0=time.time()
    call(O+'set_properties', {'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.0005})})
    console('ShowFlag.Volumes 0'); console('ShowFlag.Game 1')
    try:
        for v,vue,pfx,js in JOBS:
            variant(v)
            for j in js: frame(SYS[v],vue,pfx,j)
    finally:
        variant(FINAL)
        for s in set(SYS.values()):
            call(O+'set_properties', {'instance':{'refPath':F+s+'.'+s},'values':json.dumps({'warmupTime':0.0})})
        clear()
        call(O+'set_properties', {'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.4})})
        console('ShowFlag.Volumes 2'); console('ShowFlag.Game 2')
        call(A+'save_assets',{'asset_paths':[F+'NS_C_FireSlash_Ribbon',F+'MI_SlashRibbon_Main',F+'MI_SlashRibbon_Back']})
    o['dt']=round(time.time()-t0,1)
    return o
