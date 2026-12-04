# Script execute_tool_script (2026-12-03, exercice 01) : NS_C_PoisonSkull.
# Etape = valeur de ETAPE (le script est colle tel quel, avec la bonne valeur).
#  1 : systeme, User Parameters, emetteur Crane (flipbook 8x8 de la sim Stable Fluids, MI_PoisonSkull_Fluide)
#  2 : Flash, Anneau, Gouttes, FumeeVerte, FumeeNoire
# Effet en un coup (Loop Behavior = Once). Temps exprimes en fractions de User.LifeTime (3 s par defaut).
import json, time
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,I32,V3,V2,POS='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/Niagara.NiagaraInt32','/Script/CoreUObject.Vector3f','/Script/CoreUObject.Vector2f','/Script/Niagara.NiagaraPosition'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
T='/Game/VFXCreator/Test/Exercice_01/NS_C_PoisonSkull'
LOOP='/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
ETAPE=1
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
def comp():
    for _ in range(25):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:300] for x in cs['scripts'] if x['errorSummary']][:3]}
def burst(e,count,t0,disable=('ShapeLocation','AddVelocity','Drag','GravityForce','ScaleColor','ScaleSpriteSize'),tpl='OmnidirectionalBurst'):
    call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':TPL+tpl+'.'+tpl},'emitterName':e})
    call(S+'SetStackInputData',{'stackInputRef':ref(e,EU,'EmitterState',['Loop Behavior']),'inputData':{'struct':{'refPath':X+'Enum'},'value':{'enum':{'refPath':LOOP},'enumName':'ENiagara_EmitterStateOptions::NewEnumerator1','displayName':'Once'}}})
    hl(e,EU,'EmitterState','Loop Duration','User.LifeTime * 1.3')
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Count',count)
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time',t0)
    for m in disable:
        sc=SP if m in ('ShapeLocation','AddVelocity') else UP
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,sc,m),'bEnabled':False})
def rend(e,mat,extra=None):
    p={'Material':sr(mat)}; p.update(extra or {})
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
    call(S+'SetEmitterData',{'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-900,'y':-900,'z':-100},'max':{'x':900,'y':900,'z':1500},'isValid':True}})}})
def user():
    def u(n,d,t,v): return {'name':n,'description':d,'type':{'classStructOrEnum':{'refPath':t}},'defaultValue':{'struct':{'refPath':t},'value':v}}
    call(S+'AddUserVariables',{'system':sr(T),'variablesToAdd':[
        u('User.Color','Vert du poison',LC,{'r':0.3,'g':1.0,'b':0.15,'a':1.0}),
        u('User.Scale','Echelle globale',FL,{'value':1.0}),
        u('User.LifeTime','Duree totale (s)',FL,{'value':3.0}),
        u('User.Intensity','Eclat du vert',FL,{'value':2.0})]})
def crane():
    e='Crane'
    burst(e,'1','User.LifeTime * 0.08')
    a='saturate(Particles.NormalizedAge)'
    hl(e,SP,'InitializeParticle','Lifetime Min','User.LifeTime * 0.78'); hl(e,SP,'InitializeParticle','Lifetime Max','User.LifeTime * 0.78')
    val(e,SP,'InitializeParticle','Sprite Rotation Angle Max',FL,{'value':0.0})
    setp(e,SP,[('Particles.Position',POS,'float3(0.0, 0.0, 200.0) * User.Scale'),('Particles.Velocity',V3,'float3(0.0, 0.0, 120.0) * User.Scale')])
    setp(e,UP,[('Particles.SpriteSize',V2,'float2(1.0, 1.0) * User.Scale * lerp(330.0, 560.0, pow(%s, 0.8))'%a),
               ('Particles.Color',LC,'float4(User.Color.rgb * User.Intensity, saturate(%s / 0.05))'%a)],'SolveForcesAndVelocity')
    call(S+'AddModule',{'moduleLocationRef':ref(e,UP,'SolveForcesAndVelocity'),'moduleAsset':{'refPath':'/Niagara/Modules/Update/SubUV/SubUVAnimation.SubUVAnimation'}})
    val(e,UP,'SubUVAnimation','Number Of Frames',FL,{'value':64.0})
    hl(e,UP,'SubUVAnimation','SubUV Lookup Index','%s * 0.999'%a)
    rend(e,'/Game/VFXCreator/Materials/MI_PoisonSkull_Fluide',{'SubImageSize':{'x':8,'y':8},'SortOrderHint':4})
def run():
    o={}
    if not call(A+'exists',{'path':T}):
        call(S+'CreateNiagaraSystem',{'assetName':T.split('/')[-1],'assetPath':T.rsplit('/',1)[0],'templateSystem':{'refPath':'/Niagara/DefaultAssets/DefaultSystem.DefaultSystem'}})
    if 'Fountain' in ems(): call(S+'RemoveEmitter',{'emitterToRemove':ref('Fountain')})
    names=[u['name'] for u in call(S+'GetUserVariables',{'system':sr(T)})['userVariables']]
    if 'User.Intensity' not in names: user()
    if ETAPE==1 and 'Crane' not in ems(): crane()
    o['c']=comp(); o['ems']=ems()
    if not o['c']['err']: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
