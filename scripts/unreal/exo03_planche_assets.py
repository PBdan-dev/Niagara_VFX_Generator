import json, math
# Exercice 03 : instance de roche du maitre M_VFXM_SolidCel + captures des pics poses dans le niveau ouvert (acteurs temporaires retires a la fin).
A='editor_toolset.toolsets.asset.AssetTools.'
SC='editor_toolset.toolsets.scene.SceneTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
AT='editor_toolset.toolsets.actor.ActorTools.'
MI='editor_toolset.toolsets.material_instance.MaterialInstanceTools.'
M='/Game/VFXCreator/Templates/0_Materiaux/M_VFXM_SolidCel'
INST='/Game/VFXCreator/Test/Exercice_03/MI_VFXM_SolidCel_Roche_Pics'
PTE='/Game/VFXCreator/Templates/0_Meshes3D/Pointe/'
OUT='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/exo03/'
C={'x':0,'y':-60000,'z':7905}
SCAL={'Detail_Tuilage':1.0,'Detail_Force':0.25,'Seuil_Ombre':0.42,'Seuil_Lumiere':0.66,'Douceur_Paliers':0.035,'Arete_Force':0.7,'Arete_Largeur':3.0,'Dessus_Clair':0.3}
VEC={'Couleur_Ombre':(0.03,0.027,0.026),'Couleur_Milieu':(0.13,0.11,0.095),'Couleur_Lumiere':(0.36,0.31,0.26),'Couleur_Arete':(0.62,0.55,0.46)}
ITEMS=[('SM_VFX_Spike_Rock_Angular_A',-160,0,0,(0,0,0)),('SM_VFX_Spike_Rock_Angular_B',0,0,0,(0,40,0)),('SM_VFX_Spike_Rock_Angular_C',160,0,0,(0,-30,0))]
FRAG=[PTE+'Frag/SM_VFX_Spike_Rock_Angular_A_Frag_%02d'%i for i in range(7)]
VIEWS={'face':({'x':C['x'],'y':C['y']-520,'z':C['z']+90},{'pitch':-4,'yaw':90,'roll':0}),
       'troisquarts':({'x':C['x']-380,'y':C['y']-380,'z':C['z']+300},{'pitch':-28,'yaw':45,'roll':0})}
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def ref(p): return {'refPath':p+'.'+p.split('/')[-1]}
def cap(v):
    return call('EditorToolset.EditorAppToolset.CaptureViewport',{'captureTransform':{'location':v[0],'rotation':v[1]},'annotations':{'gridSpacing':0,'gridExtent':0,'gridHeight':0,'maxLabelDistance':0,'classFilter':{'refPath':'/Script/Engine.Actor'},'maxLabels':0},'bShowUI':False})
def poser(p,loc,rot,nom):
    a=call(SC+'add_to_scene_from_asset',{'asset_path':p,'name':nom,'xform':{'location':loc,'rotation':{'pitch':rot[0],'yaw':rot[1],'roll':rot[2]},'scale':{'x':1,'y':1,'z':1}}})
    for c in call(AT+'get_components',{'actor':a}):
        if 'StaticMeshComponent' in c['refPath'].split('.')[-1]:
            call(O+'set_properties',{'instance':c,'values':json.dumps({'OverrideMaterials':[ref(INST)]})})
    return a
def run():
    if not call(A+'exists',{'path':INST}):
        call(MI+'create',{'folder_path':INST.rsplit('/',1)[0],'asset_name':INST.split('/')[-1],'parent':ref(M)})
    I=ref(INST)
    for k,v in SCAL.items(): call(MI+'set_scalar_parameter',{'instance':I,'name':k,'value':v})
    for k,v in VEC.items(): call(MI+'set_vector_parameter',{'instance':I,'name':k,'value':{'r':v[0],'g':v[1],'b':v[2],'a':1.0}})
    call(MI+'set_texture_parameter',{'instance':I,'name':'Detail','value':ref('/Game/VFXCreator/Textures/Terre/T_VFX_RockPaint_A')})
    call(A+'save_assets',{'asset_paths':[INST]})
    acteurs=[]; done=[]
    try:
        for n,dx,dy,dz,rot in ITEMS:
            acteurs.append(poser(PTE+n,{'x':C['x']+dx,'y':C['y']+dy,'z':C['z']+dz},rot,'EXO3_'+n[-1]))
        # morceaux : eclates a droite
        for i,p in enumerate(FRAG):
            acteurs.append(poser(p,{'x':C['x']+330+(i%3-1)*25,'y':C['y'],'z':C['z']+20+i*12},(0,i*20,0),'EXO3_F%d'%i))
        call('EditorToolset.EditorAppToolset.SelectActors',{'actors':[]})
        for k,v in VIEWS.items():
            cap(v); im=cap(v)
            call(A+'write_file',{'file_path':OUT+k+'.txt','content':im['image']['data']}); done.append(k)
    finally:
        for a in acteurs: call(SC+'remove_from_scene',{'actor':a})
    return {'done':done}
