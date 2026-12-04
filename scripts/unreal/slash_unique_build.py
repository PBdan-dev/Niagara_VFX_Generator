# Script execute_tool_script (2026-12-04, slash de feu unique, brief 1/3) : NS_C_FireSlash_Single, émetteur ArcBody seul.
# ArcBody : 1 mesh SM_FireSlash_Arc (couché, sans facing) + M_VFXC_SlashArc. Burst 1 à t = 0, vie = User.LifeTime.
# Attributs fixés à la naissance (graine User.Seed) : Particles.RunSh = aléa 0..1, Particles.RunOff = floor(aléa * 32) (0..31).
# Mise à jour : DynParam = (T = NormalizedAge * 0,6, RunSh, RunOff, 0) ; échelle = User.Scale * (1 + 0,07 * s),
#   x = saturate((T - 0,08) / 0,37), s = x * x * (3 - 2x) (pas de smoothstep dans Niagara).
# User : LifeTime (0,6), Scale (1,0), Seed (int, 0). Émetteur une seule fois, durée 1 s.
# Scale.y = -1 : compense le miroir Y de l import OBJ (StaticMeshTools.import_file), pour garder le sens de balayage du fichier.
import json, time
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,V2,V3,V4,POS,QT='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/CoreUObject.Vector2f','/Script/CoreUObject.Vector3f','/Script/CoreUObject.Vector4f','/Script/Niagara.NiagaraPosition','/Script/CoreUObject.Quat4f'
IN='/Script/Niagara.NiagaraInt32'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
F='/Game/VFXCreator/Test/Slash_Unique'
T=F+'/NS_C_FireSlash_Single'
LOOP='/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary',{'system':sr(T)})['emitters']]
def hl(e,sc,m,i,x): call(S+'SetStackInputData',{'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
DEF={V2:{'x':0.0,'y':0.0},FL:{'value':0.0},V3:{'x':0.0,'y':0.0,'z':0.0},V4:{'x':0.0,'y':0.0,'z':0.0,'w':0.0},POS:{'x':0.0,'y':0.0,'z':0.0},LC:{'r':1.0,'g':1.0,'b':1.0,'a':1.0},QT:{'x':0.0,'y':0.0,'z':0.0,'w':1.0}}
def setp(e,sc,entries,after=''):
    r=call(S+'AddSetParametersModule',{'moduleLocationRef':ref(e,sc,after),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    for n,t,x in entries: hl(e,sc,r['moduleName'],n,x)
def rnd(k,off=0): return '(frac(sin(((float)User.Seed + %d.0 + 1.0) * %s + Particles.UniqueID * 7.31) * 43758.5453))'%(off,k)
TT='(saturate(Particles.NormalizedAge) * 0.6)'
XS='saturate((%s - 0.08) / 0.37)'%TT
SS='(%s * %s * (3.0 - 2.0 * %s))'%(XS,XS,XS)
def arc():
    e='ArcBody'
    call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':TPL+'UpwardMeshBurst.UpwardMeshBurst'},'emitterName':e})
    call(S+'SetStackInputData',{'stackInputRef':ref(e,EU,'EmitterState',['Loop Behavior']),'inputData':{'struct':{'refPath':X+'Enum'},'value':{'enum':{'refPath':LOOP},'enumName':'ENiagara_EmitterStateOptions::NewEnumerator1','displayName':'Once'}}})
    hl(e,EU,'EmitterState','Loop Duration','1.0')
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Count','1')
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time','0.0')
    hl(e,SP,'InitializeParticle','Lifetime Min','User.LifeTime'); hl(e,SP,'InitializeParticle','Lifetime Max','User.LifeTime')
    call(S+'SetEmitterData',{'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'bRequiresPersistentIDs':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-400,'y':-400,'z':-50},'max':{'x':400,'y':400,'z':200},'isValid':True}})}})
    for sc,m in ((SP,'AddVelocity'),(SP,'InitialMeshOrientation'),(UP,'GravityForce'),(UP,'UpdateMeshOrientation'),(UP,'Drag'),(UP,'ScaleColor'),(UP,'ScaleMeshSize')):
        try: call(S+'SetModuleEnabled',{'moduleRef':ref(e,sc,m),'bEnabled':False})
        except Exception: pass
    setp(e,SP,[('Particles.Position',POS,'float3(0.0, 0.0, 0.0)'),('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)'),('Particles.MeshOrientation',QT,'float4(0.0, 0.0, 0.0, 1.0)'),
               ('Particles.RunSh',FL,rnd('12.9898')),('Particles.RunOff',FL,'min(floor(%s * 32.0), 31.0)'%rnd('78.233'))])
    setp(e,UP,[('Particles.DynamicMaterialParameter',V4,'float4(%s, Particles.RunSh, Particles.RunOff, 0.0)'%TT),
               ('Particles.Scale',V3,'float3(1.0, -1.0, 1.0) * User.Scale * (1.0 + 0.07 * %s)'%SS)],'SolveForcesAndVelocity')
    p={'Meshes':[{'mesh':sr(F+'/SM_FireSlash_Arc'),'scale':{'x':1,'y':1,'z':1}}],'bOverrideMaterials':True,'OverrideMaterials':[{'explicitMat':sr(F+'/M_VFXC_SlashArc')}],'bCastShadows':False,'SortOrderHint':5}
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})

# Brief 2 : murs de flammes (SM_FireSlash_Wall + MI_SlashFlame_*). Tirages RunSh/RunOff propres (graine User.Seed + off).
# Echelle : X = Scale * (1 + dr) * (1 + 0,07 s), Y = -X (miroir de l import), Z = Scale * hm.
WALLS={'Crest':('MI_SlashFlame_Crest',-0.04,1.45,2,6),'Back':('MI_SlashFlame_Back',-0.16,1.05,1,4),'Front':('MI_SlashFlame_Front',0.05,0.55,3,7)}
def wall(k):
    mi,dr,hm,off,sort=WALLS[k]; e='FlameWall_'+k
    call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':TPL+'UpwardMeshBurst.UpwardMeshBurst'},'emitterName':e})
    call(S+'SetStackInputData',{'stackInputRef':ref(e,EU,'EmitterState',['Loop Behavior']),'inputData':{'struct':{'refPath':X+'Enum'},'value':{'enum':{'refPath':LOOP},'enumName':'ENiagara_EmitterStateOptions::NewEnumerator1','displayName':'Once'}}})
    hl(e,EU,'EmitterState','Loop Duration','1.0')
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Count','1')
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time','0.0')
    hl(e,SP,'InitializeParticle','Lifetime Min','User.LifeTime'); hl(e,SP,'InitializeParticle','Lifetime Max','User.LifeTime')
    call(S+'SetEmitterData',{'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'bRequiresPersistentIDs':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-400,'y':-400,'z':-50},'max':{'x':400,'y':400,'z':200},'isValid':True}})}})
    for sc,m in ((SP,'AddVelocity'),(SP,'InitialMeshOrientation'),(UP,'GravityForce'),(UP,'UpdateMeshOrientation'),(UP,'Drag'),(UP,'ScaleColor'),(UP,'ScaleMeshSize')):
        try: call(S+'SetModuleEnabled',{'moduleRef':ref(e,sc,m),'bEnabled':False})
        except Exception: pass
    setp(e,SP,[('Particles.Position',POS,'float3(0.0, 0.0, 0.0)'),('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)'),('Particles.MeshOrientation',QT,'float4(0.0, 0.0, 0.0, 1.0)'),
               ('Particles.RunSh',FL,rnd('12.9898',off)),('Particles.RunOff',FL,'min(floor(%s * 32.0), 31.0)'%rnd('78.233',off))])
    XX='(User.Scale * (1.0 + (%s)) * (1.0 + 0.07 * %s))'%(repr(dr),SS)
    setp(e,UP,[('Particles.DynamicMaterialParameter',V4,'float4(%s, Particles.RunSh, Particles.RunOff, 0.0)'%TT),
               ('Particles.Scale',V3,'float3(%s, -%s, User.Scale * %s)'%(XX,XX,repr(hm)))],'SolveForcesAndVelocity')
    p={'Meshes':[{'mesh':sr(F+'/SM_FireSlash_Wall'),'scale':{'x':1,'y':1,'z':1}}],'bOverrideMaterials':True,'OverrideMaterials':[{'explicitMat':sr(F+'/'+mi)}],'bCastShadows':False,'SortOrderHint':sort}
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
WALL=''   # 'Crest', puis 'Back', puis 'Front' (un emetteur par execution)
def user():
    def u(n,d,t,v): return {'name':n,'description':d,'type':{'classStructOrEnum':{'refPath':t}},'defaultValue':{'struct':{'refPath':t},'value':v}}
    call(S+'AddUserVariables',{'system':sr(T),'variablesToAdd':[
        u('User.LifeTime','Duree de vie de l arc (s)',FL,{'value':0.6}),
        u('User.Scale','Echelle globale',FL,{'value':1.0}),
        u('User.Seed','Graine des tirages (forme des flammes, extinction)',IN,{'value':0})]})
def comp():
    time.sleep(0.5)
    for _ in range(100):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:400] for x in cs['scripts'] if x['errorSummary']][:3]}
def touch():
    for e in ems():
        t=call(S+'GetEmitterTopology',{'emitterRef':ref(e)})
        for key,sc in (('particleSpawnScript',SP),('particleUpdateScript',UP)):
            mm=[x for x in t[key]['modules'] if x.get('bIsSetParametersModule')][0]
            nm=mm['inputs'][0]['name']
            d=call(S+'GetStackInputData',{'stackInputRef':ref(e,sc,mm['moduleName'],[nm])})
            x=d['value']['hlslExpression'] if 'value' in d else d['inputData']['value']['hlslExpression']
            hl(e,sc,mm['moduleName'],nm,x+' '); hl(e,sc,mm['moduleName'],nm,x)
def refresh():
    # Brief 2 : après l'ajout d'un émetteur, touch() ne suffisait plus (plus rien ne s'affichait, sans erreur).
    # Couper puis rétablir le SpawnBurst de chaque émetteur, avec attente de compilation à chaque fois, règle le problème.
    for e in ems():
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,EU,'SpawnBurst_Instantaneous'),'bEnabled':False}); comp()
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,EU,'SpawnBurst_Instantaneous'),'bEnabled':True}); comp()
def run():
    o={}
    try:
        if not call(A+'exists',{'path':T}):
            call(S+'CreateNiagaraSystem',{'assetName':T.split('/')[-1],'assetPath':F,'templateSystem':{'refPath':'/Niagara/DefaultAssets/DefaultSystem.DefaultSystem'}})
        if 'Fountain' in ems(): call(S+'RemoveEmitter',{'emitterToRemove':ref('Fountain')})
        if 'User.Seed' not in [u['name'] for u in call(S+'GetUserVariables',{'system':sr(T)})['userVariables']]: user()
        if 'ArcBody' not in ems(): arc()
        if WALL and 'FlameWall_'+WALL not in ems(): wall(WALL)
        touch(); comp(); refresh()
    except Exception as ex: o['ex']=str(ex)[:800]
    o['c']=comp(); o['ems']=ems()
    if not o['c']['err'] and 'ex' not in o: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
