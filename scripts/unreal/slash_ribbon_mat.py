# Script execute_tool_script (04/12, test « ruban continu ») : M_VFXC_SlashRibbon = copie de M_VFXC_SlashFlame
# (UV avec V inversé, DynParam T/RunSh/RunOff/ArcFrac, pow(ColorGamma) x EmissiveBoost, masqué, deux faces, Niagara mesh)
# + code du nœud C (scripts/slash_feu_unique/slash_ribbon_nodeC.hlsl, collé dans CODE) + entrées Streaks, Erode, VB, BodyOn.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
MT='editor_toolset.toolsets.material.MaterialTools.'
F='/Game/VFXCreator/Test/Slash_Unique/'
SRC=F+'M_VFXC_SlashFlame'; P=F+'M_VFXC_SlashRibbon'; M={'refPath':P+'.M_VFXC_SlashRibbon'}
HL='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/slash_ribbon_nodeC.txt'  # copie .txt du .hlsl (seul dossier lisible par l'outil)
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def ex(n): return P+'.M_VFXC_SlashRibbon:MaterialExpression'+n
def sp(p,v): call(O+'set_properties',{'instance':{'refPath':p},'values':json.dumps(v)})
def add(cls,x,y):
    e=call(MT+'add_expression',{'material_or_function':M,'expression_class':{'refPath':'/Script/Engine.'+cls},'x':x,'y':y})
    return e if isinstance(e,dict) else {'refPath':str(e)}
def run():
    o={}
    if not call(A+'exists',{'path':P}): call(A+'duplicate',{'path':SRC,'new_path':P})
    cu=ex('Custom_0')
    CODE=call(A+'read_file',{'file_path':HL})
    if isinstance(CODE,dict): CODE=CODE.get('content') or CODE.get('text') or json.dumps(CODE)
    assert 'FnC G;' in CODE and '&gt;' not in CODE, CODE[:200]
    sp(cu,{'code':CODE})
    sp(ex('TextureObjectParameter_0'),{'Texture':{'refPath':F+'T_SlashFlameAtlas_Toon.T_SlashFlameAtlas_Toon'}})
    cur=json.loads(call(O+'get_properties',{'instance':{'refPath':cu},'properties':['inputs']}))['inputs']
    names=[i['inputName'] for i in cur]
    new=[]
    specs=[('Streaks','MaterialExpressionTextureObjectParameter',{'ParameterName':'Streaks','Texture':{'refPath':F+'T_SlashStreaks.T_SlashStreaks'}}),
           ('Erode','MaterialExpressionTextureObjectParameter',{'ParameterName':'Erode','Texture':{'refPath':F+'T_SlashErode.T_SlashErode'}}),
           ('VB','MaterialExpressionScalarParameter',{'ParameterName':'VB','DefaultValue':0.42}),
           ('BodyOn','MaterialExpressionScalarParameter',{'ParameterName':'BodyOn','DefaultValue':1.0})]
    todo=[s for s in specs if s[0] not in names]
    if todo:
        tmpl=cur[0]
        lst=cur+[dict(json.loads(json.dumps(tmpl)),inputName=s[0]) for s in todo]
        sp(cu,{'inputs':lst})
        for k,(nm,cls,vals) in enumerate(todo):
            e=add(cls,-1400,900+k*160); sp(e['refPath'],vals)
            call(MT+'connect_expressions',{'from_expression':e,'from_output_name':'','to_expression':{'refPath':cu},'to_input_name':nm})
    try: call(MT+'recompile',{'material_or_function':M}); o['compile']='ok'
    except Exception as x: o['compile']=str(x)[:1500]
    o['save']=call(A+'save_assets',{'asset_paths':[P]})
    ins=call(MT+'get_expression_inputs',{'material_or_function':M,'expression':{'refPath':cu}})
    o['inputs']=[(i['input_name'],str((i.get('expression') or {}).get('refPath','')).split(':')[-1] if isinstance(i.get('expression'),dict) else str(i.get('expression')).split(':')[-1],i['output_name']) for i in ins]
    o['props']=call(O+'get_properties',{'instance':M,'properties':['BlendMode','TwoSided','ShadingModel','OpacityMaskClipValue','bUsedWithNiagaraMeshParticles']})
    return o
