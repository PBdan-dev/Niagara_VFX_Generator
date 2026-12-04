# Script execute_tool_script (2026-12-03, exercice 02, SandTornado) : assets de la tornade de sable.
# - meshes SM_TornadoFunnel, SM_Rock_A, SM_Rock_B (scripts/tornade_obj.py), sans collision
# - M_VFXC_SandFunnel : translucide non éclairé deux faces (mesh particles). Deux échantillons du bruit T_VFX_Noise_1 (pack, lecture)
#   qui défilent à des vitesses différentes -> stries de sable ; fondu bas / haut par V ; bord adouci par Fresnel ;
#   couleur sable sombre -> clair, multipliée par la couleur de particule (User.Color). PC.a = opacité de la couche.
# - M_VFXC_DebrisLit : opaque éclairé deux faces, couleur = couleur de particule (cailloux).
import json
A='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
MT='editor_toolset.toolsets.material.MaterialTools.'
SM='editor_toolset.toolsets.static_mesh.StaticMeshTools.'
ROOT='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/'
MF='/Game/VFXCreator/Materials'
NOISE='/Game/Hack_And_Slash_FX/Textures/Noise/T_VFX_Noise_1.T_VFX_Noise_1'
SAND="""
float v=UV.y;
float n=N1*0.65+N2*0.55;
float d=saturate((n-0.32)*2.0);
float fade=saturate(v/0.05)*saturate((1.0-v)/0.25);
float soft=lerp(1.0,0.5,F);
float a=saturate(d*0.8+0.5)*fade*soft*PC.a;
float3 lo=float3(0.15,0.09,0.045), hi=float3(0.66,0.47,0.27);
float3 col=lerp(lo,hi,saturate(n*0.9+v*0.15))*PC.rgb*Em;
return float4(col,a);
"""
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def mk(name,flags):
    P=MF+'/'+name
    if call(A+'exists',{'path':P}): return None,P
    call(MT+'create_material',{'folder_path':MF,'asset_name':name})
    M=sr(P)
    call(O+'set_properties',{'instance':M,'values':json.dumps(flags)})
    return M,P
def tools(M):
    def add(cls,x,y,props=None):
        e=call(MT+'add_expression',{'material_or_function':M,'expression_class':{'refPath':'/Script/Engine.MaterialExpression'+cls},'x':x,'y':y})
        e=e if isinstance(e,dict) else {'refPath':str(e)}
        if props: call(O+'set_properties',{'instance':e,'values':json.dumps(props)})
        return e
    def link(a,ao,b,bi): call(MT+'connect_expressions',{'from_expression':a,'from_output_name':ao,'to_expression':b,'to_input_name':bi})
    return add,link
def setin(e,names):
    cur=json.loads(call(O+'get_properties',{'instance':e,'properties':['inputs']}))['inputs']
    cur[0]['inputName']=names[0]; call(O+'set_properties',{'instance':e,'values':json.dumps({'inputs':cur[:1]})})
    for n in names[1:]:
        cur=json.loads(call(O+'get_properties',{'instance':e,'properties':['inputs']}))['inputs']
        nw=json.loads(json.dumps(cur[0])); nw['inputName']=n
        call(O+'set_properties',{'instance':e,'values':json.dumps({'inputs':cur+[nw]})})
def finish(M,P):
    call(MT+'layout_expressions',{'material_or_function':M})
    try: call(MT+'recompile',{'material_or_function':M}); r='ok'
    except Exception as ex: r=str(ex)[:400]
    call(A+'save_assets',{'asset_paths':[P]})
    return r
def sand():
    M,P=mk('M_VFXC_SandFunnel',{'blendMode':'BLEND_Translucent','shadingModel':'MSM_Unlit','twoSided':True,'bUsedWithNiagaraMeshParticles':True})
    if not M: return 'existe'
    add,link=tools(M)
    tc=add('TextureCoordinate',-1700,0); pc=add('ParticleColor',-1700,400)
    em=add('ScalarParameter',-1700,550,{'parameterName':'Emissive','defaultValue':0.35})
    fr=add('Fresnel',-1700,700,{'exponent':2.5,'baseReflectFraction':0.0})
    outs=[]
    for k,(sx,sy,px,py) in enumerate(((3.0,1.2,-0.25,-0.12),(6.0,2.5,-0.45,-0.25))):
        c=add('Constant2Vector',-1500,150+k*300,{'r':sx,'g':sy})
        m=add('Multiply',-1350,150+k*300); link(tc,'',m,'A'); link(c,'',m,'B')
        pn=add('Panner',-1200,150+k*300,{'speedX':px,'speedY':py}); link(m,'',pn,'Coordinate')
        nz=add('TextureSampleParameter2D',-1000,150+k*300,{'parameterName':'Bruit%d'%(k+1),'texture':{'refPath':NOISE},'samplerType':'SAMPLERTYPE_LinearColor'})
        link(pn,'',nz,'UVs'); outs.append(nz)
    cu=add('Custom',-600,0,{'code':SAND,'outputType':'CMOT_Float4','description':'Sable'})
    setin(cu,['UV','N1','N2','F','PC','Em'])
    link(tc,'',cu,'UV'); link(outs[0],'R',cu,'N1'); link(outs[1],'R',cu,'N2'); link(fr,'',cu,'F'); link(pc,'RGBA',cu,'PC'); link(em,'',cu,'Em')
    rgb=add('ComponentMask',-400,0,{'r':True,'g':True,'b':True,'a':False}); al=add('ComponentMask',-400,150,{'r':False,'g':False,'b':False,'a':True})
    link(cu,'',rgb,''); link(cu,'',al,'')
    call(MT+'connect_to_output',{'expression':rgb,'output_name':'','material_property':'MP_EmissiveColor'})
    call(MT+'connect_to_output',{'expression':al,'output_name':'','material_property':'MP_Opacity'})
    return finish(M,P)
def debris():
    M,P=mk('M_VFXC_DebrisLit',{'blendMode':'BLEND_Opaque','shadingModel':'MSM_DefaultLit','twoSided':True,'bUsedWithNiagaraMeshParticles':True,'bUsedWithNiagaraSprites':True})
    if not M: return 'existe'
    add,link=tools(M)
    pc=add('ParticleColor',-600,0); ro=add('Constant',-600,200,{'r':0.85})
    rgb=add('ComponentMask',-400,0,{'r':True,'g':True,'b':True,'a':False}); link(pc,'RGBA',rgb,'')
    call(MT+'connect_to_output',{'expression':rgb,'output_name':'','material_property':'MP_BaseColor'})
    call(MT+'connect_to_output',{'expression':ro,'output_name':'','material_property':'MP_Roughness'})
    return finish(M,P)
def run():
    o={}
    try:
        for n in ('SM_TornadoFunnel','SM_Rock_A','SM_Rock_B'):
            mp='/Game/VFXCreator/Meshes/'+n
            if not call(A+'exists',{'path':mp}):
                call(SM+'import_file',{'folder_path':'/Game/VFXCreator/Meshes','asset_name':n,'source_file':ROOT+'meshes/'+n+'.obj'})
                try: call(SM+'remove_collisions',{'mesh':sr(mp)})
                except Exception as ex: o['col_'+n]=str(ex)[:150]
                call(A+'save_assets',{'asset_paths':[mp]})
            o[n]=call(SM+'get_bounds',{'mesh':sr(mp)})
        o['sand']=sand(); o['debris']=debris()
    except Exception as ex: o['ex']=str(ex)[:600]
    return o
