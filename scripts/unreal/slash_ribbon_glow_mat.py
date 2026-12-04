# Script execute_tool_script (04/12, test ruban, piste B) : M_VFXC_SlashRibbonGlow = copie de M_VFXC_SlashRibbon (avec EdgeFade)
# passée en Additive ; code du Custom_0 = scripts/slash_feu_unique/slash_ribbon_glow.hlsl (copie .txt dans VFX_Lab/Saved) ;
# entrées ajoutées N, Cv, EdgeFade (nœuds existants) et GlowIntensity (0,6) ; Emissive = rgb du Custom_0 direct ; Opacity Mask débranché.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
MT='editor_toolset.toolsets.material.MaterialTools.'
F='/Game/VFXCreator/Test/Slash_Unique/'
P=F+'M_VFXC_SlashRibbonGlow'; M={'refPath':P+'.M_VFXC_SlashRibbonGlow'}
HL='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/slash_ribbon_glow.txt'
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def ex(n): return {'refPath':P+'.M_VFXC_SlashRibbonGlow:MaterialExpression'+n}
def sp(e,v): call(O+'set_properties',{'instance':e,'values':json.dumps(v)})
def run():
    o={}
    if not call(A+'exists',{'path':P}): call(A+'duplicate',{'path':F+'M_VFXC_SlashRibbon','new_path':P})
    CODE=call(A+'read_file',{'file_path':HL})
    if isinstance(CODE,dict): CODE=CODE.get('content') or CODE.get('text')
    assert 'GlowIntensity' in CODE
    sp(M,{'BlendMode':'BLEND_Additive'})
    cu=ex('Custom_0'); sp(cu,{'code':CODE})
    ins=json.loads(call(O+'get_properties',{'instance':cu,'properties':['inputs']}))['inputs']
    names=[i['inputName'] for i in ins]
    for n in ('N','Cv','EdgeFade','GlowIntensity'):
        if n in names: continue
        ins=json.loads(call(O+'get_properties',{'instance':cu,'properties':['inputs']}))['inputs']
        nw=json.loads(json.dumps(ins[0])); nw['inputName']=n; sp(cu,{'inputs':ins+[nw]})
    gi=call(MT+'add_expression',{'material_or_function':M,'expression_class':{'refPath':'/Script/Engine.MaterialExpressionScalarParameter'},'x':-1400,'y':1700})
    gi=gi if isinstance(gi,dict) else {'refPath':str(gi)}
    sp(gi,{'ParameterName':'GlowIntensity','DefaultValue':0.6})
    for a,i in ((ex('PixelNormalWS_0'),'N'),(ex('CameraVectorWS_0'),'Cv'),(ex('ScalarParameter_10'),'EdgeFade'),(gi,'GlowIntensity')):
        call(MT+'connect_expressions',{'from_expression':a,'from_output_name':'','to_expression':cu,'to_input_name':i})
    call(MT+'disconnect_from_output',{'material':M,'material_property':'MP_OpacityMask'})
    call(MT+'connect_to_output',{'expression':ex('ComponentMask_5'),'output_name':'','material_property':'MP_EmissiveColor'})
    try:
        call(MT+'recompile',{'material_or_function':M}); o['compile']='ok'
        o['save']=call(A+'save_assets',{'asset_paths':[P]})
    except Exception as x: o['compile']=str(x)[:1500]
    o['props']=call(O+'get_properties',{'instance':M,'properties':['BlendMode','TwoSided','ShadingModel','bUsedWithNiagaraMeshParticles']})
    o['em']=str(call(MT+'get_property_input',{'material':M,'material_property':'MP_EmissiveColor'}))[-60:]
    return o
