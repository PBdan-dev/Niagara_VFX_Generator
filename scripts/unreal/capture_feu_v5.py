# Script execute_tool_script : captures des 5 feux (v1 Pack, v1 Flux, Pack v2, v4B, v5B) en Simulate, sur le
# banc sombre recree le 03/12 dans /Temp/Untitled_1 (sol + mur de fond MI_Backdrop_Sombre, toit, exposition fixe
# EV 0,25 par un PostProcessVolume BK_PP ; niveau temporaire jamais enregistre).
# Les feux sont alignes en Y tous les 4000 cm ; camera de cote a 460 cm, 3/4 plongeant. Aucun asset n'est modifie
# (pas de warmup : Simulate fait avancer le temps, maxUndilatedFrameTime borne le pas).
# Ecrit VFX_Lab/Saved/<pfx>_<j>_SIDE.txt (N images par feu) puis <pfx>_0_TQ.txt.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
SC='editor_toolset.toolsets.scene.SceneTools.'
AT='editor_toolset.toolsets.actor.ActorTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
E='EditorToolset.EditorAppToolset.'
WS='/Temp/Untitled_1.Untitled_1:PersistentLevel.WorldSettings'
B='/Game/VFXCreator/Materials/MI_Backdrop_Sombre'
R0={'pitch':0,'yaw':0,'roll':0}
P='/Game/VFXCreator/Templates/'
FEUX=[(P+'Pack/NS_T_Fire','g1'),(P+'Flux/NS_T_Fire_Flux','gx'),(P+'Pack/NS_T_Fire_v2','g2'),(P+'Pack/NS_T_Fire_v4B','g4'),(P+'Pack/NS_T_Fire_v5B','g5')]
Y0=-20000; DY=4000; N=24
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def cap(pfx,j,src,loc,rot):
    c=call(E+'CaptureViewport', {'captureTransform':{'location':loc,'rotation':rot},'annotations':{'gridSpacing':0,'gridExtent':0,'gridHeight':0,'maxLabelDistance':0,'classFilter':{'refPath':'/Script/Engine.Actor'},'maxLabels':0},'bShowUI':False})
    if pfx: call(A+'write_file', {'file_path':'C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/%s_%d_%s.txt'%(pfx,j,src),'content':c['image']['data']})
def banc():
    # sol et mur de fond assez larges pour les 5 feux ; murs lateraux retires
    for n in ('BK_WallL','BK_WallR'):
        for a in call(SC+'find_actors', {'name':n,'tag':'','collision_channels':[]}): call(SC+'remove_from_scene', {'actor':a})
    yc=Y0+DY*2
    for n,loc,sc in (('BK_Floor2',{'x':0,'y':yc,'z':1995},{'x':60,'y':260,'z':0.1}),('BK_Wall2',{'x':1500,'y':yc,'z':2500},{'x':1,'y':260,'z':40}),('BK_Roof2',{'x':0,'y':yc,'z':4600},{'x':60,'y':260,'z':0.1})):
        if call(SC+'find_actors', {'name':n,'tag':'','collision_channels':[]}): continue
        a=call(SC+'add_to_scene_from_asset', {'asset_path':'/Engine/BasicShapes/Cube','name':n,'xform':{'location':loc,'scale':sc}})
        c=[c for c in call(AT+'get_components', {'actor':a}) if 'StaticMesh' in c['refPath']][0]
        call(O+'set_properties', {'instance':c,'values':json.dumps({'overrideMaterials':[sr(B)]})})
def run():
    out={}
    banc()
    poses=[]
    for i,(p,pfx) in enumerate(FEUX):
        a=call(SC+'add_to_scene_from_asset', {'asset_path':p,'name':'FEU_'+pfx,'xform':{'location':{'x':0,'y':Y0+DY*i,'z':2000}}})
        poses.append(a)
    call(O+'set_properties', {'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.03})})
    call(E+'StartPIE', {'options':{'bSimulate':True,'playMode':'PlayMode_Simulate','warmupSeconds':2.5}})
    for j in range(N):
        for i,(p,pfx) in enumerate(FEUX):
            cap(pfx,j,'SIDE',{'x':-460,'y':Y0+DY*i,'z':2110},R0)
    for i,(p,pfx) in enumerate(FEUX):
        cap(None,0,'',{'x':-325,'y':Y0+DY*i-325,'z':2300},{'pitch':-25,'yaw':45,'roll':0})
        cap(pfx,0,'TQ',{'x':-325,'y':Y0+DY*i-325,'z':2300},{'pitch':-25,'yaw':45,'roll':0})
    call(E+'StopPIE', {})
    for a in poses: call(SC+'remove_from_scene', {'actor':a})
    call(O+'set_properties', {'instance':{'refPath':WS},'values':json.dumps({'maxUndilatedFrameTime':0.4})})
    out['ok']=[f[1] for f in FEUX]
    return out
