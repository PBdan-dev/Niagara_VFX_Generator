import json, math
# Bibliotheque Meshes3D (04/12), LECTURE SEULE sur les packs : chaque mesh pose seul dans le niveau temporaire (/Temp/Untitled_1),
# ramene a ~200 cm et centre, materiau de debug M_VFXC_DebugUV_NdotV en surcharge sur le COMPOSANT du niveau (aucun asset modifie),
# vue 3/4 plongeante, puis l'acteur est retire. Ecrit VFX_Lab/Saved/m3d/<chemin>.txt (remplace la vignette vide).
# Remplacer ITEMS par le lot voulu.
A='editor_toolset.toolsets.asset.AssetTools.'
SC='editor_toolset.toolsets.scene.SceneTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
AT='editor_toolset.toolsets.actor.ActorTools.'
SM='editor_toolset.toolsets.static_mesh.StaticMeshTools.'
DBG='/Game/VFXCreator/Test/Slash_Unique/Inspection/M_VFXC_DebugUV_NdotV.M_VFXC_DebugUV_NdotV'
OUT='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/m3d/'
ITEMS=[]
C={'x':0,'y':-60000,'z':7905}
VIEW=({'x':C['x']-300,'y':C['y']-300,'z':C['z']+260},{'pitch':-30,'yaw':45,'roll':0})
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def cap():
    return call('EditorToolset.EditorAppToolset.CaptureViewport',{'captureTransform':{'location':VIEW[0],'rotation':VIEW[1]},'annotations':{'gridSpacing':0,'gridExtent':0,'gridHeight':0,'maxLabelDistance':0,'classFilter':{'refPath':'/Script/Engine.Actor'},'maxLabels':0},'bShowUI':False})
def run():
    done=[]
    for p in ITEMS:
        r={'refPath':p+'.'+p.split('/')[-1]}
        b=call(SM+'get_bounds',{'mesh':r}); n=len(call(SM+'get_material_slots',{'mesh':r}))
        sz=max(b['max'][k]-b['min'][k] for k in 'xyz') or 1.0; s=200.0/sz
        loc={k:C[k]-s*(b['max'][k]+b['min'][k])/2 for k in 'xyz'}
        a=call(SC+'add_to_scene_from_asset',{'asset_path':p,'name':'M3D_TMP','xform':{'location':loc,'rotation':{'pitch':0,'yaw':0,'roll':0},'scale':{'x':s,'y':s,'z':s}}})
        try:
            for c in call(AT+'get_components',{'actor':a}):
                if 'StaticMeshComponent' in c['refPath'].split('.')[-1]:
                    call(O+'set_properties',{'instance':c,'values':json.dumps({'OverrideMaterials':[{'refPath':DBG}]*n})})
            call('EditorToolset.EditorAppToolset.SelectActors',{'actors':[]})
            cap(); im=cap()
            call(A+'write_file',{'file_path':OUT+p[6:].replace('/','__')+'.txt','content':im['image']['data']}); done.append(p.split('/')[-1])
        finally:
            call(SC+'remove_from_scene',{'actor':a})
    return {'done':done}
