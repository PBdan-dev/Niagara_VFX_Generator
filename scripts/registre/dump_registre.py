"""Relevé (LECTURE SEULE) pour le registre du générateur : NS de Templates (User params, émetteurs, renderers)
et matériaux maîtres M_VFXC_* (paramètres, blend). Sortie : scripts/registre/out/dump_*.json
Usage : python dump_registre.py [ns|mat]"""
import sys, json, os
sys.path.insert(0, r"C:\Users\pbdan\Claude_Files\Claude_Projects\Niagara VFX Creator\scripts\controle")
from mcp_ue import Unreal
OUT = r"C:\Users\pbdan\Claude_Files\Claude_Projects\Niagara VFX Creator\scripts\registre\out"
os.makedirs(OUT, exist_ok=True)

ENTETE = r'''
import json
S='NiagaraToolsets.NiagaraToolset_System.'
A='editor_toolset.toolsets.asset.AssetTools.'
MI='editor_toolset.toolsets.material_instance.MaterialInstanceTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(T,e,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':'','moduleName':'','rendererIndex':ri,'inputNameStack':[]}
'''

NS_CODE = ENTETE + r'''
KEYS=('Material','Mesh','Alignment','FacingMode','SubImageSize','bSubImageBlend')
def run():
    out={}
    for P in LST:
        try:
            s=call(S+'GetSystemSummary',{'system':sr(P)})
        except Exception as ex:
            out[P]={'err':str(ex)[:200]}; continue
        d={'user':[],'em':[]}
        for u in s['userVariables']:
            dv=u.get('defaultValue',{}).get('value')
            d['user'].append({'n':u['name'],'t':u['type'].get('classStructOrEnum',{}).get('refPath','').split('.')[-1],'v':dv,'d':u.get('description','')})
        for e in s['emitters']:
            n=e['emitterName']; rs=[]
            for i,rc in enumerate(e['rendererClasses']):
                c=rc['refPath'].split('.')[-1].replace('NiagaraRendererProperties','').replace('Niagara','')
                try:
                    pv=json.loads(call(S+'GetRendererData',{'rendererRef':ref(P,n,i)})['propertyValues'])
                    rs.append({'c':c,'p':{k:json.dumps(v)[:220] for k,v in pv.items() if any(x in k for x in KEYS)}})
                except Exception as ex:
                    rs.append({'c':c,'err':str(ex)[:80]})
            d['em'].append({'n':n,'on':e['bEnabled'],'sim':e['simTarget'],'r':rs})
        out[P]=d
    return {'o':json.dumps(out)}
'''

MAT_CODE = ENTETE + r'''
def run():
    out={}
    for P in LST:
        d={}
        try: d['params']=call(MI+'list_parameters',{'material':sr(P)})
        except Exception as ex: d['params']='ERR '+str(ex)[:150]
        try: d['props']=call(O+'get_properties',{'instance':sr(P),'properties':['MaterialDomain','BlendMode','ShadingModel','TwoSided','bUsedWithNiagaraSprites','bUsedWithNiagaraMeshParticles','bUsedWithNiagaraRibbons']})
        except Exception as ex: d['props']='ERR '+str(ex)[:150]
        out[P]=d
    return {'o':json.dumps(out,default=str)}
'''

def liste(ue, dossier, prefixe):
    r = ue.script(ENTETE + "def run():\n    return {'o':json.dumps(call(A+'find_assets',{'folder_path':'%s','name':'','recursive':True}))}\n" % dossier)
    v = json.loads(r['o']) if isinstance(r, dict) else r
    return sorted(p for p in v if p.split('/')[-1].startswith(prefixe))

if __name__ == "__main__":
    ue = Unreal()
    quoi = sys.argv[1] if len(sys.argv) > 1 else "ns"
    if quoi == "ns":
        lst = liste(ue, "/Game/VFXCreator/Templates", "NS_")
        code, nom = NS_CODE, "dump_ns.json"
    else:
        lst = liste(ue, "/Game/VFXCreator/Materials", "M_")
        code, nom = MAT_CODE, "dump_mat.json"
    res = {}
    for i in range(0, len(lst), 6):
        lot = lst[i:i+6]
        r = ue.script("LST=" + json.dumps(lot) + "\n" + code)
        res.update(json.loads(r['o']) if isinstance(r, dict) else {})
        print(i + len(lot), "/", len(lst), flush=True)
    with open(os.path.join(OUT, nom), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("ok", nom, len(res))
