# Script execute_tool_script (2026-12-04, brief 3/3 du slash unique) : particules, brume, lumière dans NS_C_FireSlash_Single.
# Un émetteur par exécution : FX = 'Petals', puis 'Embers', 'Smoke', 'Haze'. Chaque exécution ajoute l'émetteur, refresh, compile, enregistre.
# Repère : P(u, r) = 250·r·(cos θ, sin θ, 0) avec θ = −55° − 285°·u. Le brief donnait (cos θ, −sin θ) ; la capture de dessus
# (queue en +X, −Y) et le fichier OBJ (queue à (78,9 ; −112,6)) montrent que le rendu d'ArcBody (import miroir + échelle Y = −1)
# suit les coordonnées du fichier, donc le signe de sin θ est +. Tangente vers l'arrière = (−sin θ, cos θ, 0).
# Temps : TP = âge × 0,6 / User.LifeTime (temps du proto). Tous les particules naissent à 0 (burst) et restent invisibles avant t0.
# Aléa : uniquement User.Seed (+ décalage par émetteur) et Particles.UniqueID.
import json, time
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,V2,V3,V4,POS='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/CoreUObject.Vector2f','/Script/CoreUObject.Vector3f','/Script/CoreUObject.Vector4f','/Script/Niagara.NiagaraPosition'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
F='/Game/VFXCreator/Test/Slash_Unique'
T=F+'/NS_C_FireSlash_Single'
LOOP='/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions'
TPL='/Niagara/DefaultAssets/Templates/Emitters/OmnidirectionalBurst.OmnidirectionalBurst'
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary',{'system':sr(T)})['emitters']]
def hl(e,sc,m,i,x): call(S+'SetStackInputData',{'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
def val(e,sc,m,i,t,v): call(S+'SetStackInputData',{'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':t},'value':v}})
DEF={V2:{'x':0.0,'y':0.0},FL:{'value':0.0},V3:{'x':0.0,'y':0.0,'z':0.0},V4:{'x':0.0,'y':0.0,'z':0.0,'w':0.0},POS:{'x':0.0,'y':0.0,'z':0.0},LC:{'r':1.0,'g':1.0,'b':1.0,'a':1.0}}
def setp(e,sc,entries,after=''):
    r=call(S+'AddSetParametersModule',{'moduleLocationRef':ref(e,sc,after),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    for n,t,x in entries: hl(e,sc,r['moduleName'],n,x)
    return r['moduleName']
OFF={'Petals':10,'Embers':20,'Smoke':30,'Haze':40}
def R(e,k): return '(frac(sin(((float)User.Seed + %d.0 + 1.0) * %s + Particles.UniqueID * 7.31) * 43758.5453))'%(OFF[e],k)
K=['12.9898','78.233','37.719','93.989','19.191','63.726','45.164','27.891','81.457','55.373','33.071','71.933','16.661']
def r(e,i): return R(e,K[i])
TP='(Particles.Age * 0.6 / User.LifeTime)'
SC='User.Scale'
def th(u): return '(-0.9599311 - 4.9741884 * (%s))'%u
def P(u,rr,z): t=th(u); return '(float3(cos(%s), sin(%s), 0.0) * 250.0 * %s * (%s) + float3(0.0, 0.0, %s * %s))'%(t,t,SC,rr,z,SC)
def RAD(u): t=th(u); return 'float3(cos(%s), sin(%s), 0.0)'%(t,t)
def TB(u): t=th(u); return 'float3(-sin(%s), cos(%s), 0.0)'%(t,t)
def ss(a,b,x): s='saturate(((%s) - %s) / %s)'%(x,a,b-a); return '(%s * %s * (3.0 - 2.0 * %s))'%(s,s,s)
A_='saturate((%s - Particles.T0) / Particles.Vie)'%TP
ON='step(Particles.T0, %s)'%TP
def base(e,count,mat,rend,sort):
    call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':TPL},'emitterName':e})
    call(S+'SetStackInputData',{'stackInputRef':ref(e,EU,'EmitterState',['Loop Behavior']),'inputData':{'struct':{'refPath':X+'Enum'},'value':{'enum':{'refPath':LOOP},'enumName':'ENiagara_EmitterStateOptions::NewEnumerator1','displayName':'Once'}}})
    hl(e,EU,'EmitterState','Loop Duration','1.0')
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Count',str(count))
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time','0.0')
    call(S+'SetEmitterData',{'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'bRequiresPersistentIDs':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-600,'y':-600,'z':-50},'max':{'x':600,'y':600,'z':450},'isValid':True}})}})
    for sc,m in ((SP,'ShapeLocation'),(SP,'AddVelocity'),(UP,'GravityForce'),(UP,'Drag'),(UP,'ScaleColor'),(UP,'ScaleSpriteSize')):
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,sc,m),'bEnabled':False})
    val(e,SP,'InitializeParticle','Sprite Rotation Angle Max',FL,{'value':0.0})
    p={'Material':sr(mat),'SortOrderHint':sort}; p.update(rend or {})
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
def life(t0,vie): return '((%s) + (%s)) * User.LifeTime / 0.6'%(t0,vie)
def petals():
    e='Petals'; u='pow(%s, 1.6) * 0.95'%r(e,0); t0='(0.27 + 0.07 * %s + 0.10 * %s)'%(u,r(e,1)); vie='(0.16 + 0.14 * %s)'%r(e,2)
    r0='(0.95 + 0.25 * %s)'%r(e,3)
    dsp='250.0 * %s * ((0.15 + 0.30 * %s) * %s + (0.10 + 0.40 * %s) * float3(0.0, 0.0, 1.0) + (0.5 * %s) * %s)'%(SC,r(e,4),RAD(u),r(e,5),r(e,6),TB(u))
    base(e,16,F+'/M_VFXC_SlashPetal',None,8)
    setp(e,SP,[('Particles.T0',FL,t0),('Particles.Vie',FL,vie),('Particles.Lifetime',FL,life(t0,vie)),
               ('Particles.Idx',FL,'floor(%s * 3.0) + 3.0 * step(%s, 0.3)'%(r(e,7),r(e,8))),
               ('Particles.Sz',FL,'500.0 * %s * (0.035 + 0.04 * %s)'%(SC,r(e,9))),
               ('Particles.Rot0',FL,'%s * 360.0'%r(e,10)),('Particles.Spin',FL,'(%s * 2.0 - 1.0) * 9.0 * 57.29578'%r(e,11)),
               ('Particles.P0',V3,P(u,r0,'5.0')),('Particles.Dsp',V3,dsp),
               ('Particles.Position',POS,P(u,r0,'5.0')),('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)')])
    VS='(Particles.Vie * User.LifeTime / 0.6)'
    EA='((1.0 - exp(-2.0 * %s * %s)) / (1.0 - exp(-2.0 * %s)))'%(A_,VS,VS)
    setp(e,UP,[('Particles.Position',POS,'Particles.P0 + Particles.Dsp * %s'%EA),
               ('Particles.SpriteSize',V2,'float2(1.0, 1.0) * Particles.Sz * %s * (1.0 - saturate((%s - 0.6667) / 0.3333))'%(ON,A_)),
               ('Particles.SpriteRotation',FL,'Particles.Rot0 + Particles.Spin * max(%s - Particles.T0, 0.0) * User.LifeTime / 0.6'%TP),
               ('Particles.DynamicMaterialParameter',V4,'float4(Particles.Idx, 0.0, 0.0, 0.0)'),
               ('Particles.Color',LC,'float4(1.0, 1.0, 1.0, 1.0)')],'SolveForcesAndVelocity')
def embers():
    e='Embers'; u=r(e,0); t0='(0.12 + 0.30 * %s)'%r(e,1); vie='(0.10 + 0.12 * %s)'%r(e,2); r0='(0.70 + 0.45 * %s)'%r(e,3)
    dsp='250.0 * %s * ((0.3 + 0.7 * %s) * %s + (-0.1 + 0.7 * %s) * float3(0.0, 0.0, 1.0))'%(SC,r(e,4),RAD(u),r(e,5))
    base(e,18,F+'/M_VFXC_SlashEmber',{'Alignment':'VelocityAligned'},9)
    setp(e,SP,[('Particles.T0',FL,t0),('Particles.Vie',FL,vie),('Particles.Lifetime',FL,life(t0,vie)),
               ('Particles.P0',V3,P(u,r0,'5.0')),('Particles.Dsp',V3,dsp),
               ('Particles.Position',POS,P(u,r0,'5.0')),('Particles.Velocity',V3,'%s / (%s * User.LifeTime / 0.6)'%(dsp,vie))])
    setp(e,UP,[('Particles.Position',POS,'Particles.P0 + Particles.Dsp * %s'%A_),
               ('Particles.Velocity',V3,'Particles.Dsp / (Particles.Vie * User.LifeTime / 0.6) + float3(0.0, 0.0, 0.01)'),
               ('Particles.SpriteSize',V2,'float2(5.0, 20.0) * %s * %s * (1.0 - %s)'%(SC,ON,A_)),
               ('Particles.Color',LC,'float4(1.0, 1.0, 1.0, 1.0)')],'SolveForcesAndVelocity')
def smoke():
    e='Smoke'; u='(0.02 + 0.26 * %s)'%r(e,0); t0='(0.31 + 0.08 * %s)'%r(e,1); vie='(0.22 + 0.08 * %s)'%r(e,2); r0='(0.85 + 0.20 * %s)'%r(e,3)
    base(e,5,F+'/MI_SlashSmoke',{'SubImageSize':{'x':8,'y':8},'bSubImageBlend':True},3)
    setp(e,SP,[('Particles.T0',FL,t0),('Particles.Vie',FL,vie),('Particles.Lifetime',FL,life(t0,vie)),
               ('Particles.P0',V3,P(u,r0,'20.0')),('Particles.Dsp',V3,'float3(0.0, 0.0, 250.0 * %s * (0.3 + 0.3 * %s))'%(SC,r(e,4))),
               ('Particles.Sz',FL,'500.0 * %s * (0.10 + 0.06 * %s)'%(SC,r(e,5))),
               ('Particles.Position',POS,P(u,r0,'20.0')),('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)'),
               ('Particles.SpriteRotation',FL,'%s * 360.0'%r(e,6))])
    setp(e,UP,[('Particles.Position',POS,'Particles.P0 + Particles.Dsp * %s'%A_),
               ('Particles.SpriteSize',V2,'float2(1.0, 1.0) * Particles.Sz * (1.0 + 0.6 * %s) * %s'%(A_,ON)),
               ('Particles.Color',LC,'float4(46.0 / 255.0, 12.0 / 255.0, 10.0 / 255.0, 0.7 * %s * saturate(%s / 0.2) * saturate((1.0 - %s) / 0.4))'%(ON,A_,A_))],'SolveForcesAndVelocity')
    call(S+'AddModule',{'moduleLocationRef':ref(e,UP,'SolveForcesAndVelocity'),'moduleAsset':{'refPath':'/Niagara/Modules/Update/SubUV/SubUVAnimation.SubUVAnimation'}})
    val(e,UP,'SubUVAnimation','Number Of Frames',FL,{'value':64.0})
    hl(e,UP,'SubUVAnimation','SubUV Lookup Index','%s * 0.999'%A_)
HAZE_K='200000.0'   # échelle de la lumière, réglée au contrôle (essais 20, 2000, 1e5 puis 2e5 retenu)
def haze():
    e='Haze'
    base(e,1,F+'/M_VFXC_SlashHaze',None,2)
    pres='(step(0.02, %s) * (1.0 - %s))'%(TP,ss(0.35,0.5,TP))
    heat='(0.30 * %s * (1.0 - %s))'%(ss(0.03,0.09,TP),ss(0.13,0.21,TP))
    setp(e,SP,[('Particles.Lifetime',FL,'0.52 * User.LifeTime / 0.6'),('Particles.Position',POS,P('0.45','1.0','87.0')),
               ('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)'),('Particles.SpriteRotation',FL,'0.0')])
    setp(e,UP,[('Particles.SpriteSize',V2,'float2(275.0, 200.0) * %s'%SC),
               ('Particles.DynamicMaterialParameter',V4,'float4(%s * (0.5 + %s), 0.0, 0.0, 0.0)'%(pres,heat)),
               ('Particles.LightRadius',FL,'500.0 * %s'%SC),
               ('Particles.Color',LC,'float4(float3(1.0, 0.2674, 0.0415) * %s * %s * (0.35 + 1.2 * %s), 1.0)'%(HAZE_K,pres,heat))],'SolveForcesAndVelocity')
    call(S+'AddRenderer',{'newRendererLocation':ref(e),'rendererClass':{'refPath':'/Script/Niagara.NiagaraLightRendererProperties'}})
def comp():
    time.sleep(0.5)
    for _ in range(100):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:400] for x in cs['scripts'] if x['errorSummary']][:3]}
def refresh():
    for e in ems():
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,EU,'SpawnBurst_Instantaneous'),'bEnabled':False}); comp()
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,EU,'SpawnBurst_Instantaneous'),'bEnabled':True}); comp()
FX='Petals'
def run():
    o={}
    try:
        if FX not in ems(): {'Petals':petals,'Embers':embers,'Smoke':smoke,'Haze':haze}[FX]()
        o['c0']=comp()
        refresh()
    except Exception as ex: o['ex']=str(ex)[:900]
    o['c']=comp(); o['ems']=ems()
    if not o['c']['err'] and 'ex' not in o: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
