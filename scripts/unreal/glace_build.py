# Script execute_tool_script (2026-12-03, exercice 02) : NS_C_IceSpell, sort de glace (une fois, ~2,8 s).
# Assets : scripts/unreal/glace_assets.py (SM_IceCrystal_A/B/C, SM_IceShard, SM_FrostDisc, M_VFXC_IceCrystal,
# M_VFXC_FrostGround, M_VFXC_FlashCelCold) ; MI_Mist_Flux (bibliothèque).
# Aucune simulation : positions et tailles calculées depuis l'âge ; seuls les éclats suivent vitesse + gravité (balistique simple).
#  - Givre : disque au sol, le front de givre (bord dentelé, liseré blanc) s'étend en 0,7 s puis s'efface vers 2,1-2,7 s.
#  - Cristal_A/_B/_C : 9 cristaux (3 variantes x 3) jaillissent du sol l'un après l'autre (0,055 s d'écart, du centre vers
#    l'extérieur en spirale), avec un léger dépassement, penchés vers l'extérieur ; tremblent à 1,15 s ; disparaissent à 1,3 s.
#  - Eclats : 60 éclats mesh partent des cristaux à 1,3 s (vitesse vers l'extérieur et le haut, gravité), tournoient, s'effacent.
#  - Flash : étoile cel froide à bord net à 1,3 s (0,25 s), qui se creuse en onde.
#  - Brume : 12 nuages froids légers à 1,3 s qui gonflent et s'effacent en 1,5 s.
# User : Scale. Lancer avec ETAPE 'a' (givre + cristaux) puis 'b' (éclats, flash, brume).
import json, time
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,V2,V3,V4,POS,QT='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/CoreUObject.Vector2f','/Script/CoreUObject.Vector3f','/Script/CoreUObject.Vector4f','/Script/Niagara.NiagaraPosition','/Script/CoreUObject.Quat4f'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
T='/Game/VFXCreator/Test/Exercice_02/NS_C_IceSpell'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
M='/Game/VFXCreator/Materials/'
MS='/Game/VFXCreator/Meshes/'
SH='1.3'   # instant de l'éclatement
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
def h(a): return '(frac(sin((Particles.UniqueID * 1.0 + 1.0) * %s) * 43758.5453))'%a
AGE='Particles.Age'; NA='Particles.NormalizedAge'
def common(e,tpl,count,t0,lmin,lmax):
    call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':TPL+tpl+'.'+tpl},'emitterName':e})
    hl(e,EU,'EmitterState','Loop Duration','3.0')
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Count',str(count))
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time',t0)
    hl(e,SP,'InitializeParticle','Lifetime Min',lmin); hl(e,SP,'InitializeParticle','Lifetime Max',lmax)
    call(S+'SetEmitterData',{'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'bRequiresPersistentIDs':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-1500,'y':-1500,'z':-300},'max':{'x':1500,'y':1500,'z':1500},'isValid':True}})}})
def mesh(e,meshp,mat,count,t0,lmin,lmax,spawn,upd,sort=5,gravity=False):
    common(e,'UpwardMeshBurst',count,t0,lmin,lmax)
    mods=[(SP,'AddVelocity'),(SP,'InitialMeshOrientation'),(UP,'UpdateMeshOrientation'),(UP,'Drag'),(UP,'ScaleColor'),(UP,'ScaleMeshSize')]
    if not gravity: mods.append((UP,'GravityForce'))
    for sc,m in mods: call(S+'SetModuleEnabled',{'moduleRef':ref(e,sc,m),'bEnabled':False})
    setp(e,SP,spawn)
    setp(e,UP,upd,'SolveForcesAndVelocity')
    p={'Meshes':[{'mesh':sr(MS+meshp),'scale':{'x':1,'y':1,'z':1}}],'bOverrideMaterials':True,'OverrideMaterials':[{'explicitMat':sr(M+mat)}],'bCastShadows':False,'SortOrderHint':sort}
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
def sprite(e,mat,count,t0,lmin,lmax,spawn,upd,sort=3):
    common(e,'OmnidirectionalBurst',count,t0,lmin,lmax)
    for m in ['ShapeLocation','AddVelocity','ScaleColor','ScaleSpriteSize','GravityForce']:
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,SP if m in ('ShapeLocation','AddVelocity') else UP,m),'bEnabled':False})
    setp(e,SP,spawn)
    setp(e,UP,upd,'SolveForcesAndVelocity')
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr(mat),'SortOrderHint':sort})}})
# --- cristaux : indice global I (0..8), angle en spirale dorée, rayon croissant, taille décroissante
def crys(k):
    I='(Particles.UniqueID * 3.0 + %d.0)'%k
    ANG='(%s * 2.39996 + 0.5)'%I
    RAD='(30.0 + %s * 32.0)'%I
    FS='lerp(2.6, 1.2, %s / 8.0)'%I
    G='saturate((%s - %s * 0.055) / 0.13)'%(AGE,I)
    GG='(%s * (1.0 + 0.3 * sin(%s * 3.1416)))'%(G,G)
    TH='((0.15 + %s * 0.045) * 0.5)'%I
    SHK='saturate((%s - 1.12) / 0.12) * 6.0'%AGE
    return I,ANG,RAD,FS,GG,TH,SHK
