# Bibliotheque collee en tete des scripts execute_tool_script pour les briques NS_B_*.
# new_sys / add_em / hl / val / en / setr / sete / mods / comp / user_vars.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,I32,BO,V3='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/Niagara.NiagaraInt32','/Script/Niagara.NiagaraBool','/Script/CoreUObject.Vector3f'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
SCR={'emitterSpawnScript':'EmitterSpawnScript','emitterUpdateScript':'EmitterUpdateScript','particleSpawnScript':'ParticleSpawnScript','particleUpdateScript':'ParticleUpdateScript'}
AGE='saturate(Particles.NormalizedAge)'
H1='frac(sin(Particles.UniqueID * 12.9898) * 43758.5453)'
H2='frac(sin(Particles.UniqueID * 78.233) * 43758.5453)'
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
class Sys:
    def __init__(s,T):
        s.T=T; s.W={}
        if not call(A+'exists', {'path':T}):
            call(S+'CreateNiagaraSystem', {'assetName':T.split('/')[-1],'assetPath':T.rsplit('/',1)[0],'templateSystem':{'refPath':'/Niagara/DefaultAssets/DefaultSystem.DefaultSystem'}})
        if 'Fountain' in s.ems(): call(S+'RemoveEmitter', {'emitterToRemove':s.ref('Fountain')})
    def ref(s,e,sc='',m='',st=None,ri=-1): return {'system':sr(s.T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
    def ems(s): return [x['emitterName'] for x in call(S+'GetSystemSummary', {'system':sr(s.T)})['emitters']]
    def add(s,e,tpl):
        if e not in s.ems(): call(S+'AddEmitter', {'system':sr(s.T),'templateEmitter':{'refPath':TPL+tpl+'.'+tpl},'emitterName':e})
        s.forget(e)
    def forget(s,e):
        for k in [k for k in s.W if k[0]==e]: s.W.pop(k)
    def where(s,e,m):
        if (e,m) not in s.W:
            t=call(S+'GetEmitterTopology', {'emitterRef':s.ref(e)})
            for k,v in t.items():
                if k in SCR and isinstance(v,dict):
                    for mm in v.get('modules',[]): s.W[(e,mm['moduleName'])]=SCR[k]
        return s.W.get((e,m))
    def hl(s,e,m,i,x): call(S+'SetStackInputData', {'stackInputRef':s.ref(e,s.where(e,m),m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
    def val(s,e,m,i,t,v): call(S+'SetStackInputData', {'stackInputRef':s.ref(e,s.where(e,m),m,[i]),'inputData':{'struct':{'refPath':t},'value':v}})
    def enum(s,e,m,i,path,idx,disp): s.val(e,m,i,X+'Enum',{'enum':{'refPath':path},'enumName':path.split('.')[-1]+'::NewEnumerator%d'%idx,'displayName':disp})
    def b(s,e,m,i,v): s.val(e,m,i,BO,{'value':-1 if v else 0})
    def mod(s,e,script,path,after=''):
        name=path.split('/')[-1]
        if not s.where(e,name):
            call(S+'AddModule', {'moduleLocationRef':s.ref(e,script,after),'moduleAsset':{'refPath':path+'.'+name}}); s.forget(e)
    def off(s,e,m):
        if s.where(e,m): call(S+'SetModuleEnabled', {'moduleRef':s.ref(e,s.where(e,m),m),'bEnabled':False})
    def setr(s,e,pv,ri=0): call(S+'SetRendererData', {'renderer':s.ref(e,ri=ri),'rendererData':{'propertyValues':json.dumps(pv)}})
    def getr(s,e,ri=0): return json.loads(call(S+'GetRendererData', {'rendererRef':s.ref(e,ri=ri)})['propertyValues'])
    def sete(s,e,pv): call(S+'SetEmitterData', {'emitter':s.ref(e),'emitterData':{'propertyValues':json.dumps(pv)}})
    def bounds(s,e,xy,zmin,zmax,local=True): s.sete(e,{'bLocalSpace':local,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-xy,'y':-xy,'z':zmin},'max':{'x':xy,'y':xy,'z':zmax},'isValid':True}})
    def user(s,lst):
        out=[]
        for n,d,t,v in lst:
            tt={'color':LC,'float':FL,'vec':V3,'int':I32}[t]
            out.append({'name':n,'description':d,'type':{'classStructOrEnum':{'refPath':tt}},'defaultValue':{'struct':{'refPath':tt},'value':v}})
        call(S+'AddUserVariables', {'system':sr(s.T),'variablesToAdd':out})
    def sysdata(s,pv): call(S+'SetSystemData', {'system':sr(s.T),'systemData':{'propertyValues':json.dumps(pv)}})
    def et(s,name,src='ET_Smoke'):
        p='/Game/VFXCreator/EffectTypes/'+name
        if not call(A+'exists', {'path':p}): call(A+'duplicate', {'path':'/Game/VFXCreator/EffectTypes/'+src,'new_path':p})
        s.sysdata({'EffectType':sr(p)}); return p
    def comp(s):
        for i in range(10):
            cs=call(S+'GetSystemCompileState', {'system':sr(s.T)})
            if not cs['bIsCompiling'] and not cs['bIsStale']: break
        iss=call(S+'GetStackIssues', {'system':sr(s.T)})
        return {'ok':not cs['bHasErrors'] and iss['numErrors']==0,'err':iss['numErrors'],'warn':iss['numWarnings'],
                'msg':[x['errorSummary'][:200] for x in cs['scripts'] if x['errorSummary']][:2],
                'w':[i['location']['emitterName']+'/'+i['location']['moduleName']+': '+i['shortDescription'] for i in iss['issues'] if i['severity'] in ('Warning','Error')][:4]}
    def save(s,extra=None):
        c=s.comp()
        if c['ok']: c['saved']=call(A+'save_assets', {'asset_paths':[s.T]+(extra or [])})
        return c
def loop_infinite(s,e): s.enum(e,'EmitterState','Loop Behavior','/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions',0,'Infinite')
def rate(s,e,x):
    s.mod(e,'EmitterUpdateScript','/Niagara/Modules/Emitter/SpawnRate')
    s.hl(e,'SpawnRate','SpawnRate',x)
    if s.where(e,'SpawnBurst_Instantaneous'): s.val(e,'SpawnBurst_Instantaneous','Spawn Count',I32,{'value':0})
