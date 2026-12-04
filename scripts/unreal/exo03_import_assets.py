import json
# Exercice 03 : import des assets (rejouable : ne reimporte pas ce qui existe).
A='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
SM='editor_toolset.toolsets.static_mesh.StaticMeshTools.'
TX='editor_toolset.toolsets.texture.TextureTools.'
ROOT='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/'
PTE='/Game/VFXCreator/Templates/0_Meshes3D/Pointe'
TEX=[('/Game/VFXCreator/Textures/Terre','T_VFX_GroundCrack_Radial',ROOT+'textures/terre/T_GroundCrack_07.png',{'SRGB':False,'AddressX':'TA_Clamp','AddressY':'TA_Clamp'}),
     ('/Game/VFXCreator/Textures/Bibliotheque/Dust','T_Dust_A_6x6',ROOT+'textures/bibliotheque/atlas/Dust/T_Dust_A_6x6.png',{'SRGB':True,'AddressX':'TA_Clamp','AddressY':'TA_Clamp'})]
MESH=['SM_VFX_Spike_Rock_Angular_A','SM_VFX_Spike_Rock_Angular_B','SM_VFX_Spike_Rock_Angular_C']
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def run():
    o={}
    for f,n,src,props in TEX:
        p=f+'/'+n
        if not call(A+'exists',{'path':p}):
            call(TX+'import_file',{'folder_path':f,'asset_name':n,'source_file':src})
        props=dict(props); props.update({'NeverStream':True,'LODGroup':'TEXTUREGROUP_Effects'})
        call(O+'set_properties',{'instance':sr(p),'values':json.dumps(props)})
        call(A+'save_assets',{'asset_paths':[p]}); o[n]='ok'
    for n in MESH:
        p=PTE+'/'+n
        if not call(A+'exists',{'path':p}):
            call(SM+'import_file',{'folder_path':PTE,'asset_name':n,'source_file':ROOT+'meshes/pics_roche/'+n+'.fbx'})
            try: call(SM+'remove_collisions',{'mesh':sr(p)})
            except Exception as ex: o[n+'_col']=str(ex)[:80]
        call(A+'save_assets',{'asset_paths':[p]}); o[n]='ok'
    return {'o':json.dumps(o)}
