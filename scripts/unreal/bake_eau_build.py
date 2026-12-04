# Script pour execute_tool_script : simulation dense d'eclaboussure a cuire (piste B, nuit 2026-12-03).
# Niagara Fluids FLIP fonctionne (Hose, Pool) mais le modele Splash ne fait rien et la pile de l'emitter FLIP
# n'est pas lisible par les outils MCP : on ne peut pas le faconner en eclaboussure. Piste B retenue :
# simulation de particules dense (environ 3 700 particules, CPU, editeur seulement), cuite en flipbook.
# Sol calcule (rebond analytique a z = 0), pas de collision de scene.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
FL,I32,BO,V3,LC,POS='/Script/Niagara.NiagaraFloat','/Script/Niagara.NiagaraInt32','/Script/Niagara.NiagaraBool','/Script/CoreUObject.Vector3f','/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraPosition'
T='/Game/VFXCreator/Bake/NS_Bake_Water'
SRC='/Game/VFXCreator/Templates/Flux/NS_T_Water_v4'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
SCR={'emitterSpawnScript':'EmitterSpawnScript','emitterUpdateScript':'EmitterUpdateScript','particleSpawnScript':'ParticleSpawnScript','particleUpdateScript':'ParticleUpdateScript'}
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
G='(980.0 * User.Scale)'
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary', {'system':sr(T)})['emitters']]
def where(e,m):
    t=call(S+'GetEmitterTopology', {'emitterRef':ref(e)})
    for k,v in t.items():
        if k in SCR and isinstance(v,dict) and m in [x['moduleName'] for x in v.get('modules',[])]: return SCR[k]
