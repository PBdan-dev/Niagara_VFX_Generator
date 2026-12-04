# Script execute_tool_script (2026-12-03, exercice 02, vague v2 variante 2) : M_VFXC_WaveSurface.
# Plan SM_WaveGrid déformé par World Position Offset (nœud Custom HLSL), piloté par le paramètre dynamique Niagara :
#   Param1 = phase 0 -> 1 (naissance 0-0,35, enroulement 0,25-0,62, effondrement 0,62-0,95), Param2 = hauteur (cm),
#   Param3 = opacité, Param4 = échelle de la particule.
# Couleur (nœud Custom pixel) : eau sombre en bas -> claire en haut, écume blanche sur la crête et la lèvre, détail T_WaveWater qui défile.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
MT='editor_toolset.toolsets.material.MaterialTools.'
P='/Game/VFXCreator/Materials/M_VFXC_WaveSurface'
PROFIL = """
float u=UV.x, v=UV.y;
float e=1.0-pow(abs(2.0*v-1.0),2.0);
float ph=saturate(D.x + 0.06*e - 0.03);
float rise=smoothstep(0.0,0.35,ph);
float curl=smoothstep(0.25,0.62,ph);
float fall=smoothstep(0.62,0.95,ph);
float c=lerp(0.30,0.68,ph);
float dx=u-c;
float sg=dx>0.0?lerp(0.14,0.07,curl):0.26;
float base=exp(-dx*dx/(sg*sg));
float amp=rise*(1.0-0.85*fall);
float h=base*amp;
float t=pow(base,3.0);
"""
WPO = PROFIL + """
float H=D.y*pow(saturate(sin(3.14159*v)),0.6);
float fx=(curl*(1.0-0.5*fall)*0.55 + fall*0.4)*H*t;
float fz=-(curl*0.25*t*saturate(dx*20.0+0.5) + fall*0.5*t)*H;
return float3(fx, 0.0, H*h+fz)*D.w;
"""
PIX = PROFIL + """
float foamv=t*curl*(1.0-0.3*fall) + fall*base*0.8;
float fm=saturate((foamv*1.1+T*0.55-0.75)*4.0);
float3 w=lerp(PC.rgb*0.22, PC.rgb*1.15+0.04, saturate(h*1.2))*(0.75+0.5*T)*(dx>0.0?1.1:0.85);
float3 col=lerp(w, float3(1.1,1.15,1.2), fm);
float a=D.z*saturate(h*5.0)*smoothstep(0.0,0.1,v)*smoothstep(1.0,0.9,v)*lerp(0.82,1.0,fm);
return float4(col,a);
"""
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def run():
    out={}
    if call(A+'exists',{'path':P}): return {'stop':'existe'}
    call(MT+'create_material',{'folder_path':'/Game/VFXCreator/Materials','asset_name':'M_VFXC_WaveSurface'})
    M={'refPath':P+'.M_VFXC_WaveSurface'}
    call(O+'set_properties',{'instance':M,'values':json.dumps({'blendMode':'BLEND_Translucent','shadingModel':'MSM_Unlit','twoSided':True,'bUsedWithNiagaraMeshParticles':True})})
    def add(cls,x,y,props=None):
        e=call(MT+'add_expression',{'material_or_function':M,'expression_class':{'refPath':'/Script/Engine.MaterialExpression'+cls},'x':x,'y':y})
        e=e if isinstance(e,dict) else {'refPath':str(e)}
        if props: call(O+'set_properties',{'instance':e,'values':json.dumps(props)})
        return e
    def link(a,ao,b,bi): call(MT+'connect_expressions',{'from_expression':a,'from_output_name':ao,'to_expression':b,'to_input_name':bi})
    tc=add('TextureCoordinate',-1600,0)
    dp=add('DynamicParameter',-1600,-300)
    ap=add('AppendVector',-1400,-300); ap2=add('AppendVector',-1250,-300)
    link(dp,'Param1',ap,'A'); link(dp,'Param2',ap,'B')
    ap3=add('AppendVector',-1250,-200); link(dp,'Param3',ap3,'A'); link(dp,'Param4',ap3,'B')
    link(ap,'',ap2,'A'); link(ap3,'',ap2,'B')
    pc=add('ParticleColor',-1600,300)
    k=add('Constant2Vector',-1600,500,{'r':3.0,'g':5.0}); m=add('Multiply',-1400,500); link(tc,'',m,'A'); link(k,'',m,'B')
    pan=add('Panner',-1250,500,{'speedX':0.12,'speedY':0.03}); link(m,'',pan,'Coordinate')
    tex=add('TextureSampleParameter2D',-1050,500,{'parameterName':'Texture','texture':{'refPath':'/Game/VFXCreator/Textures/Vague/T_WaveWater.T_WaveWater'},'samplerType':'SAMPLERTYPE_Color'})
    link(pan,'',tex,'UVs')
    cw=add('Custom',-900,-300,{'code':WPO,'outputType':'CMOT_Float3','description':'Profil de vague (WPO)','inputs':[{'inputName':'UV'},{'inputName':'D'}]})
    cp=add('Custom',-700,200,{'code':PIX,'outputType':'CMOT_Float4','description':'Couleur + ecume','inputs':[{'inputName':'UV'},{'inputName':'D'},{'inputName':'PC'},{'inputName':'T'}]})
    out['cw_in']=call(MT+'get_expression_input_names',{'expression':cw})
    link(tc,'',cw,'UV'); link(ap2,'',cw,'D')
    link(tc,'',cp,'UV'); link(ap2,'',cp,'D'); link(pc,'RGBA',cp,'PC'); link(tex,'R',cp,'T')
    rgb=add('ComponentMask',-500,150,{'r':True,'g':True,'b':True,'a':False}); al=add('ComponentMask',-500,300,{'r':False,'g':False,'b':False,'a':True})
    link(cp,'',rgb,''); link(cp,'',al,'')
    call(MT+'connect_to_output',{'expression':rgb,'output_name':'','material_property':'MP_EmissiveColor'})
    call(MT+'connect_to_output',{'expression':al,'output_name':'','material_property':'MP_Opacity'})
    call(MT+'connect_to_output',{'expression':cw,'output_name':'','material_property':'MP_WorldPositionOffset'})
    call(MT+'layout_expressions',{'material_or_function':M})
    try: call(MT+'recompile',{'material_or_function':M}); out['comp']='ok'
    except Exception as ex: out['comp']=str(ex)[:600]
    out['pc_out']=call(MT+'get_expression_output_names',{'expression':pc})
    out['saved']=call(A+'save_assets',{'asset_paths':[P]})
    return out
