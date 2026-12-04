# Script execute_tool_script (2026-12-03, exercice 01) : couches d'appoint de NS_C_WaterWave, textures de la bibliotheque.
#  Embruns  : T_Splash_C_6x6 (jet lateral) sur la crete, a ~0,51 x LifeTime
#  Bruine   : 40 gouttelettes (T_Foam_A_8x8, image fixe aleatoire), gravite
#  Impact   : T_Splash_A_6x6 agrandi (250-420 cm), pied au sol, a ~0,72 x LifeTime
#  EcumeSol : T_Foam_C_8x8 (anneau qui s'elargit), a plat au sol
# Materiau : M_VFXC_FlipbookTranslucide (SubUV + Particle Color), une MI par texture.
import json, time
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
MI='editor_toolset.toolsets.material_instance.MaterialInstanceTools.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,V3,V2,POS='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/CoreUObject.Vector3f','/Script/CoreUObject.Vector2f','/Script/Niagara.NiagaraPosition'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
T='/Game/VFXCreator/Test/Exercice_01/NS_C_WaterWave'
LOOP='/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
BIB='/Game/VFXCreator/Textures/Bibliotheque/Water/'
MAT='/Game/VFXCreator/Materials/'
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary',{'system':sr(T)})['emitters']]
def hl(e,sc,m,i,x): call(S+'SetStackInputData',{'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
def val(e,sc,m,i,t,v): call(S+'SetStackInputData',{'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':t},'value':v}})
DEF={V2:{'x':0.0,'y':0.0},FL:{'value':0.0},V3:{'x':0.0,'y':0.0,'z':0.0},POS:{'x':0.0,'y':0.0,'z':0.0},LC:{'r':1.0,'g':1.0,'b':1.0,'a':1.0}}
def setp(e,sc,entries,after=''):
    r=call(S+'AddSetParametersModule',{'moduleLocationRef':ref(e,sc,after),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    for n,t,x in entries: hl(e,sc,r['moduleName'],n,x)
def h(a): return '(frac(sin((Particles.UniqueID * 1.0 + 1.0) * %s) * 43758.5453))'%a
def mi(name,tex):
    p=MAT+name
    if not call(A+'exists',{'path':p}):
        call(MI+'create',{'folder_path':MAT[:-1],'asset_name':name,'parent':sr(MAT+'M_VFXC_FlipbookTranslucide')})
    call(MI+'set_texture_parameter',{'instance':sr(p),'name':'Texture','value':sr(BIB+tex)})
    call(A+'save_assets',{'asset_paths':[p]})
    return p
NA='saturate(Particles.NormalizedAge)'
def fade(a,b): return '(1.0 - saturate((%s - %s) / %s))'%(NA,a,b-a)
YS='((%s - 0.5) * 0.9 * User.Width * User.Scale)'%h(1.71)
def layer(e,mat,count,t0,life,pos,vel,size,col,grid,frames,lookup=None,grav=True,rend_extra=None,spawn_extra=None):
    call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':TPL+'OmnidirectionalBurst.OmnidirectionalBurst'},'emitterName':e})
    call(S+'SetStackInputData',{'stackInputRef':ref(e,EU,'EmitterState',['Loop Behavior']),'inputData':{'struct':{'refPath':X+'Enum'},'value':{'enum':{'refPath':LOOP},'enumName':'ENiagara_EmitterStateOptions::NewEnumerator1','displayName':'Once'}}})
    hl(e,EU,'EmitterState','Loop Duration','User.LifeTime * 1.3')
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Count',str(count))
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time',t0)
    dis=['ShapeLocation','AddVelocity','ScaleColor','ScaleSpriteSize']+([] if grav else ['GravityForce','Drag'])
    for m in dis:
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,SP if m in ('ShapeLocation','AddVelocity') else UP,m),'bEnabled':False})
    hl(e,SP,'InitializeParticle','Lifetime Min',life[0]); hl(e,SP,'InitializeParticle','Lifetime Max',life[1])
    val(e,SP,'InitializeParticle','Sprite Rotation Angle Max',FL,{'value':0.0})
    setp(e,SP,[('Particles.Position',POS,pos),('Particles.Velocity',V3,vel)]+(spawn_extra or []))
    setp(e,UP,[('Particles.SpriteSize',V2,size),('Particles.Color',LC,col)],'SolveForcesAndVelocity')
    call(S+'AddModule',{'moduleLocationRef':ref(e,UP,'SolveForcesAndVelocity'),'moduleAsset':{'refPath':'/Niagara/Modules/Update/SubUV/SubUVAnimation.SubUVAnimation'}})
    val(e,UP,'SubUVAnimation','Number Of Frames',FL,{'value':float(frames)})
    hl(e,UP,'SubUVAnimation','SubUV Lookup Index',lookup or '%s * 0.999'%NA)
    p={'Material':sr(mat),'SubImageSize':{'x':grid,'y':grid},'bSubImageBlend':True,'SortOrderHint':5}
    p.update(rend_extra or {})
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
    call(S+'SetEmitterData',{'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-1500,'y':-1000,'z':-100},'max':{'x':1800,'y':1000,'z':1400},'isValid':True}})}})
WHITE='lerp(User.Color.rgb, float3(1.0, 1.0, 1.0), 0.8) * User.Intensity'
CX='((0.3 * User.Travel + 0.9 * User.Height) * User.Scale)'
def run():
    o={}
    mSC=mi('MI_WaveSplashC','T_Splash_C_6x6'); mSA=mi('MI_WaveSplashA','T_Splash_A_6x6')
    mFC=mi('MI_WaveFoamC','T_Foam_C_8x8'); mFA=mi('MI_WaveFoamA','T_Foam_A_8x8')
    have=ems()
    if 'Embruns' not in have:
        layer('Embruns',mSC,14,'User.LifeTime * 0.51',('0.7','1.0'),
              'float3((0.05 * User.Travel + 0.7 * User.Height) * User.Scale, %s, 0.95 * User.Height * User.Scale)'%YS,
              'float3(200.0 + 150.0 * %s, 0.0, 120.0 + 120.0 * %s) * User.Scale'%(h(2.3),h(3.1)),
              'float2(1.0, 1.0) * User.Scale * lerp(180.0, 300.0, %s) * (0.7 + 0.5 * %s)'%(h(4.7),NA),
              'float4(%s, 0.9 * %s)'%(WHITE,fade(0.6,1.0)),6,36)
    if 'Bruine' not in have:
        layer('Bruine',mFA,40,'User.LifeTime * 0.55',('0.9','1.5'),
              'float3((0.05 * User.Travel + 0.75 * User.Height) * User.Scale, %s, 0.9 * User.Height * User.Scale)'%YS,
              'float3(150.0 + 300.0 * %s, 80.0 * (%s - 0.5), 100.0 + 250.0 * %s) * User.Scale'%(h(2.3),h(5.5),h(3.1)),
              'float2(1.0, 1.0) * User.Scale * lerp(14.0, 40.0, %s)'%h(4.7),
              'float4(%s, 0.75 * %s)'%(WHITE,fade(0.5,1.0)),8,64,lookup='%s * 0.999'%h(9.1))
    if 'Impact' not in have:
        layer('Impact',mSA,8,'User.LifeTime * 0.72',('0.8','1.0'),
              'float3(%s + 60.0 * %s, %s, 0.0)'%(CX,h(6.2),YS),
              'float3(0.0, 0.0, 0.0)',
              'float2(1.0, 1.0) * User.Scale * lerp(250.0, 420.0, %s)'%h(4.7),
              'float4(%s, 0.95 * %s)'%(WHITE,fade(0.75,1.0)),6,36,grav=False,
              rend_extra={'PivotInUVSpace':{'x':0.5,'y':1.0}})
    if 'EcumeSol' not in have:
        layer('EcumeSol',mFC,6,'User.LifeTime * 0.74',('1.4','1.8'),
              'float3(%s + 80.0 * %s, %s, 4.0)'%(CX,h(6.2),YS),
              'float3(40.0, 0.0, 0.0) * User.Scale',
              'float2(1.0, 1.0) * User.Scale * lerp(320.0, 520.0, %s)'%h(4.7),
              'float4(%s, 0.85 * %s)'%(WHITE,fade(0.7,1.0)),8,64,grav=False,
              rend_extra={'FacingMode':'CustomFacingVector','Alignment':'CustomAlignment'},
              spawn_extra=[('Particles.SpriteFacing',V3,'float3(0.0, 0.0, 1.0)'),('Particles.SpriteAlignment',V3,'float3(1.0, 0.0, 0.0)')])
    for _ in range(50):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    o['err']=cs['bHasErrors']; o['msg']=[x['errorSummary'][:300] for x in cs['scripts'] if x['errorSummary']][:3]
    o['ems']=ems()
    if not o['err']: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
