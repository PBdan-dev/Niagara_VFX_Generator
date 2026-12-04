# Script execute_tool_script (04/12, test ruban, piste B) : émetteur RibbonGlow dans NS_C_FireSlash_Ribbon.
# Pas d'outil « dupliquer un émetteur » : RibbonGlow est construit comme ArcBody (slash_unique_build.arc()) puis reçoit
# les MÊMES expressions que l'ArcBody de la copie, lues dans son stack (spawn : position, vitesse, orientation, RunSh, RunOff ;
# update : DynParam), sauf Scale = expression d'ArcBody × 1,02. Mesh SM_FireSlash_Ribbon, matériau M_VFXC_SlashRibbonGlow.
# Puis refresh() (SpawnBurst coupé/rétabli, sauf Crest et Front désactivés), compile, enregistrement.
import json, time
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
F='/Game/VFXCreator/Test/Slash_Unique'
T=F+'/NS_C_FireSlash_Ribbon'
LOOP='/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
OFF=['FlameWall_Crest','FlameWall_Front']
E='RibbonGlow'
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary',{'system':sr(T)})['emitters']]
def hl(e,sc,m,i,x): call(S+'SetStackInputData',{'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
DEF={'/Script/CoreUObject.Vector2f':{'x':0.0,'y':0.0},'/Script/Niagara.NiagaraFloat':{'value':0.0},'/Script/CoreUObject.Vector3f':{'x':0.0,'y':0.0,'z':0.0},'/Script/CoreUObject.Vector4f':{'x':0.0,'y':0.0,'z':0.0,'w':0.0},'/Script/Niagara.NiagaraPosition':{'x':0.0,'y':0.0,'z':0.0},'/Script/CoreUObject.LinearColor':{'r':1.0,'g':1.0,'b':1.0,'a':1.0},'/Script/CoreUObject.Quat4f':{'x':0.0,'y':0.0,'z':0.0,'w':1.0}}
def setmods(e,key):
    t=call(S+'GetEmitterTopology',{'emitterRef':ref(e)})
    return [x for x in t[key]['modules'] if x.get('bIsSetParametersModule')]
def read(e,sc,key):
    out=[]
    for mm in setmods(e,key):
        for i in mm['inputs']:
            d=call(S+'GetStackInputData',{'stackInputRef':ref(e,sc,mm['moduleName'],[i['name']])})
            x=d['value']['hlslExpression'] if 'value' in d else d['inputData']['value']['hlslExpression']
            t=i['type']['classStructOrEnum']['refPath']
            out.append((i['name'],t,x))
    return out
def setp(e,sc,entries,after=''):
    r=call(S+'AddSetParametersModule',{'moduleLocationRef':ref(e,sc,after),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    for n,t,x in entries: hl(e,sc,r['moduleName'],n,x)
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
def run():
    o={}
    try:
        spw=read('ArcBody',SP,'particleSpawnScript'); upd=read('ArcBody',UP,'particleUpdateScript')
        o['spw']=[n for n,t,x in spw]; o['upd']=[n for n,t,x in upd]
        upd=[(n,t,('(%s) * float3(1.02, 1.02, 1.02)'%x) if n=='Particles.Scale' else x) for n,t,x in upd]
        if E not in ems():
            call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':TPL+'UpwardMeshBurst.UpwardMeshBurst'},'emitterName':E})
            call(S+'SetStackInputData',{'stackInputRef':ref(E,EU,'EmitterState',['Loop Behavior']),'inputData':{'struct':{'refPath':X+'Enum'},'value':{'enum':{'refPath':LOOP},'enumName':'ENiagara_EmitterStateOptions::NewEnumerator1','displayName':'Once'}}})
            hl(E,EU,'EmitterState','Loop Duration','1.0')
            hl(E,EU,'SpawnBurst_Instantaneous','Spawn Count','1')
            hl(E,EU,'SpawnBurst_Instantaneous','Spawn Time','0.0')
            hl(E,SP,'InitializeParticle','Lifetime Min','User.LifeTime'); hl(E,SP,'InitializeParticle','Lifetime Max','User.LifeTime')
            call(S+'SetEmitterData',{'emitter':ref(E),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'bRequiresPersistentIDs':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-450,'y':-450,'z':-50},'max':{'x':450,'y':450,'z':250},'isValid':True}})}})
            for sc,m in ((SP,'AddVelocity'),(SP,'InitialMeshOrientation'),(UP,'GravityForce'),(UP,'UpdateMeshOrientation'),(UP,'Drag'),(UP,'ScaleColor'),(UP,'ScaleMeshSize')):
                try: call(S+'SetModuleEnabled',{'moduleRef':ref(E,sc,m),'bEnabled':False})
                except Exception: pass
            setp(E,SP,spw)
            setp(E,UP,upd,'SolveForcesAndVelocity')
            p={'Meshes':[{'mesh':sr(F+'/SM_FireSlash_Ribbon'),'scale':{'x':1,'y':1,'z':1}}],'bOverrideMaterials':True,'OverrideMaterials':[{'explicitMat':sr(F+'/M_VFXC_SlashRibbonGlow')}],'bCastShadows':False,'SortOrderHint':9}
            call(S+'SetRendererData',{'renderer':ref(E,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
        comp(); refresh()
    except Exception as ex: o['ex']=str(ex)[:800]
    o['c']=comp(); o['ems']=ems()
    o['check']=[(n,x[-90:]) for n,t,x in read(E,UP,'particleUpdateScript')]
    if not o['c']['err'] and 'ex' not in o: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
