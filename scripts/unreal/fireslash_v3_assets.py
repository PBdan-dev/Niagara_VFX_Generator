# Script execute_tool_script (2026-12-03, exercice 02, FireSlash v3) : assets nouveaux de la v3.
# - textures T_ShardToon_4x4, T_TongueToon_4x4, T_SmokeToon_4x4 (scripts/toon_formes_textures.py), sRGB off
# - instances MI_FireToon_Shard / _Tongue / _Smoke de M_VFXC_FireToonSprite (paramètre 'Texture')
# - mesh SM_SlashArch (scripts/arche_obj.py) : croissant vertical en arche de la charge 2
# - matériau M_VFXC_FlashCel : flash à bord net en 2 paliers (cœur blanc, bord jaune-orange), forme disque -> étoile,
#   DynParam : Param2 (D.y) = trou central qui grandit (onde), Param3 (D.z) = quantité d'étoile (0 disque, 1 étoile à 8 branches)
import json
A='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
MT='editor_toolset.toolsets.material.MaterialTools.'
MI='editor_toolset.toolsets.material_instance.MaterialInstanceTools.'
TX='editor_toolset.toolsets.texture.TextureTools.'
SM='editor_toolset.toolsets.static_mesh.StaticMeshTools.'
ROOT='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/'
TF='/Game/VFXCreator/Textures/Feu'
MF='/Game/VFXCreator/Materials'
FLASH="""
float2 p=UV-0.5; float r=length(p)*2.0; float an=atan2(p.y,p.x);
float s1=pow(abs(cos(an*4.0)),10.0), s2=pow(abs(cos(an*4.0+0.7854)),10.0);
float edge=lerp(0.95, lerp(0.38,1.0,max(s1,0.55*s2)), D.z);
float hole=D.y*edge;
float a=(r<edge && r>=hole)?1.0:0.0;
float3 col = r < hole+(edge-hole)*0.55 ? float3(1.0,0.97,0.85) : float3(1.0,0.62,0.12);
return float4(col*Em*PC.rgb, a*PC.a);
"""
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def flash_mat():
    P=MF+'/M_VFXC_FlashCel'
    if call(A+'exists',{'path':P}): return 'existe'
    call(MT+'create_material',{'folder_path':MF,'asset_name':'M_VFXC_FlashCel'})
    M=sr(P)
    call(O+'set_properties',{'instance':M,'values':json.dumps({'blendMode':'BLEND_Translucent','shadingModel':'MSM_Unlit','twoSided':True,'bUsedWithNiagaraSprites':True})})
    def add(cls,x,y,props=None):
        e=call(MT+'add_expression',{'material_or_function':M,'expression_class':{'refPath':'/Script/Engine.MaterialExpression'+cls},'x':x,'y':y})
        e=e if isinstance(e,dict) else {'refPath':str(e)}
        if props: call(O+'set_properties',{'instance':e,'values':json.dumps(props)})
        return e
    def link(a,ao,b,bi): call(MT+'connect_expressions',{'from_expression':a,'from_output_name':ao,'to_expression':b,'to_input_name':bi})
    def setin(e,names):
        cur=json.loads(call(O+'get_properties',{'instance':e,'properties':['inputs']}))['inputs']
        cur[0]['inputName']=names[0]; call(O+'set_properties',{'instance':e,'values':json.dumps({'inputs':cur[:1]})})
        for n in names[1:]:
            cur=json.loads(call(O+'get_properties',{'instance':e,'properties':['inputs']}))['inputs']
            nw=json.loads(json.dumps(cur[0])); nw['inputName']=n
            call(O+'set_properties',{'instance':e,'values':json.dumps({'inputs':cur+[nw]})})
    tc=add('TextureCoordinate',-1200,0); dp=add('DynamicParameter',-1200,-300); pc=add('ParticleColor',-1200,300)
    em=add('ScalarParameter',-1200,450,{'parameterName':'Emissive','defaultValue':1.5})
    cu=add('Custom',-700,0,{'code':FLASH,'outputType':'CMOT_Float4','description':'Flash cel'})
    setin(cu,['UV','D','PC','Em'])
    link(tc,'',cu,'UV'); link(dp,'RGBA',cu,'D'); link(pc,'RGBA',cu,'PC'); link(em,'',cu,'Em')
    rgb=add('ComponentMask',-500,0,{'r':True,'g':True,'b':True,'a':False}); al=add('ComponentMask',-500,150,{'r':False,'g':False,'b':False,'a':True})
    link(cu,'',rgb,''); link(cu,'',al,'')
    call(MT+'connect_to_output',{'expression':rgb,'output_name':'','material_property':'MP_EmissiveColor'})
    call(MT+'connect_to_output',{'expression':al,'output_name':'','material_property':'MP_Opacity'})
    call(MT+'layout_expressions',{'material_or_function':M})
    try: call(MT+'recompile',{'material_or_function':M}); r='ok'
    except Exception as ex: r=str(ex)[:400]
    call(A+'save_assets',{'asset_paths':[P]})
    return r
def run():
    o={}
    for t,mi in (('T_ShardToon_4x4','MI_FireToon_Shard'),('T_TongueToon_4x4','MI_FireToon_Tongue'),('T_SmokeToon_4x4','MI_FireToon_Smoke'),('T_SmokeToon_B_4x4','MI_FireToon_SmokeB')):   # SmokeB : scripts/fumee_toon_b.py
        tp=TF+'/'+t
        if not call(A+'exists',{'path':tp}):
            call(TX+'import_file',{'folder_path':TF,'asset_name':t,'source_file':ROOT+'textures/feu/'+t+'.png'})
            call(O+'set_properties',{'instance':sr(tp),'values':json.dumps({'sRGB':False})})
            call(A+'save_assets',{'asset_paths':[tp]})
        ip=MF+'/'+mi
        if not call(A+'exists',{'path':ip}):
            call(MI+'create',{'folder_path':MF,'asset_name':mi,'parent':sr(MF+'/M_VFXC_FireToonSprite')})
        call(MI+'set_texture_parameter',{'instance':sr(ip),'name':'Texture','value':sr(tp)})
        call(A+'save_assets',{'asset_paths':[ip]})
        o[mi]='ok'
    mp='/Game/VFXCreator/Meshes/SM_SlashArch'
    if not call(A+'exists',{'path':mp}):
        call(SM+'import_file',{'folder_path':'/Game/VFXCreator/Meshes','asset_name':'SM_SlashArch','source_file':ROOT+'meshes/SM_SlashArch.obj'})
        try: call(SM+'remove_collisions',{'mesh':sr(mp)})
        except Exception as ex: o['col']=str(ex)[:200]
        call(A+'save_assets',{'asset_paths':[mp]})
    o['arch']=call(SM+'get_bounds',{'mesh':sr(mp)})
    o['flash']=flash_mat()
    return o