def etape_a():
    mesh('Givre','SM_FrostDisc','M_VFXC_FrostGround',1,'0.0','2.8','2.8',
        [('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)')],
        [('Particles.Position',POS,'float3(0.0, 0.0, 3.0) * User.Scale'),
         ('Particles.Scale',V3,'float3(4.5, 4.5, 1.0) * User.Scale'),
         ('Particles.Color',LC,'float4(1.0, 1.0, 1.0, 0.9)'),
         ('Particles.DynamicMaterialParameter',V4,'float4(saturate(%s / 0.7), 1.0 - saturate((%s - 2.1) / 0.6), 0.0, 0.0)'%(AGE,AGE))],sort=1)
    for k,mp in enumerate(('SM_IceCrystal_A','SM_IceCrystal_B','SM_IceCrystal_C')):
        I,ANG,RAD,FS,GG,TH,SHK=crys(k)
        mesh('Cristal_'+'ABC'[k],mp,'M_VFXC_IceCrystal',3,'0.0',SH,SH,
            [('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)')],
            [('Particles.Position',POS,'(float3(%s * cos(%s), %s * sin(%s), -15.0) + float3(sin(%s * 90.0 + %s), cos(%s * 80.0 + %s), 0.0) * %s) * User.Scale'%(RAD,ANG,RAD,ANG,AGE,I,AGE,I,SHK)),
             ('Particles.MeshOrientation',QT,'float4(-sin(%s) * sin(%s), cos(%s) * sin(%s), 0.0, cos(%s))'%(ANG,TH,ANG,TH,TH)),
             ('Particles.Scale',V3,'float3(%s * (0.55 + 0.45 * %s) * 1.15, %s * (0.55 + 0.45 * %s) * 1.15, %s * %s) * User.Scale'%(FS,GG,FS,GG,FS,GG)),
             ('Particles.Color',LC,'float4(1.0, 1.0, 1.0, 1.0)')],sort=5)
