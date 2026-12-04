# Script execute_tool_script (2026-12-03) : timing de NS_C_Explosion.
# Chaque couche lit User.LifeTime (duree du compose, 1,2 s par defaut) multiplie par son facteur F :
# toute expression HLSL de l'emetteur contenant "User.LifeTime" devient "(User.LifeTime * F)".
# Lancer avec LOT = liste d'emetteurs (petits lots), puis compile et enregistre.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
T='/Game/VFXCreator/Templates/3_Complexes/NS_C_Explosion'
SCR={'emitterSpawnScript':'EmitterSpawnScript','emitterUpdateScript':'EmitterUpdateScript','particleSpawnScript':'ParticleSpawnScript','particleUpdateScript':'ParticleUpdateScript'}
# facteur = duree de la couche / duree du compose (1,2 s)
F={'Flash':0.125,'FlashLight':0.15,'Fireball':0.5,'Glow':0.5,'Ring':0.25,'Shockwave':0.25,'Distortion':0.5,
   'Sparks':0.6,'Debris':1.33,'SmokeLight':1.5,'SmokeDark':1.0}
LOT=['Flash','FlashLight','Fireball','Glow','Ring','Shockwave','Distortion','Sparks','Debris']
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':-1,'inputNameStack':st or []}
def where(e):
    W={}; t=call(S+'GetEmitterTopology',{'emitterRef':ref(e)})
    for k,v in t.items():
        if k in SCR and isinstance(v,dict):
            for mm in v.get('modules',[]): W[mm['moduleName']]=SCR[k]
    return W
def hl(e,sc,m,i,x): call(S+'SetStackInputData',{'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
def scale_lt(e,f):
    W=where(e); n=0; seen=set()
    v=call(S+'GetEmitterInputValues',{'emitterRef':ref(e)})
    for m in v:
        for i in m['inputs']:
            x=(i['value'].get('value') or {}).get('hlslExpression') if isinstance(i['value'],dict) else None
            key=(m['moduleName'],i['name'])
            if x and 'User.LifeTime' in x and 'User.LifeTime *  ' not in x and '(User.LifeTime * ' not in x and key not in seen:
                seen.add(key); hl(e,W[m['moduleName']],m['moduleName'],i['name'],x.replace('User.LifeTime','(User.LifeTime * %g)'%f)); n+=1
    return n
def comp():
    for _ in range(10):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
    iss=call(S+'GetStackIssues',{'system':sr(T)})
    return {'ok':not cs['bHasErrors'] and iss['numErrors']==0,'err':iss['numErrors'],'msg':[x['errorSummary'][:200] for x in cs['scripts'] if x['errorSummary']][:2]}
def run():
    o={}
    for e in LOT: o[e]=scale_lt(e,F[e])
    o['comp']=comp()
    if o['comp']['ok']: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