def hl(e,m,i,x,sc=None): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc or where(e,m),m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
def val(e,m,i,t,v,sc=None): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc or where(e,m),m,[i]),'inputData':{'struct':{'refPath':t},'value':v}})
DEF={FL:{'value':0.0},I32:{'value':0},V3:{'x':0.0,'y':0.0,'z':0.0},POS:{'x':0.0,'y':0.0,'z':0.0}}
def setp(e,sc,entries,after=''):
    # after : module apres lequel inserer (ex. 'ScaleColor', donc avant SolveForcesAndVelocity)
    r=call(S+'AddSetParametersModule', {'moduleLocationRef':ref(e,sc,after),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    mn=r['moduleName']
    for n,t,x in entries: hl(e,mn,n,x,sc)
    return mn
def h(a): return 'frac(sin((Particles.UniqueID * 1.0 + 1.0) * %s) * 43758.5453)'%a
def omni(e, n, t0):
    call(S+'AddEmitter', {'system':sr(T),'templateEmitter':{'refPath':TPL+'OmnidirectionalBurst.OmnidirectionalBurst'},'emitterName':e})
    val(e,'SpawnBurst_Instantaneous','Spawn Count',I32,{'value':n}); hl(e,'SpawnBurst_Instantaneous','Spawn Time',t0)
    hl(e,'EmitterState','Loop Duration','3.0 * User.LifeTime')
    for m,sc in (('ShapeLocation',SP),('AddVelocity',SP),('Drag',UP)):
        call(S+'SetModuleEnabled', {'moduleRef':ref(e,sc,m),'bEnabled':False})
def bounds(e): call(S+'SetEmitterData', {'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-1500,'y':-1500,'z':-100},'max':{'x':1500,'y':1500,'z':1500},'isValid':True}})}})
def comp():
    for i in range(10):
        cs=call(S+'GetSystemCompileState', {'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:300] for x in cs['scripts'] if x['errorSummary']][:3]}
def sol(e):
    # rebond analytique sur le sol z = 0 : la vitesse verticale s'inverse et s'amortit, l'horizontale freine.
    # Insere apres ScaleColor, AVANT SolveForcesAndVelocity : place apres, il ecrasait la vitesse resolue (gravite perdue).
    c='(step(Particles.Position.z, 0.5) * step(Particles.Velocity.z, 0.0))'
    setp(e,UP,[('Particles.Velocity',V3,'lerp(Particles.Velocity, float3(Particles.Velocity.x * 0.5, Particles.Velocity.y * 0.5, -Particles.Velocity.z * 0.2), %s)'%c),
               ('Particles.Position',POS,'float3(Particles.Position.x, Particles.Position.y, max(Particles.Position.z, 0.0))')],'ScaleColor')
def goutte(e, n, t0, vel, pos, smin, smax, life, stretch):
    omni(e,n,t0)
    hl(e,'InitializeParticle','Color','float4(lerp(float3(1.0, 1.0, 1.0), User.Color.rgb, 0.25) * 1.6, 1.0)')
    hl(e,'InitializeParticle','Uniform Sprite Size Min','%s * User.Scale'%smin); hl(e,'InitializeParticle','Uniform Sprite Size Max','%s * User.Scale'%smax)
    setp(e,SP,[('Particles.Position',POS,pos),('Particles.Velocity',V3,vel),('Particles.Lifetime',FL,life)])
    hl(e,'GravityForce','Gravity','float3(0.0, 0.0, -%s)'%G)
    hl(e,'ScaleSpriteSize','Scale Factor',stretch)
    hl(e,'ScaleColor','Scale Alpha','1.0 - pow(saturate(Particles.NormalizedAge), 4.0)')
    sol(e)
    call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr('/Game/VFXCreator/Materials/V2/MI_V2_WaterDrop_Flux'),'Alignment':'VelocityAligned'})}})
    bounds(e)
def run():
    out={}
    if not call(A+'exists', {'path':T}): call(A+'duplicate', {'path':SRC,'new_path':T})
    for e in ems(): call(S+'RemoveEmitter', {'emitterToRemove':ref(e)})
    th='(6.2832 * %s)'%h('12.9898')
    k=h('78.233')
    # Nappe : couronne dense, la hauteur d'ejection et la vitesse varient continument (k)
    # couronne : vitesse radiale presque constante, hauteur d'ejection etalee (version des assets enregistres)
    k='pow(%s, 0.8)'%h('78.233')
    vr='(User.SplashVr * (0.8 + 0.4 * %s) * (0.95 + 0.1 * %s))'%(k,h('3.17'))
    vz='(User.SplashVz * (0.08 + 0.95 * %s))'%k
    goutte('Nappe',2400,'0.0','float3(cos(%s) * %s, sin(%s) * %s, %s) * User.Scale'%(th,vr,th,vr,vz),
           'float3(cos(%s), sin(%s), 0.0) * 12.0 * User.Scale'%(th,th),'3.0','6.0','1.4 + 0.6 * %s'%h('9.13'),'float2(0.7, 1.6)')
    out['nappe']=comp()
    if out['nappe']['err']: return out
    # Gerbe : fines gouttes rapides, plus a plat
    vr2='(User.SplashVr * (1.0 + 0.6 * %s))'%h('2.31')
    vz2='(User.SplashVz * (0.35 + 0.45 * %s))'%h('4.57')
    goutte('Gerbe',800,'0.0','float3(cos(%s) * %s, sin(%s) * %s, %s) * User.Scale'%(th,vr2,th,vr2,vz2),
           'float3(0.0, 0.0, 2.0)','1.5','3.0','1.0 + 0.5 * %s'%h('9.13'),'float2(0.6, 2.2)')
    # Jet central (Worthington), un peu apres l'impact
    vr3='(40.0 * %s)'%h('2.31')
    vz3='(User.SplashVz * (0.9 + 0.45 * %s))'%h('4.57')
    goutte('Jet',500,'0.22 * sqrt(User.Scale)','float3(cos(%s) * %s, sin(%s) * %s, %s) * User.Scale'%(th,vr3,th,vr3,vz3),
           'float3(cos(%s), sin(%s), 0.0) * 6.0 * %s * User.Scale'%(th,th,k),'4.0','8.0','1.3 + 0.4 * %s'%h('9.13'),'float2(0.8, 1.5)')
    out['fin']=comp()
    if not out['fin']['err']: out['saved']=call(A+'save_assets', {'asset_paths':[T]})
    out['ems']=ems()
    return out