def etape_b():
    I='floor(%s * 8.99)'%h(1.7)
    ANG='(%s * 2.39996 + 0.5)'%I
    RAD='(30.0 + %s * 32.0)'%I
    FS='lerp(2.6, 1.2, %s / 8.0)'%I
    DA='(%s + (%s - 0.5) * 1.5)'%(ANG,h(5.1))
    mesh('Eclats','SM_IceShard','M_VFXC_IceCrystal',60,SH,'0.9','1.3',
        [('Particles.Position',POS,'float3(%s * cos(%s), %s * sin(%s), %s * %s * 90.0) * User.Scale'%(RAD,ANG,RAD,ANG,h(2.3),FS)),
         ('Particles.Velocity',V3,'float3(cos(%s) * lerp(350.0, 900.0, %s), sin(%s) * lerp(350.0, 900.0, %s), lerp(250.0, 750.0, %s)) * User.Scale'%(DA,h(3.3),DA,h(3.3),h(4.4)))],
        [('Particles.MeshOrientation',QT,'normalize(float4(%s - 0.5, %s - 0.5, %s - 0.5, 0.0) * sin(%s * 8.0) + float4(0.0, 0.0, 0.0, cos(%s * 8.0)))'%(h(6.1),h(7.2),h(8.3),AGE,AGE)),
         ('Particles.Scale',V3,'float3(1.0, 1.0, 1.0) * lerp(1.6, 3.6, %s) * (1.0 - saturate((%s - 0.7) / 0.3)) * step(0.0, Particles.Position.z) * User.Scale'%(h(9.4),NA)),
         ('Particles.Color',LC,'float4(1.0, 1.0, 1.0, 1.0)')],sort=6,gravity=True)
    sprite('Flash',M+'M_VFXC_FlashCelCold',1,SH,'0.25','0.25',
        [('Particles.Position',POS,'float3(0.0, 0.0, 140.0) * User.Scale')],
        [('Particles.SpriteSize',V2,'float2(1.0, 1.0) * lerp(350.0, 750.0, saturate(%s * 2.5)) * User.Scale'%NA),
         ('Particles.Color',LC,'float4(0.7, 0.9, 1.0, 1.0)'),
         ('Particles.DynamicMaterialParameter',V4,'float4(0.0, saturate((%s - 0.25) / 0.75) * 0.95, 1.0, 0.0)'%NA)],sort=10)
    sprite('Brume',M+'MI_Mist_Flux',12,SH,'1.3','1.6',
        [('Particles.Position',POS,'float3(cos(%s * 6.2832) * %s * 320.0, sin(%s * 6.2832) * %s * 320.0, lerp(40.0, 160.0, %s)) * User.Scale'%(h(1.1),h(2.2),h(1.1),h(2.2),h(3.3))),
         ('Particles.Velocity',V3,'float3(cos(%s * 6.2832) * 60.0, sin(%s * 6.2832) * 60.0, 25.0) * User.Scale'%(h(1.1),h(1.1)))],
        [('Particles.SpriteSize',V2,'float2(1.0, 1.0) * lerp(220.0, 480.0, %s) * User.Scale'%NA),
         ('Particles.SpriteRotation',FL,'%s * 360.0 + %s * 20.0'%(h(4.4),AGE)),
         ('Particles.Color',LC,'float4(0.55, 0.80, 1.0, 0.6 * (1.0 - %s) * saturate(%s / 0.1))'%(NA,NA))],sort=4)
def user():
    call(S+'AddUserVariables',{'system':sr(T),'variablesToAdd':[{'name':'User.Scale','description':'Echelle globale','type':{'classStructOrEnum':{'refPath':FL}},'defaultValue':{'struct':{'refPath':FL},'value':{'value':1.0}}}]})
def touch():
    for e in ems():
        t=call(S+'GetEmitterTopology',{'emitterRef':ref(e)})
        for key,sc in (('particleSpawnScript',SP),('particleUpdateScript',UP)):
            mm=[x for x in t[key]['modules'] if x.get('bIsSetParametersModule')][0]
            nm=mm['inputs'][0]['name']
            x=call(S+'GetStackInputData',{'stackInputRef':ref(e,sc,mm['moduleName'],[nm])})['value']['hlslExpression']
            hl(e,sc,mm['moduleName'],nm,x+' '); hl(e,sc,mm['moduleName'],nm,x)
def comp():
    time.sleep(0.5)
    for _ in range(100):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    return cs['bHasErrors']
ETAPE='a'
def run():
    o={}
    try:
        if not call(A+'exists',{'path':T}):
            call(S+'CreateNiagaraSystem',{'assetName':T.split('/')[-1],'assetPath':T.rsplit('/',1)[0],'templateSystem':{'refPath':'/Niagara/DefaultAssets/DefaultSystem.DefaultSystem'}})
        o['avant']=ems()                                     # liste des émetteurs avant tout AddEmitter
        if 'Fountain' in o['avant']: call(S+'RemoveEmitter',{'emitterToRemove':ref('Fountain')})
        if 'User.Scale' not in [u['name'] for u in call(S+'GetUserVariables',{'system':sr(T)})['userVariables']]: user()
        have=ems()
        if ETAPE=='a' and 'Givre' not in have: etape_a()
        if ETAPE=='b' and 'Eclats' not in have: etape_b()
        o['c0']=comp()
        touch()
    except Exception as ex: o['ex']=str(ex)[:800]
    o['err']=comp(); o['ems']=ems()
    if not o['err'] and 'ex' not in o: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
