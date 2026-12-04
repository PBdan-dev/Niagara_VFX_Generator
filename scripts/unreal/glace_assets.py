# Script execute_tool_script (2026-12-03, exercice 02, IceSpell) : assets du sort de glace.
# - meshes SM_IceCrystal_A/B/C, SM_IceShard, SM_FrostDisc (scripts/glace_obj.py), sans collision
# - M_VFXC_IceCrystal : opaque non éclairé, facettes en 3 paliers cel (bleu profond / cyan / blanc) selon la normale,
#   pointe plus claire (UV.y), liseré Fresnel cyan. Couleur de particule multipliée.
# - M_VFXC_FrostGround : givre au sol (translucide). DynParam Param1 : x = rayon du givre (0 -> 1), y = opacité (fondu final).
#   Bord dentelé (bruit T_VFX_Noise_1 du pack, lecture), liseré blanc au front, craquelures blanches.
# - M_VFXC_FlashCelCold : flash cel à bord net (copie froide de M_VFXC_FlashCel) : cœur blanc-cyan, bord bleu glacier.
#   DynParam : y = trou central (onde), z = étoile.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
MT='editor_toolset.toolsets.material.MaterialTools.'
SM='editor_toolset.toolsets.static_mesh.StaticMeshTools.'
ROOT='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/'
MF='/Game/VFXCreator/Materials'
NOISE='/Game/Hack_And_Slash_FX/Textures/Noise/T_VFX_Noise_1.T_VFX_Noise_1'
ICE="""
float3 L=normalize(float3(0.35,-0.45,0.82));
float l=saturate(dot(normalize(N),L)*0.5+0.5);
float3 deep=float3(0.03,0.16,0.45), mid=float3(0.18,0.55,0.90), hi=float3(0.80,0.96,1.0);
float3 col = l>0.82 ? hi : (l>0.55 ? mid : deep);
col = lerp(col, hi, saturate((UV.y-0.7)*2.0)*0.5);
col += F*float3(0.35,0.85,1.0)*0.6;
return float4(col*PC.rgb*Em,1.0);
"""
FROST="""
float2 p=UV-0.5; float r=length(p)*2.0; float an=atan2(p.y,p.x);
float jag=0.78+0.22*N1+0.08*sin(an*9.0);
float edge=D.x*jag;
float inside=r<edge?1.0:0.0;
float rim=(r>edge-0.05 && r<edge)?1.0:0.0;
float crack=N2>0.64?1.0:0.0;
float3 base=float3(0.30,0.58,0.88), white=float3(0.90,0.98,1.0);
float3 col=lerp(base,white,max(rim,crack*0.75));
float a=inside*(0.30+0.30*N1+0.45*max(rim,crack))*D.y*PC.a*saturate((1.0-r)/0.1);
return float4(col*PC.rgb*Em,saturate(a));
"""
FLASH="""
float2 p=UV-0.5; float r=length(p)*2.0; float an=atan2(p.y,p.x);
float s1=pow(abs(cos(an*4.0)),10.0), s2=pow(abs(cos(an*4.0+0.7854)),10.0);
float edge=lerp(0.95, lerp(0.38,1.0,max(s1,0.55*s2)), D.z);
float hole=D.y*edge;
float a=(r<edge && r>=hole)?1.0:0.0;
float3 col = r < hole+(edge-hole)*0.55 ? float3(0.92,1.0,1.0) : float3(0.30,0.75,1.0);
return float4(col*Em*PC.rgb, a*PC.a);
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
def outputs(add,link,cu,opacity=True):
    rgb=add('ComponentMask',-400,0,{'r':True,'g':True,'b':True,'a':False}); link(cu,'',rgb,'')
    call(MT+'connect_to_output',{'expression':rgb,'output_name':'','material_property':'MP_EmissiveColor'})
    if opacity:
        al=add('ComponentMask',-400,150,{'r':False,'g':False,'b':False,'a':True}); link(cu,'',al,'')
        call(MT+'connect_to_output',{'expression':al,'output_name':'','material_property':'MP_Opacity'})
def finish(M,P):
    call(MT+'layout_expressions',{'material_or_function':M})
    try: call(MT+'recompile',{'material_or_function':M}); r='ok'
    except Exception as ex: r=str(ex)[:400]
    call(A+'save_assets',{'asset_paths':[P]})
    return r
def ice():
    M,P=mk('M_VFXC_IceCrystal',{'blendMode':'BLEND_Opaque','shadingModel':'MSM_Unlit','twoSided':False,'bUsedWithNiagaraMeshParticles':True})
    if not M: return 'existe'
    add,link=tools(M)
    tc=add('TextureCoordinate',-1200,0); nw=add('VertexNormalWS',-1200,150); pc=add('ParticleColor',-1200,300)
    em=add('ScalarParameter',-1200,450,{'parameterName':'Emissive','defaultValue':1.3})
    fr=add('Fresnel',-1200,600,{'exponent':3.0,'baseReflectFraction':0.0})
    cu=add('Custom',-700,0,{'code':ICE,'outputType':'CMOT_Float4','description':'Glace cel'})
    setin(cu,['UV','N','F','PC','Em'])
    link(tc,'',cu,'UV'); link(nw,'',cu,'N'); link(fr,'',cu,'F'); link(pc,'RGBA',cu,'PC'); link(em,'',cu,'Em')
    outputs(add,link,cu,False)
    return finish(M,P)
def frost():
    M,P=mk('M_VFXC_FrostGround',{'blendMode':'BLEND_Translucent','shadingModel':'MSM_Unlit','twoSided':True,'bUsedWithNiagaraMeshParticles':True})
    if not M: return 'existe'
    add,link=tools(M)
    tc=add('TextureCoordinate',-1700,0); dp=add('DynamicParameter',-1700,-300); pc=add('ParticleColor',-1700,400)
    em=add('ScalarParameter',-1700,550,{'parameterName':'Emissive','defaultValue':1.0})
    outs=[]
    for k,s in enumerate((2.5,7.0)):
        c=add('Constant',-1500,150+k*300,{'r':s})
        m=add('Multiply',-1350,150+k*300); link(tc,'',m,'A'); link(c,'',m,'B')
        nz=add('TextureSampleParameter2D',-1000,150+k*300,{'parameterName':'Bruit%d'%(k+1),'texture':{'refPath':NOISE},'samplerType':'SAMPLERTYPE_LinearColor'})
        link(m,'',nz,'UVs'); outs.append(nz)
    cu=add('Custom',-600,0,{'code':FROST,'outputType':'CMOT_Float4','description':'Givre'})
    setin(cu,['UV','N1','N2','D','PC','Em'])
    link(tc,'',cu,'UV'); link(outs[0],'R',cu,'N1'); link(outs[1],'R',cu,'N2'); link(dp,'RGBA',cu,'D'); link(pc,'RGBA',cu,'PC'); link(em,'',cu,'Em')
    outputs(add,link,cu)
    return finish(M,P)
def flash():
    M,P=mk('M_VFXC_FlashCelCold',{'blendMode':'BLEND_Translucent','shadingModel':'MSM_Unlit','twoSided':True,'bUsedWithNiagaraSprites':True})
    if not M: return 'existe'
    add,link=tools(M)
    tc=add('TextureCoordinate',-1200,0); dp=add('DynamicParameter',-1200,-300); pc=add('ParticleColor',-1200,300)
    em=add('ScalarParameter',-1200,450,{'parameterName':'Emissive','defaultValue':1.6})
    cu=add('Custom',-700,0,{'code':FLASH,'outputType':'CMOT_Float4','description':'Flash cel froid'})
    setin(cu,['UV','D','PC','Em'])
    link(tc,'',cu,'UV'); link(dp,'RGBA',cu,'D'); link(pc,'RGBA',cu,'PC'); link(em,'',cu,'Em')
    outputs(add,link,cu)
    return finish(M,P)
def run():
    o={}
    try:
        for n in ('SM_IceCrystal_A','SM_IceCrystal_B','SM_IceCrystal_C','SM_IceShard','SM_FrostDisc'):
            mp='/Game/VFXCreator/Meshes/'+n
            if not call(A+'exists',{'path':mp}):
                call(SM+'import_file',{'folder_path':'/Game/VFXCreator/Meshes','asset_name':n,'source_file':ROOT+'meshes/'+n+'.obj'})
                try: call(SM+'remove_collisions',{'mesh':sr(mp)})
                except Exception as ex: o['col_'+n]=str(ex)[:150]
                call(A+'save_assets',{'asset_paths':[mp]})
            o[n]=call(SM+'get_bounds',{'mesh':sr(mp)})
        o['ice']=ice(); o['frost']=frost(); o['flash']=flash()
    except Exception as ex: o['ex']=str(ex)[:600]
    return o
