# Script pour execute_tool_script : eau procedurale v4 (piste A). Copie de NS_T_Water_v3 sans couronne,
# + membrane (rubans), gouttelettes, rides, flaque. Les formules sont decoupees en modules SetParameters
# successifs (attributs intermediaires Particles.Src*, V0, P0, PT, VT, TL).
import json
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
FL,I32,BO,V3,LC,POS='/Script/Niagara.NiagaraFloat','/Script/Niagara.NiagaraInt32','/Script/Niagara.NiagaraBool','/Script/CoreUObject.Vector3f','/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraPosition'
T='/Game/VFXCreator/Templates/Flux/NS_T_Water_v4'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
SCR={'emitterSpawnScript':'EmitterSpawnScript','emitterUpdateScript':'EmitterUpdateScript','particleSpawnScript':'ParticleSpawnScript','particleUpdateScript':'ParticleUpdateScript'}
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
AGE='saturate(Particles.NormalizedAge)'
G='(980.0 * User.Scale)'
N,NP,NS=24,25,48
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
def addmod(e,sc,path,after=''):
    n=path.split('/')[-1]
    call(S+'AddModule', {'moduleLocationRef':ref(e,sc,after),'moduleAsset':{'refPath':path+'.'+n}})
DEF={FL:{'value':0.0},I32:{'value':0},V3:{'x':0.0,'y':0.0,'z':0.0},POS:{'x':0.0,'y':0.0,'z':0.0}}
def setp(e,sc,entries):
    r=call(S+'AddSetParametersModule', {'moduleLocationRef':ref(e,sc,''),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    mn=r['moduleName']
    for n,t,x in entries: hl(e,mn,n,x,sc)
    return mn
def h(key,a): return 'frac(sin((%s + 1.0) * %s) * 43758.5453)'%(key,a)
def chain_source(e, uexpr, closing, kfix=0):
    if closing:
        setp(e,SP,[('Particles.SrcI',FL,'fmod(%s, %d.0)'%(uexpr,NP)),('Particles.SrcK',FL,'%d.0'%kfix)])
        setp(e,SP,[('Particles.SrcKey',FL,'fmod(Particles.SrcI, %d.0) + Particles.SrcK * %d.0'%(N,N)),('Particles.SrcTh',FL,'6.2832 * Particles.SrcI / %d.0'%N)])
    else:
        setp(e,SP,[('Particles.SrcKey',FL,'fmod(%s, %d.0)'%(uexpr,NS))])
        setp(e,SP,[('Particles.SrcK',FL,'floor(Particles.SrcKey / %d.0)'%N),('Particles.SrcTh',FL,'6.2832 * fmod(Particles.SrcKey, %d.0) / %d.0'%(N,N))])
    vr='(User.SplashVr * (1.1 - 0.2 * Particles.SrcK) * (0.9 + 0.2 * %s))'%h('Particles.SrcKey','12.9898')
    vz='(User.SplashVz * (0.75 + 0.25 * Particles.SrcK) * (0.9 + 0.2 * %s))'%h('Particles.SrcKey','78.233')
    setp(e,SP,[('Particles.SrcVr',FL,vr),('Particles.SrcVz',FL,vz)])
    setp(e,SP,[('Particles.V0',V3,'float3(cos(Particles.SrcTh) * Particles.SrcVr, sin(Particles.SrcTh) * Particles.SrcVr, Particles.SrcVz) * User.Scale'),
               ('Particles.P0',V3,'float3(cos(Particles.SrcTh), sin(Particles.SrcTh), 0.0) * 15.0 * User.Scale')])
def chain_tear(e):
    setp(e,SP,[('Particles.PT',V3,'Particles.P0 + Particles.V0 * User.TearTime + float3(0.0, 0.0, -0.5 * %s * User.TearTime * User.TearTime)'%G),
               ('Particles.VT',V3,'Particles.V0 + float3(0.0, 0.0, -%s * User.TearTime)'%G)])
    setp(e,SP,[('Particles.TL',FL,'max((Particles.VT.z + sqrt(max(Particles.VT.z * Particles.VT.z + 2.0 * %s * max(Particles.PT.z, 0.0), 0.0))) / %s, 0.05)'%(G,G))])
def flat(e):
    addmod(e,UP,'/Niagara/Modules/Update/Renderers/Sprite/SpriteFacingAndAlignment')
    val(e,'SpriteFacingAndAlignment','WriteFacing',BO,{'value':-1}); val(e,'SpriteFacingAndAlignment','Sprite Facing',V3,{'x':0.0,'y':0.0,'z':1.0})
    val(e,'SpriteFacingAndAlignment','WriteAlignment',BO,{'value':-1}); val(e,'SpriteFacingAndAlignment','Sprite Alignment',V3,{'x':1.0,'y':0.0,'z':0.0})
def omni(e, n, t0):
    call(S+'AddEmitter', {'system':sr(T),'templateEmitter':{'refPath':TPL+'OmnidirectionalBurst.OmnidirectionalBurst'},'emitterName':e})
    val(e,'SpawnBurst_Instantaneous','Spawn Count',I32,{'value':n}); hl(e,'SpawnBurst_Instantaneous','Spawn Time',t0)
    hl(e,'EmitterState','Loop Duration','3.0 * User.LifeTime')
    for m,sc in (('ShapeLocation',SP),('AddVelocity',SP),('Drag',UP)):
        call(S+'SetModuleEnabled', {'moduleRef':ref(e,sc,m),'bEnabled':False})
def bounds(e,local=True): call(S+'SetEmitterData', {'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':local,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-900,'y':-900,'z':-100},'max':{'x':900,'y':900,'z':900},'isValid':True}})}})
def comp():
    for i in range(10):
        cs=call(S+'GetSystemCompileState', {'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
    iss=call(S+'GetStackIssues', {'system':sr(T)})
    return {'err':cs['bHasErrors'],'n':[iss['numErrors'],iss['numWarnings']],'msg':[x['errorSummary'][:300] for x in cs['scripts'] if x['errorSummary']][:3],
            'w':[i['location']['emitterName']+'/'+i['location']['moduleName']+': '+i['shortDescription'] for i in iss['issues'] if i['severity'] in ('Warning','Error')][:5]}
def run():
    out={}
    if not call(A+'exists', {'path':T}): call(A+'duplicate', {'path':'/Game/VFXCreator/Templates/Flux/NS_T_Water_v3','new_path':T})
    for e in ('ProbeO','ProbeR','Couronne','CouronneNette','Gouttes','Membrane','Membrane0','Membrane1','Gouttelettes','Rides','Flaque'):
        if e in ems(): call(S+'RemoveEmitter', {'emitterToRemove':ref(e)})
    def uv(n,d,t,v): return {'name':n,'description':d,'type':{'classStructOrEnum':{'refPath':t}},'defaultValue':{'struct':{'refPath':t},'value':v}}
    call(S+'AddUserVariables', {'system':sr(T),'variablesToAdd':[uv('User.SplashVr','Vitesse radiale de la nappe (cm/s)',FL,{'value':260.0}),uv('User.SplashVz','Vitesse verticale de la nappe (cm/s)',FL,{'value':430.0}),uv('User.TearTime','Instant de la dechirure (s)',FL,{'value':0.3}),uv('User.LifeTime','Duree de reference (s)',FL,{'value':1.0})]})
    # --- Membrane : rubans en anneaux
    # Membrane : gabarit Omni (le gabarit LocationBasedRibbon ne faisait naitre aucune particule) + rendu ruban
    for k in (0,1):
        e='Membrane%d'%k
        omni(e,NP,'0.0')
        call(S+'SetModuleEnabled', {'moduleRef':ref(e,UP,'ScaleSpriteSize'),'bEnabled':False})
        hl(e,'InitializeParticle','Color','float4(User.Color.rgb * 2.2 + 0.15, 1.0)')  # retouche 2026-12-03 : membrane plus lisible
        chain_source(e,'(Particles.UniqueID * 1.0)',True,k)
        setp(e,SP,[('Particles.Position',POS,'Particles.P0'),('Particles.Velocity',V3,'Particles.V0'),('Particles.RibbonLinkOrder',FL,'Particles.SrcI'),
                   ('Particles.RibbonFacing',V3,'normalize(float3(cos(Particles.SrcTh), sin(Particles.SrcTh), 0.35))'),
                   ('Particles.RibbonWidth',FL,'26.0 * User.Scale'),('Particles.Lifetime',FL,'User.TearTime + 0.06')])
        setp(e,UP,[('Particles.RibbonWidth',FL,'(26.0 + 70.0 * saturate(Particles.NormalizedAge)) * User.Scale')])
        hl(e,'GravityForce','Gravity','float3(0.0, 0.0, -%s)'%G)
        hl(e,'ScaleColor','Scale Alpha','saturate(%s * 8.0) * (1.0 - pow(%s, 3.0))'%(AGE,AGE))
        call(S+'RemoveRenderer', {'rendererToRemove':ref(e,ri=0)})
        call(S+'AddRenderer', {'newRendererLocation':ref(e),'rendererClass':{'refPath':'/Script/Niagara.NiagaraRibbonRendererProperties'}})
        call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr('/Game/VFXCreator/Materials/MI_Water_Flux'),'FacingMode':'Custom','SortOrderHint':3})}})
        bounds(e)
    out['membrane']=comp()
    if out['membrane']['err']: return out
    # --- Gouttelettes nees a la dechirure
    e='Gouttelettes'; omni(e,NS,'User.TearTime')
    hl(e,'InitializeParticle','Color','float4(lerp(float3(1.8, 1.9, 2.0), User.Color.rgb * 1.8, 0.4), 1.0)')
    hl(e,'InitializeParticle','Uniform Sprite Size Min','8.0 * User.Scale'); hl(e,'InitializeParticle','Uniform Sprite Size Max','14.0 * User.Scale')
    chain_source(e,'(Particles.UniqueID * 1.0)',False); chain_tear(e)
    setp(e,SP,[('Particles.Position',POS,'Particles.PT'),('Particles.Velocity',V3,'Particles.VT + (float3(%s, %s, %s) - 0.5) * 50.0 * User.Scale'%(h('Particles.SrcKey','3.1'),h('Particles.SrcKey','5.7'),h('Particles.SrcKey','9.3'))),('Particles.Lifetime',FL,'Particles.TL + 0.03')])
    hl(e,'GravityForce','Gravity','float3(0.0, 0.0, -%s)'%G)
    hl(e,'ScaleSpriteSize','Scale Factor','float2(0.55, 2.2)')
    hl(e,'ScaleColor','Scale Alpha','1.0')
    call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr('/Game/VFXCreator/Materials/V2/MI_V2_WaterDrop_Flux'),'Alignment':'VelocityAligned','SortOrderHint':4})}})
    bounds(e)
    out['gouttes']=comp()
    if out['gouttes']['err']: return out
    # --- Rides aux points d'impact calcules
    e='Rides'; omni(e,N,'User.TearTime')
    hl(e,'InitializeParticle','Color','float4(User.Color.rgb * 1.2, 0.8)')
    hl(e,'InitializeParticle','Uniform Sprite Size Min','30.0 * User.Scale'); hl(e,'InitializeParticle','Uniform Sprite Size Max','45.0 * User.Scale')
    chain_source(e,'(Particles.UniqueID * 2.0)',False); chain_tear(e)
    setp(e,SP,[('Particles.Position',POS,'float3(Particles.PT.x + Particles.VT.x * Particles.TL, Particles.PT.y + Particles.VT.y * Particles.TL, 2.0)'),('Particles.Lifetime',FL,'Particles.TL + 0.6')])
    call(S+'SetModuleEnabled', {'moduleRef':ref(e,UP,'GravityForce'),'bEnabled':False})
    land='(Particles.Age - (Particles.Lifetime - 0.6))'
    hl(e,'ScaleSpriteSize','Scale Factor','float2(1.0, 1.0) * (0.3 + 1.4 * saturate(%s / 0.6))'%land)
    hl(e,'ScaleColor','Scale Alpha','saturate(%s * 30.0) * (1.0 - saturate(%s / 0.6))'%(land,land))
    flat(e)
    call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr('/Game/VFXCreator/Materials/V2/MI_V2_HealRing_Flux'),'FacingMode':'CustomFacingVector','Alignment':'CustomAlignment','SortOrderHint':1})}})
    bounds(e)
    out['rides']=comp()
    if out['rides']['err']: return out
    # --- Flaque
    m='/Game/VFXCreator/Materials/MI_GroundMark_Mist'
    e='Flaque'; omni(e,1,'0.35')
    call(S+'SetModuleEnabled', {'moduleRef':ref(e,UP,'GravityForce'),'bEnabled':False})
    hl(e,'InitializeParticle','Lifetime Min','2.8'); hl(e,'InitializeParticle','Lifetime Max','2.8')
    hl(e,'InitializeParticle','Color','float4(User.Color.rgb * 1.5 + 0.1, 0.9)')
    hl(e,'InitializeParticle','Uniform Sprite Size Min','User.SplashVr * 1.1 * User.Scale'); hl(e,'InitializeParticle','Uniform Sprite Size Max','User.SplashVr * 1.1 * User.Scale')
    # Repere local : l'offset doublait la position ; Lifetime Min/Max ignores par le gabarit Omni -> SetParameters explicite
    setp(e,SP,[('Particles.Position',POS,'float3(0.0, 0.0, 1.5)'),('Particles.Lifetime',FL,'2.8')])
    hl(e,'ScaleSpriteSize','Scale Factor','float2(1.0, 1.0) * (0.3 + 0.7 * saturate(Particles.Age * 2.5))')
    hl(e,'ScaleColor','Scale Alpha','saturate(Particles.Age * 6.0) * (1.0 - pow(%s, 1.5))'%AGE)
    flat(e)
    call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr(m),'FacingMode':'CustomFacingVector','Alignment':'CustomAlignment','SortOrderHint':0})}})
    bounds(e)
    for e2 in ems(): hl(e2,'EmitterState','Loop Duration','3.0 * User.LifeTime',EU)
    # Bruine (v3) : retardee et plus discrete pour ne pas masquer la membrane
    hl('Bruine','SpawnBurst_Instantaneous','Spawn Time','User.TearTime * 0.8',EU)
    hl('Bruine','ScaleColor','Scale Alpha','0.35 * (1.0 - Particles.NormalizedAge)')
    out['flaque']=comp()
    if not out['flaque']['err'] and out['flaque']['n'][0]==0: out['saved']=call(A+'save_assets', {'asset_paths':[T]})
    out['ems']=ems()
    return out
