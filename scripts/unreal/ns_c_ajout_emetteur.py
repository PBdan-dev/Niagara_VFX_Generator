# Script execute_tool_script (2026-12-03) : ajoute UN emetteur copie d'un NS source dans Templates/3_Complexes/NS_C_Explosion,
# puis compile (etat) et enregistre. Parametres en tete : NEW (nom dans le compose), SRC (NS source), EM (nom affiche).
# Nom d'objet interne : lu dans GetEmitterTopology (":<Obj>.NiagaraScriptSource") ; sinon 2 essais au plus : EM+'_0', EM.
import json, re
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
T='/Game/VFXCreator/Templates/3_Complexes/NS_C_Explosion'
NEW='Flash'; SRC='/Game/VFXCreator/Templates/1_Briques/NS_B_Flash_Proc'; EM='Lueur'
def call(n, k):
    r=execute_tool(n, json.dumps(k)); r=json.loads(json.dumps(r, default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ems(p): return [x['emitterName'] for x in call(S+'GetSystemSummary',{'system':sr(p)})['emitters']]
def run():
    o={}
    if NEW in ems(T): return {'deja':NEW}
    ref={'system':sr(SRC),'emitterName':EM,'scriptName':'','moduleName':'','rendererIndex':-1,'inputNameStack':[]}
    t=json.dumps(call(S+'GetEmitterTopology',{'emitterRef':ref}))
    found=sorted(set(re.findall(r':([A-Za-z0-9_]+)\.NiagaraScriptSource', t)))
    cands=found or [EM+'_0', EM]
    base=SRC+'.'+SRC.split('/')[-1]+':'
    o['cands']=cands
    for c in cands[:2]:
        try:
            call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':base+c},'emitterName':NEW}); o['objet']=c; break
        except Exception as ex: o.setdefault('refus',[]).append(c)
    o['ems']=ems(T)
    o['compile']=call(S+'GetSystemCompileState',{'system':sr(T)}).get('aggregateStatus')
    o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
