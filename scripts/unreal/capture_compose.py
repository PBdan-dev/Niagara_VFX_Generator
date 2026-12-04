# NOTE 03/12 : apres usage, remettre maxUndilatedFrameTime a 0.4 (valeur par defaut) sur le niveau temporaire,
# sinon tout le niveau joue au ralenti (cause de la lenteur vue par PB sur l'eau Bake).
# Script execute_tool_script : captures d'un compose (Blueprint) en Simulate sur le banc /Temp/Untitled_1.
# Le Blueprint est pose en C, Simulate demarre DANS le script (l'outil StartPIE n'est pas appelable directement),
# puis N captures a la suite. Le temps de jeu avance pendant chaque capture : maxUndilatedFrameTime = CAP
# (0,03 => environ 0,25 s de jeu par capture, pas exact : les instants des planches sont des numeros de capture).
# Remplacer JOB : (asset BP, prefixe, nb, vue (position, rotation), captures a sauter au debut).
import json
A='editor_toolset.toolsets.asset.AssetTools.'
SC='editor_toolset.toolsets.scene.SceneTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
E='EditorToolset.EditorAppToolset.'
WS='/Temp/Untitled_1.Untitled_1:PersistentLevel.WorldSettings'
C={'x':0,'y':-20000,'z':2000}
CAP=0.03
JOB=('/Game/VFXCreator/Composed/BP_VFXC_FireExplosion','kx',14,({'x':-1100,'y':-20000,'z':2350},{'pitch':-8,'yaw':0,'roll':0}),0)
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def clear():
    for t in ('/Script/Niagara.NiagaraActor',):
        for a in call(SC+'find_actors', {'name':'','tag':'','actor_type':{'refPath':t},'collision_channels':[]}): call(SC+'remove_from_scene', {'actor':a})
    # le filtre 'name' de find_actors ne trouve pas les Blueprints poses (nom = BP_..._C_UAID_...) : tri sur refPath
    for a in call(SC+'find_actors', {'name':'','tag':'','actor_type':{'refPath':'/Script/Engine.Actor'},'collision_channels':[]}):
        if 'BP_VFXC' in a['refPath']: call(SC+'remove_from_scene', {'actor':a})
def run():
    p,pfx,n,v,skip=JOB
    if call(E+'IsPIERunning', {}): call(E+'StopPIE', {})
    clear()
    call(O+'set_properties', {'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':CAP})})
    call(SC+'add_to_scene_from_asset', {'asset_path':p,'name':'CP','xform':{'location':C}})
    call(E+'StartPIE', {'options':{'bSimulate':True,'playMode':'PlayMode_Simulate','warmupSeconds':0}})
    j=0
    for i in range(n+skip):
        c=call(E+'CaptureViewport', {'captureTransform':{'location':v[0],'rotation':v[1]},'annotations':{'gridSpacing':0,'gridExtent':0,'gridHeight':0,'maxLabelDistance':0,'classFilter':{'refPath':'/Script/Engine.Actor'},'maxLabels':0},'bShowUI':False})
        if i>=skip:
            call(A+'write_file', {'file_path':'C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/%s_%d_SIDE.txt'%(pfx,j),'content':c['image']['data']}); j+=1
    call(E+'StopPIE', {})
    clear()
    call(O+'set_properties', {'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.0005})})
    return {'ok':pfx,'n':j}
