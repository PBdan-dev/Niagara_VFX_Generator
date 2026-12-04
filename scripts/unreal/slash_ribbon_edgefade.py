# Script execute_tool_script (04/12, test ruban, piste A) : EdgeFade tramé dans M_VFXC_SlashRibbon.
# Opacity Mask = DitherTemporalAA( a × lerp(1, saturate(|dot(PixelNormalWS, CameraVector)| × 4), EdgeFade) ), EdgeFade défaut 1 (0 = off).
# NB : la classe MaterialExpressionDitherTemporalAA n'existe pas -> MaterialFunctionCall sur la fonction moteur
#   /Engine/Functions/Engine_MaterialFunctions02/Utility/DitherTemporalAA (entrée « Alpha Threshold », sortie « Result »),
#   branchée à la main en 3 appels (voir compte rendu). Le code ci-dessous échoue à la ligne di=add(...).
# Nœud Custom « EdgeMask » (entrées A, N, Cv, EdgeFade). a = ComponentMask_6 (canal a du nœud C), déjà branché sur l'Opacity Mask.
import json
A_='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
MT='editor_toolset.toolsets.material.MaterialTools.'
P='/Game/VFXCreator/Test/Slash_Unique/M_VFXC_SlashRibbon'; M={'refPath':P+'.M_VFXC_SlashRibbon'}
CODE='return A * lerp(1.0, saturate(abs(dot(normalize(N), normalize(Cv))) * 4.0), EdgeFade);'
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sp(e,v): call(O+'set_properties',{'instance':e,'values':json.dumps(v)})
def add(cls,x,y):
    e=call(MT+'add_expression',{'material_or_function':M,'expression_class':{'refPath':'/Script/Engine.'+cls},'x':x,'y':y})
    return e if isinstance(e,dict) else {'refPath':str(e)}
def ex(n): return {'refPath':P+'.M_VFXC_SlashRibbon:MaterialExpression'+n}
def run():
    o={}
    exs=[e['refPath'].split(':')[-1] for e in call(MT+'get_expressions',{'material_or_function':M})]
    if 'MaterialExpressionDitherTemporalAA_0' in exs: return {'deja':True}
    cu=add('MaterialExpressionCustom',300,700)
    ins=json.loads(call(O+'get_properties',{'instance':cu,'properties':['inputs']}))['inputs']
    t=json.loads(json.dumps(ins[0])); t['inputName']='A'
    sp(cu,{'code':CODE,'OutputType':'CMOT_Float1','Description':'EdgeMask','inputs':[t]})
    for n in ('N','Cv','EdgeFade'):
        ins=json.loads(call(O+'get_properties',{'instance':cu,'properties':['inputs']}))['inputs']
        nw=json.loads(json.dumps(ins[0])); nw['inputName']=n; sp(cu,{'inputs':ins+[nw]})
    pn=add('MaterialExpressionPixelNormalWS',0,760)
    cv=add('MaterialExpressionCameraVectorWS',0,820)
    ef=add('MaterialExpressionScalarParameter',0,880); sp(ef,{'ParameterName':'EdgeFade','DefaultValue':1.0})
    di=add('MaterialExpressionDitherTemporalAA',600,700)
    call(MT+'connect_expressions',{'from_expression':ex('ComponentMask_6'),'from_output_name':'','to_expression':cu,'to_input_name':'A'})
    call(MT+'connect_expressions',{'from_expression':pn,'from_output_name':'','to_expression':cu,'to_input_name':'N'})
    call(MT+'connect_expressions',{'from_expression':cv,'from_output_name':'','to_expression':cu,'to_input_name':'Cv'})
    call(MT+'connect_expressions',{'from_expression':ef,'from_output_name':'','to_expression':cu,'to_input_name':'EdgeFade'})
    o['di_in']=call(MT+'get_expression_input_names',{'expression':di})
    call(MT+'connect_expressions',{'from_expression':cu,'from_output_name':'','to_expression':di,'to_input_name':o['di_in'][0]})
    call(MT+'connect_to_output',{'expression':di,'output_name':'','material_property':'MP_OpacityMask'})
    try:
        call(MT+'recompile',{'material_or_function':M}); o['compile']='ok'
        o['save']=call(A_+'save_assets',{'asset_paths':[P]})
    except Exception as x: o['compile']=str(x)[:1500]
    o['om']=str(call(MT+'get_property_input',{'material':M,'material_property':'MP_OpacityMask'}))[-70:]
    return o
