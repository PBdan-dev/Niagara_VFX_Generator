import json
# Audit 04/12 (LECTURE SEULE) : pour chaque brique/template, variables User, emetteurs, modules actifs, renderers (materiau, mesh).
S='NiagaraToolsets.NiagaraToolset_System.'
B='/Game/VFXCreator/Templates/1_Briques/'
T='/Game/VFXCreator/Templates/2_Base/'
LST=[B+'NS_B_Trail_Flux',B+'NS_B_GroundMark_Flux',B+'NS_B_Distortion_Proc',B+'NS_B_Debris_Mesh_Proc',B+'NS_B_DarkSmoke_Pack',
     B+'NS_B_Flash_Proc',T+'NS_T_Shield_Flux',T+'NS_T_Fire_Pack',T+'NS_T_Smoke_Flux',T+'NS_T_Fire_Candle_Baked',T+'NS_T_Slash_Flux']
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(T,e,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':'','moduleName':'','rendererIndex':ri,'inputNameStack':[]}
KEYS=('Material','Mesh','Alignment','FacingMode','SourceMode','bSubImageBlend','SubImageSize','LightRadius','RadiusScale','UVScale')
def run():
    out={}
    for P in LST:
        try:
            s=call(S+'GetSystemSummary',{'system':sr(P)})
        except Exception as ex:
            out[P.split('/')[-1]]='ERR '+str(ex)[:120]; continue
        d={'user':[u['name'] for u in s['userVariables']],'em':{}}
        for e in s['emitters']:
            n=e['emitterName']
            t=call(S+'GetEmitterTopology',{'emitterRef':ref(P,n)})
            mods={}
            for k in ('emitterSpawnScript','emitterUpdateScript','particleSpawnScript','particleUpdateScript'):
                v=t.get(k)
                if isinstance(v,dict): mods[k[:-6]]=[m['moduleName'] for m in v.get('modules',[]) if m.get('enabled',True)]
            rs=[]
            for i,rc in enumerate(e['rendererClasses']):
                try:
                    pv=json.loads(call(S+'GetRendererData',{'rendererRef':ref(P,n,i)})['propertyValues'])
                    rs.append({'cls':rc['refPath'].split('.')[-1].replace('NiagaraRendererProperties','').replace('Niagara',''),
                               'p':{k:(json.dumps(v)[:160]) for k,v in pv.items() if any(x in k for x in KEYS)}})
                except Exception as ex:
                    rs.append({'cls':rc['refPath'].split('.')[-1],'err':str(ex)[:80]})
            d['em'][n]={'on':e['bEnabled'],'sim':e['simTarget'],'mods':mods,'r':rs}
        out[P.split('/')[-1]]=d
    return {'o':json.dumps(out)}
