# Script execute_tool_script (2026-12-03, exercice 02, FireSlash v2) : matériaux de feu « toon » (cel-shading), d'après references/slash_feu_reference.md.
# M_VFXC_FireToonMesh  : pour le croissant SM_SlashCrescent_Large. Champ procédural : bande pleine + langues dentelées sur le bord extérieur
#                        (bruit T_VFX_Noise_1 étiré qui défile). DynParam : Param1 = révélation le long de l'arc, Param2 = érosion (0 -> 1).
# M_VFXC_FireToonSprite: pour les flipbooks (R = niveaux, A = alpha, convention de la bibliothèque). DynParam Param2 = érosion.
# Les deux : champ -> rampe en paliers (cœur blanc-jaune / jaune / orange / rouge foncé / liseré sombre), opacité par seuil dur.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
MT='editor_toolset.toolsets.material.MaterialTools.'
NOISE='/Game/Hack_And_Slash_FX/Textures/Noise/T_VFX_Noise_1.T_VFX_Noise_1'
RAMP = """
float3 c0=float3(0.10,0.008,0.0), c1=float3(0.55,0.03,0.005), c2=float3(1.0,0.30,0.02), c3=float3(1.0,0.72,0.12), c4=float3(1.0,0.96,0.72);
float3 col = f>S.w ? c4 : (f>S.z ? c3 : (f>S.y ? c2 : (f>S.x ? c1 : c0)));
float a = f>0.06 ? 1.0 : 0.0;
return float4(col*Em*PC.rgb, a*PC.a);
"""
MESH = """
float u=UV.x, v=UV.y;
float head=saturate((D.x-u)*25.0);
float fo=1.0-(0.62-v)/0.62*1.25+(N-0.5)*1.3;
float fi=1.0-(v-0.62)/0.38*1.05+(N-0.5)*0.35;
float f=(v<0.62?fo:fi)*pow(saturate(sin(3.14159*u)),0.35);
f=f-(1.0-head)*2.0-D.y*(0.7+0.8*N);
float4 S=float4(0.14,0.32,0.55,0.78);
""" + RAMP
SPRITE = """
float f=T.a*(0.25+0.75*T.r);
f=f-D.y*(0.6+0.8*N);
float4 S=float4(0.16,0.45,0.68,0.9);
""" + RAMP
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def build(name,code,sprite):
    P='/Game/VFXCreator/Materials/'+name
    if call(A+'exists',{'path':P}): return 'existe'
    call(MT+'create_material',{'folder_path':'/Game/VFXCreator/Materials','asset_name':name})
    M={'refPath':P+'.'+name}
    flags={'blendMode':'BLEND_Translucent','shadingModel':'MSM_Unlit','twoSided':True}
    flags['bUsedWithNiagaraSprites' if sprite else 'bUsedWithNiagaraMeshParticles']=True
    call(O+'set_properties',{'instance':M,'values':json.dumps(flags)})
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
    tc=add('TextureCoordinate',-1600,0)
    dp=add('DynamicParameter',-1600,-300)
    pc=add('ParticleColor',-1600,300)
    em=add('ScalarParameter',-1600,450,{'parameterName':'Emissive','defaultValue':1.0})
    k=add('Constant2Vector',-1600,600,{'r':6.0 if not sprite else 1.5,'g':1.0 if not sprite else 1.5})
    m=add('Multiply',-1400,600); link(tc,'',m,'A'); link(k,'',m,'B')
    pan=add('Panner',-1250,600,{'speedX':-0.8 if not sprite else 0.0,'speedY':0.6 if sprite else 0.25}); link(m,'',pan,'Coordinate')
    nz=add('TextureSampleParameter2D',-1050,600,{'parameterName':'Bruit','texture':{'refPath':NOISE},'samplerType':'SAMPLERTYPE_LinearColor'})
    link(pan,'',nz,'UVs')
    cu=add('Custom',-700,0,{'code':code,'outputType':'CMOT_Float4','description':'Feu toon'})
    if sprite:
        tx=add('TextureSampleParameterSubUV',-1100,0,{'parameterName':'Texture','texture':{'refPath':'/Game/VFXCreator/Textures/Bibliotheque/Fire/T_FireStylized_A_8x8.T_FireStylized_A_8x8'},'samplerType':'SAMPLERTYPE_LinearColor','bBlend':False})
        setin(cu,['T','D','N','PC','Em'])
        link(tx,'RGBA',cu,'T')
    else:
        setin(cu,['UV','D','N','PC','Em'])
        link(tc,'',cu,'UV')
    link(dp,'RGBA',cu,'D'); link(nz,'R',cu,'N'); link(pc,'RGBA',cu,'PC'); link(em,'',cu,'Em')
    rgb=add('ComponentMask',-500,0,{'r':True,'g':True,'b':True,'a':False}); al=add('ComponentMask',-500,150,{'r':False,'g':False,'b':False,'a':True})
    link(cu,'',rgb,''); link(cu,'',al,'')
    call(MT+'connect_to_output',{'expression':rgb,'output_name':'','material_property':'MP_EmissiveColor'})
    call(MT+'connect_to_output',{'expression':al,'output_name':'','material_property':'MP_Opacity'})
    call(MT+'layout_expressions',{'material_or_function':M})
    try: call(MT+'recompile',{'material_or_function':M}); r='ok'
    except Exception as ex: r=str(ex)[:600]
    call(A+'save_assets',{'asset_paths':[P]})
    return r
def run():
    return {'mesh':build('M_VFXC_FireToonMesh',MESH,False),'sprite':build('M_VFXC_FireToonSprite',SPRITE,True)}
