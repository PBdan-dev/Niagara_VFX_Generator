# Script execute_tool_script (2026-12-03, exercice 02) : NS_C_FireSlash, ETAPE 3 : lame du slash.
# Swoosh : mesh SM_SlashCrescent (croissant, même courbe que l'arc 1), révélé de la pointe à la queue par M_VFXC_SlashSwoosh
#   (DynamicParameter R = avancée de la révélation, G = fondu).
# Swoosh2 : même mesh, miroir en Y (scale.y négatif), décalé de 0,1 LT, seulement si Charge >= 2.
import json, time
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,V3,V4,POS='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/CoreUObject.Vector3f','/Script/CoreUObject.Vector4f','/Script/Niagara.NiagaraPosition'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
T='/Game/VFXCreator/Test/Exercice_02/NS_C_FireSlash'
LOOP='/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions'
MESH='/Game/VFXCreator/Meshes/SM_SlashCrescent'
MATP='/Game/VFXCreator/Materials/M_VFXC_SlashSwoosh'
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary',{'system':sr(T)})['emitters']]
def hl(e,sc,m,i,x): call(S+'SetStackInputData',{'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
DEF={FL:{'value':0.0},V3:{'x':0.0,'y':0.0,'z':0.0},V4:{'x':0.0,'y':0.0,'z':0.0,'w':0.0},POS:{'x':0.0,'y':0.0,'z':0.0},LC:{'r':1.0,'g':1.0,'b':1.0,'a':1.0}}
def setp(e,sc,entries,after=''):
    r=call(S+'AddSetParametersModule',{'moduleLocationRef':ref(e,sc,after),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    for n,t,x in entries: hl(e,sc,r['moduleName'],n,x)
NA='saturate(Particles.NormalizedAge)'
CH='clamp(User.Charge, 1.0, 3.0)'
R='(230.0 * User.Scale * (0.85 + 0.25 * %s))'%CH
Z0='(160.0 * User.Scale)'
LT='User.LifeTime'
def swoosh(e,sy,t0,gate):
    call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':'/Niagara/DefaultAssets/Templates/Emitters/UpwardMeshBurst.UpwardMeshBurst'},'emitterName':e})
    call(S+'SetStackInputData',{'stackInputRef':ref(e,EU,'EmitterState',['Loop Behavior']),'inputData':{'struct':{'refPath':X+'Enum'},'value':{'enum':{'refPath':LOOP},'enumName':'ENiagara_EmitterStateOptions::NewEnumerator1','displayName':'Once'}}})
    hl(e,EU,'EmitterState','Loop Duration','%s * 1.4'%LT)
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Count','1')
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time',t0)
    for sc,m in ((SP,'AddVelocity'),(SP,'InitialMeshOrientation'),(UP,'GravityForce'),(UP,'UpdateMeshOrientation'),(UP,'Drag'),(UP,'ScaleColor'),(UP,'ScaleMeshSize')):
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,sc,m),'bEnabled':False})
    hl(e,SP,'InitializeParticle','Lifetime Min','%s * 0.6'%LT); hl(e,SP,'InitializeParticle','Lifetime Max','%s * 0.6'%LT)
    setp(e,SP,[('Particles.Position',POS,'float3(0.0, 0.0, %s)'%Z0),('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)')])
    sc_='(%s / 100.0)'%R
    setp(e,UP,[('Particles.Scale',V3,'float3(%s, %s * %s, %s)'%(sc_,sy,sc_,sc_)),
               ('Particles.DynamicMaterialParameter',V4,'float4(Particles.Age / (0.22 * %s), 1.0 - saturate((%s - 0.35) / 0.4), 0.0, 0.0)'%(LT,NA)),
               ('Particles.Color',LC,'float4(User.Color.rgb * User.Intensity, %s)'%gate)],'SolveForcesAndVelocity')
    p={'Meshes':[{'mesh':sr(MESH),'scale':{'x':1,'y':1,'z':1}}],'bOverrideMaterials':True,'OverrideMaterials':[{'explicitMat':sr(MATP)}],'bCastShadows':False,'SortOrderHint':4}
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
    call(S+'SetEmitterData',{'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-1200,'y':-1500,'z':-200},'max':{'x':1500,'y':2000,'z':1500},'isValid':True}})}})
def comp():
    for _ in range(60):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:300] for x in cs['scripts'] if x['errorSummary']][:3]}
def run():
    o={}
    if 'Swoosh' in ems(): call(S+'RemoveEmitter',{'emitterToRemove':ref('Swoosh')})   # ébauche du sondage, non configurée
    swoosh('Swoosh','1.0','0.0','1.0')
    swoosh('Swoosh2','-1.0','(0.10 * %s)'%LT,'step(1.5, %s)'%CH)
    o['c']=comp(); o['ems']=ems()
    o['r']=str(call(S+'GetRendererData',{'rendererRef':ref('Swoosh',ri=0)}))[:400]
    if not o['c']['err']: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
