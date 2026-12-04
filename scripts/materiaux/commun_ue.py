"""Code commun (collé en tête des scripts execute_tool_script) pour construire les matériaux maîtres du générateur
dans /Game/VFXCreator/Templates/0_Materiaux/ : création, nœuds, liens, Custom HLSL à entrées nommées, instance de test."""
CODE = r'''
import json
A='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
MT='editor_toolset.toolsets.material.MaterialTools.'
MI='editor_toolset.toolsets.material_instance.MaterialInstanceTools.'
DOS='/Game/VFXCreator/Templates/0_Materiaux'
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def ref(p): return {'refPath':p+'.'+p.split('/')[-1]}
class Mat:
    def __init__(s,name,flags):
        s.P=DOS+'/'+name
        s.M=ref(s.P)
        if call(A+'exists',{'path':s.P}):
            # reconstruction : on vide le graphe du maître (l'asset et ses instances restent)
            for e in call(MT+'get_expressions',{'material_or_function':s.M}) or []:
                call(MT+'delete_expression',{'material_or_function':s.M,'expression':e if isinstance(e,dict) else {'refPath':str(e)}})
        else:
            call(A+'create_folder',{'path':DOS})
            call(MT+'create_material',{'folder_path':DOS,'asset_name':name})
        call(O+'set_properties',{'instance':s.M,'values':json.dumps(flags)})
    def add(s,cls,x,y,props=None):
        e=call(MT+'add_expression',{'material_or_function':s.M,'expression_class':{'refPath':'/Script/Engine.MaterialExpression'+cls},'x':x,'y':y})
        e=e if isinstance(e,dict) else {'refPath':str(e)}
        if props: call(O+'set_properties',{'instance':e,'values':json.dumps(props)})
        return e
    def sp(s,name,v,y,grp='Reglages'):
        return s.add('ScalarParameter',-1800,y,{'parameterName':name,'defaultValue':v,'group':grp})
    def vp(s,name,v,y,grp='Couleurs'):
        return s.add('VectorParameter',-1800,y,{'parameterName':name,'defaultValue':{'r':v[0],'g':v[1],'b':v[2],'a':v[3] if len(v)>3 else 1.0},'group':grp})
    def link(s,a,ao,b,bi): call(MT+'connect_expressions',{'from_expression':a,'from_output_name':ao,'to_expression':b,'to_input_name':bi})
    def custom(s,code,names,out='CMOT_Float4',desc='VFXM'):
        e=s.add('Custom',-600,0,{'code':code,'outputType':out,'description':desc})
        cur=json.loads(call(O+'get_properties',{'instance':e,'properties':['inputs']}))['inputs']
        cur[0]['inputName']=names[0]; call(O+'set_properties',{'instance':e,'values':json.dumps({'inputs':cur[:1]})})
        for n in names[1:]:
            cur=json.loads(call(O+'get_properties',{'instance':e,'properties':['inputs']}))['inputs']
            nw=json.loads(json.dumps(cur[0])); nw['inputName']=n
            call(O+'set_properties',{'instance':e,'values':json.dumps({'inputs':cur+[nw]})})
        return e
    def out(s,e,o,prop): call(MT+'connect_to_output',{'expression':e,'output_name':o,'material_property':prop})
    def finir(s):
        call(MT+'layout_expressions',{'material_or_function':s.M})
        try: call(MT+'recompile',{'material_or_function':s.M}); r='ok'
        except Exception as ex: r='ERR '+str(ex)[:800]
        call(A+'save_assets',{'asset_paths':[s.P]})
        return r
def maitre(name,flags,hlsl,inputs,emissive_alpha=True,desc='VFXM'):
    # inputs : liste (nom_entree, genre, valeur, groupe) ; genre = 's' scalaire, 'v' couleur/vecteur, 't' TextureObject (chemin),
    # 'n' nœud (classe d'expression, props), 'pc' couleur de particule RGBA
    m=Mat(name,flags)
    cu=m.custom(hlsl,[i[0] for i in inputs],desc=desc)
    y=-1200
    for nom,genre,val,grp in inputs:
        y+=70
        if genre=='s': e=m.add('ScalarParameter',-1800,y,{'parameterName':val[0],'defaultValue':val[1],'group':grp})
        elif genre=='v': e=m.add('VectorParameter',-1800,y,{'parameterName':val[0],'defaultValue':{'r':val[1][0],'g':val[1][1],'b':val[1][2],'a':1.0},'group':grp})
        elif genre=='t': e=m.add('TextureObjectParameter',-1800,y,{'parameterName':val[0],'texture':ref(val[1]),'group':grp})
        elif genre=='n': e=m.add(val[0],-1800,y,val[1] if len(val)>1 else None)
        if genre=='pc':
            e=m.add('ParticleColor',-1800,y); m.link(e,'RGBA',cu,nom)
        else:
            m.link(e,'',cu,nom)
    rgb=m.add('ComponentMask',-400,0,{'r':True,'g':True,'b':True,'a':False}); al=m.add('ComponentMask',-400,150,{'r':False,'g':False,'b':False,'a':True})
    m.link(cu,'',rgb,''); m.link(cu,'',al,'')
    m.out(rgb,'','MP_EmissiveColor')
    m.out(al,'','MP_OpacityMask' if flags.get('blendMode')=='BLEND_Masked' else 'MP_Opacity')
    return m,m.finir()
def instance(name,parent,scal=None,vec=None,tex=None):
    P=DOS+'/'+name
    if not call(A+'exists',{'path':P}):
        call(MI+'create',{'folder_path':DOS,'asset_name':name,'parent':ref(parent)})
    I=ref(P)
    for k,v in (scal or {}).items(): call(MI+'set_scalar_parameter',{'instance':I,'name':k,'value':v})
    for k,v in (vec or {}).items(): call(MI+'set_vector_parameter',{'instance':I,'name':k,'value':{'r':v[0],'g':v[1],'b':v[2],'a':1.0}})
    for k,v in (tex or {}).items(): call(MI+'set_texture_parameter',{'instance':I,'name':k,'value':ref(v)})
    call(A+'save_assets',{'asset_paths':[P]})
    return P
'''
