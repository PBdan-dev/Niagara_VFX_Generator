# Script execute_tool_script (04/12, test « ruban continu ») : NS_C_FireSlash_Ribbon (copie de NS_C_FireSlash_Single, original non touché).
# ArcBody -> SM_FireSlash_Ribbon + MI_SlashRibbon_Main (échelle et DynParam gardés).
# FlameWall_Back -> SM_FireSlash_Ribbon + MI_SlashRibbon_Back, X = Scale*0,94*(1+0,07 s), Y = -X*Mirror, Z = Scale*0,85.
# FlameWall_Crest / _Front : pas d'outil MCP pour l'état « enabled » d'un émetteur (EmitterHandles illisible) ->
#   SpawnBurst_Instantaneous coupé + renderer bIsEnabled = false (émetteur gardé, aucune particule, rien de rendu).
import json, time
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
UP,EU='ParticleUpdateScript','EmitterUpdateScript'
F='/Game/VFXCreator/Test/Slash_Unique'
T=F+'/NS_C_FireSlash_Ribbon'
OFF=['FlameWall_Crest','FlameWall_Front']
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary',{'system':sr(T)})['emitters']]
def hl(e,sc,m,i,x): call(S+'SetStackInputData',{'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
TT='(saturate(Particles.NormalizedAge) * 0.6)'
XS='saturate((%s - 0.08) / 0.37)'%TT
SS='(%s * %s * (3.0 - 2.0 * %s))'%(XS,XS,XS)
def setmod(e):
    t=call(S+'GetEmitterTopology',{'emitterRef':ref(e)})
    return [x for x in t['particleUpdateScript']['modules'] if x.get('bIsSetParametersModule')][0]['moduleName']
def comp():
    time.sleep(0.5)
    for _ in range(100):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:400] for x in cs['scripts'] if x['errorSummary']][:3]}
def refresh():
    for e in ems():
        if e in OFF: continue
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,EU,'SpawnBurst_Instantaneous'),'bEnabled':False}); comp()
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,EU,'SpawnBurst_Instantaneous'),'bEnabled':True}); comp()
def rend(e,mi):
    p={'Meshes':[{'mesh':sr(F+'/SM_FireSlash_Ribbon'),'scale':{'x':1,'y':1,'z':1}}],'bOverrideMaterials':True,'OverrideMaterials':[{'explicitMat':sr(F+'/'+mi)}]}
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
def run():
    o={}
    try:
        rend('ArcBody','MI_SlashRibbon_Main')
        rend('FlameWall_Back','MI_SlashRibbon_Back')
        m=setmod('FlameWall_Back')
        XX='(User.Scale * 0.94 * (1.0 + 0.07 * %s))'%SS
        hl('FlameWall_Back',UP,m,'Particles.Scale','float3(%s, -%s * User.Mirror, User.Scale * 0.85)'%(XX,XX))
        for e in OFF:
            call(S+'SetModuleEnabled',{'moduleRef':ref(e,EU,'SpawnBurst_Instantaneous'),'bEnabled':False})
            call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'bIsEnabled':False})}})
        comp(); refresh()
    except Exception as ex: o['ex']=str(ex)[:800]
    o['c']=comp()
    for e in ('ArcBody','FlameWall_Back'):
        r=json.loads(call(S+'GetRendererData',{'renderer':ref(e,ri=0)})['propertyValues'])
        o[e]=(str(r.get('Meshes'))[:160],str(r.get('OverrideMaterials'))[:160])
        m=setmod(e)
        o[e+'_dp']=str(call(S+'GetStackInputData',{'stackInputRef':ref(e,UP,m,['Particles.DynamicMaterialParameter'])}))[-120:]
        o[e+'_sc']=str(call(S+'GetStackInputData',{'stackInputRef':ref(e,UP,m,['Particles.Scale'])}))[-160:]
    for e in OFF:
        r=json.loads(call(S+'GetRendererData',{'renderer':ref(e,ri=0)})['propertyValues'])
        t=call(S+'GetEmitterTopology',{'emitterRef':ref(e)})
        o[e]=(r.get('bIsEnabled'),[(x['moduleName'],x['enabled']) for x in t['emitterUpdateScript']['modules']])
    if not o['c']['err'] and 'ex' not in o: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
