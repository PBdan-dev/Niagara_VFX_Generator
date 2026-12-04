# Brief 4, étape 3 : entrée ArcFrac dans les nœuds A (M_VFXC_SlashArc) et B (M_VFXC_SlashFlame).
# Copie de sécurité <MAT>_b3, DynParam renommé (T, RunSh, RunOff, ArcFrac), masque A du RGBA -> entrée ArcFrac du Custom,
# deux lignes insérées après « float u = UV.x; ». Une matière par exécution : MAT = ...
import json
MAT='M_VFXC_SlashArc'
A='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
MT='editor_toolset.toolsets.material.MaterialTools.'
F='/Game/VFXCreator/Test/Slash_Unique/'
INS='float u = UV.x;\nif (u > ArcFrac) return float4(0, 0, 0, 0);  // brief 4 : ArcAngle\nu = u / max(ArcFrac, 0.05);'
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def run():
    o={}
    P=F+MAT; M={'refPath':P+'.'+MAT}
    if not call(A+'exists',{'path':P+'_b3'}): call(A+'duplicate',{'path':P,'new_path':P+'_b3'})
    ex=[e['refPath'] for e in call(MT+'get_expressions',{'material_or_function':M})]
    dp=[x for x in ex if 'DynamicParameter' in x.split(':')[-1]][0]
    cu=[x for x in ex if 'Custom' in x.split(':')[-1]][0]
    call(O+'set_properties',{'instance':{'refPath':dp},'values':json.dumps({'paramNames':['T','RunSh','RunOff','ArcFrac']})})
    code=json.loads(call(O+'get_properties',{'instance':{'refPath':cu},'properties':['code']}))['code']
    if 'ArcFrac' not in code:
        assert code.count('float u = UV.x;')==1
        code=code.replace('float u = UV.x;',INS)
        call(O+'set_properties',{'instance':{'refPath':cu},'values':json.dumps({'code':code})})
    cur=json.loads(call(O+'get_properties',{'instance':{'refPath':cu},'properties':['inputs']}))['inputs']
    if 'ArcFrac' not in [i['inputName'] for i in cur]:
        nw=json.loads(json.dumps(cur[0])); nw['inputName']='ArcFrac'
        call(O+'set_properties',{'instance':{'refPath':cu},'values':json.dumps({'inputs':cur+[nw]})})
        e=call(MT+'add_expression',{'material_or_function':M,'expression_class':{'refPath':'/Script/Engine.MaterialExpressionComponentMask'},'x':-900,'y':500})
        e=e if isinstance(e,dict) else {'refPath':str(e)}
        call(O+'set_properties',{'instance':e,'values':json.dumps({'r':False,'g':False,'b':False,'a':True})})
        call(MT+'connect_expressions',{'from_expression':{'refPath':dp},'from_output_name':'RGBA','to_expression':e,'to_input_name':''})
        call(MT+'connect_expressions',{'from_expression':e,'from_output_name':'','to_expression':{'refPath':cu},'to_input_name':'ArcFrac'})
    call(MT+'recompile',{'material_or_function':M})
    o['save']=call(A+'save_assets',{'asset_paths':[P,P+'_b3']})
    o['inputs']=[(i['inputName'],i['input']['expression']['refPath'].split(':')[-1] if i['input'].get('expression') else None,i['input'].get('mask'),i['input'].get('maskA')) for i in json.loads(call(O+'get_properties',{'instance':{'refPath':cu},'properties':['inputs']}))['inputs']]
    return o
