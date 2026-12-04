import json, time
# Inspection des slashs de packs (04/12), LECTURE SEULE sur les packs : chaque mesh de slash posé seul dans le niveau temporaire
# (StaticMeshActor, échelle x3), matériau du pack puis M_VFXC_DebugUV_NdotV (R = U, G = V, B = |N.V|) en surcharge sur le
# composant du niveau (aucun asset de pack modifié ni enregistré). Vues TQ / TOP / PRO / TQH comme capture_slash_ribbon.py.
A='editor_toolset.toolsets.asset.AssetTools.'
SC='editor_toolset.toolsets.scene.SceneTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
AT='editor_toolset.toolsets.actor.ActorTools.'
H='/Game/Hack_And_Slash_FX/'
DBG='/Game/VFXCreator/Test/Slash_Unique/Inspection/M_VFXC_DebugUV_NdotV.M_VFXC_DebugUV_NdotV'
ITEMS=[('fire1',H+'Meshes/SM_VFX_Slash_Radial_Half_2.SM_VFX_Slash_Radial_Half_2',H+'Materials/Slash/Fire/MI_VFX_Fire_Slash_Emission_1.MI_VFX_Fire_Slash_Emission_1'),
       ('demon',H+'Meshes/SM_VFX_Slash_aURA.SM_VFX_Slash_Aura',H+'Materials/Slash/Demon/MI_VFX_DemonSlash_AuraRed.MI_VFX_DemonSlash_AuraRed'),
       ('holy',H+'Meshes/SM_VFX_Slash_Radial_3.SM_VFX_Slash_Radial_3',H+'Materials/Slash/Holy/MI_VFX_Holy_Slash_Edge.MI_VFX_Holy_Slash_Edge')]
C={'x':0,'y':-60000,'z':7905}
def V(dx,dy,dz): return {'x':C['x']+dx,'y':C['y']+dy,'z':C['z']+dz}
VS={'TQ':(V(-352,-352,152),{'pitch':-17,'yaw':45,'roll':0}),'TOP':(V(0,0,430),{'pitch':-90,'yaw':0,'roll':0}),'PRO':(V(-560,0,50),{'pitch':-5,'yaw':0,'roll':0}),
    'TQH':(V(102.5,-382.5,426),{'pitch':-45,'yaw':105,'roll':0})}
def call(n, k):
    r=execute_tool(n, json.dumps(k)); r=json.loads(json.dumps(r, default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def cap(name,v):
    c=call('EditorToolset.EditorAppToolset.CaptureViewport', {'captureTransform':{'location':v[0],'rotation':v[1]},'annotations':{'gridSpacing':0,'gridExtent':0,'gridHeight':0,'maxLabelDistance':0,'classFilter':{'refPath':'/Script/Engine.Actor'},'maxLabels':0},'bShowUI':False})
    if name: call(A+'write_file', {'file_path':'C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/%s.txt'%name,'content':c['image']['data']})
def run():
    o={}
    for key,mesh,mi in ITEMS:
        a=call(SC+'add_to_scene_from_asset', {'asset_path':mesh.split('.')[0],'name':'INSP_'+key,'xform':{'location':C,'rotation':{'pitch':0,'yaw':0,'roll':0},'scale':{'x':3,'y':3,'z':3}}})
        try:
            comps=[c for c in call(AT+'get_components', {'actor':a}) if 'StaticMeshComponent' in c['refPath'].split('.')[-1]]
            o[key+'_comp']=[c['refPath'].split('.')[-1] for c in comps]
            call('EditorToolset.EditorAppToolset.SelectActors',{'actors':[]})
            for tag,mat in (('mat',mi),('dbg',DBG)):
                for c in comps: call(O+'set_properties', {'instance':c,'values':json.dumps({'OverrideMaterials':[{'refPath':mat}]})})
                for v in VS:
                    cap(None,VS[v]); cap('insp_%s_%s_%s_0'%(key,tag,v),VS[v])
        finally:
            call(SC+'remove_from_scene', {'actor':a})
    return o
