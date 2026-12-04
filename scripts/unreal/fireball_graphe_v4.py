# Script pour ProgrammaticToolset.execute_tool_script (a coller dans l'argument "script").
# Reecrit le graphe de /Game/VFXCreator/Composed/BP_VFXC_Fireball (version 4, retenue).
import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
A='editor_toolset.toolsets.asset.AssetTools.'
P='/Game/VFXCreator/Composed/BP_VFXC_Fireball'
BP={'refPath':P+'.BP_VFXC_Fireball'}
G={'refPath':P+'.BP_VFXC_Fireball:EventGraph'}
TP='/Game/VFXCreator/Templates/'
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def fx(v, sysn, loc, col, scale, life=None, prio=None):
    s='  (bind %s (Niagara|SpawnSystematLocation :SystemTemplate "%s%s.%s" :Location %s))\n'%(v,TP,sysn,sysn,loc)
    s+='  (Niagara|SetNiagaraVariable(LinearColor) :self %s :InVariableName "User.Color" :InValue %s)\n'%(v,col)
    s+='  (Niagara|SetNiagaraVariable(Float) :self %s :InVariableName "User.Scale" :InValue (* ech %s))\n'%(v,scale)
    if life: s+='  (Niagara|SetNiagaraVariable(Float) :self %s :InVariableName "User.LifeTime" :InValue %s)\n'%(v,life)
    if prio is not None: s+='  (Rendering|SetTranslucentSortPriority :self %s :NewTranslucentSortPriority %d)\n'%(v,prio)
    return s
def run():
    for n in call(B+'find_nodes', {'graph':G,'title':''}):
        if 'K2Node_Event_' not in n['refPath']: call(B+'delete_node', {'node':n})
    code='(event EventBeginPlay\n'
    code+='  (bind feu (Variables|Default|GetCouleurFeu))\n  (bind fum (Variables|Default|GetCouleurFumee))\n'
    code+='  (bind ech (Variables|Default|GetEchelle))\n  (bind boule (Variables|Default|GetBoule))\n'
    code+='  (bind depart (Transformation|GetActorLocation))\n'
    code+='  (Niagara|SetNiagaraVariable(LinearColor) :self boule :InVariableName "User.Color" :InValue feu)\n'
    code+='  (Niagara|SetNiagaraVariable(Float) :self boule :InVariableName "User.Scale" :InValue ech)\n'
    code+=fx('tir','NS_T_Impact_Flux','depart','feu','1.8','0.2')
    code+='  (Utilities|FlowControl|Delay :Duration (Variables|Default|GetDureeVol))\n'
    code+='  (Components|Movement|StopMovementImmediately :self (Variables|Default|GetMouvement))\n'
    code+='  (Components|Activation|Deactivate :self boule)\n'
    code+='  (Rendering|SetVisibility :self boule :bNewVisibility false)\n'
    code+='  (bind fin (Transformation|GetActorLocation))\n'
    code+='  (bind haut (+ fin (Math|Vector|MakeVector :X 0.0 :Y 0.0 :Z (* ech 110.0))))\n'
    code+=fx('imp','NS_T_Impact_Flux','haut','feu','3.0','0.3',4)
    code+=fx('onde','NS_T_Shockwave_Flux','fin','feu','1.0','0.6',0)
    code+=fx('flammes','NS_T_Smoke_Flux','haut','feu','1.0','0.6',2)
    code+=fx('etin','NS_T_Sparks_Flux','haut','feu','0.9',None,3)
    code+='  (Utilities|FlowControl|Delay :Duration 0.12)\n'
    code+=fx('fumee','NS_T_Smoke_Flux','haut','fum','1.1','1.2',1)
    code+='  (Actor|SetLifeSpan :InLifespan 2.0))\n'
    out={}
    out['write']=str(call(B+'write_graph_dsl', {'graph':G,'code':code}))[:400]
    out['comp']=str(call(B+'compile_blueprint', {'blueprint':BP,'warnings_as_errors':True}))[:300]
    r=str(call(B+'read_graph_dsl', {'graph':G}))
    out['spawns']=r.count('SpawnSystemAtLocation'); out['vis']='SetVisibility' in r; out['events']=r.count('(event ')
    out['saved']=call(A+'save_assets', {'asset_paths':[P]})
    return out
