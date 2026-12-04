# Script execute_tool_script (2026-12-03, exercice 02) : NS_C_FireSlash_v2, slash de feu cel-shadé d'après references/slash_feu_reference.md.
# Charge 1 : croissant horizontal au ras du sol (balayage 0,15 s, érosion dure, fini à 0,5 s).
# Charge 2 : croissant vertical en C (mur de feu), 0,45 s.
# Charge 3 : balayage horizontal + flash + traînées rouges, tête de dragon (3 couches) qui fonce, flash, colonne de lumière,
#            tessons rayonnants, feu au sol, grande langue persistante (1,5 s), braises.
# Temps absolus (secondes). Matériaux : M_VFXC_FireToonMesh (croissants), MI_FireToon_* (sprites), MI_VFX_Glow_2 (lueurs additives du pack).
import json, time
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,V2,V3,V4,POS,QT='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/CoreUObject.Vector2f','/Script/CoreUObject.Vector3f','/Script/CoreUObject.Vector4f','/Script/Niagara.NiagaraPosition','/Script/CoreUObject.Quat4f'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
T='/Game/VFXCreator/Test/Exercice_02/NS_C_FireSlash_v2'
LOOP='/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
M='/Game/VFXCreator/Materials/'
GLOW='/Game/Hack_And_Slash_FX/Materials/Glow/MI_VFX_Glow_2'
MESH='/Game/VFXCreator/Meshes/SM_SlashCrescent_Large'
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary',{'system':sr(T)})['emitters']]
def hl(e,sc,m,i,x): call(S+'SetStackInputData',{'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
def val(e,sc,m,i,t,v): call(S+'SetStackInputData',{'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':t},'value':v}})
DEF={V2:{'x':0.0,'y':0.0},FL:{'value':0.0},V3:{'x':0.0,'y':0.0,'z':0.0},V4:{'x':0.0,'y':0.0,'z':0.0,'w':0.0},POS:{'x':0.0,'y':0.0,'z':0.0},LC:{'r':1.0,'g':1.0,'b':1.0,'a':1.0},QT:{'x':0.0,'y':0.0,'z':0.0,'w':1.0}}
def setp(e,sc,entries,after=''):
    r=call(S+'AddSetParametersModule',{'moduleLocationRef':ref(e,sc,after),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    for n,t,x in entries: hl(e,sc,r['moduleName'],n,x)
def h(a): return '(frac(sin((Particles.UniqueID * 1.0 + 1.0) * %s) * 43758.5453))'%a
CH='User.Charge'
G1='(1.0 - step(1.5, %s))'%CH
G2='(step(1.5, %s) * (1.0 - step(2.5, %s)))'%(CH,CH)
G3='step(2.5, %s)'%CH
AGE='Particles.Age'
NA='saturate(Particles.NormalizedAge)'
def common(e,tpl,count,t0,life):
    call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':TPL+tpl+'.'+tpl},'emitterName':e})
    call(S+'SetStackInputData',{'stackInputRef':ref(e,EU,'EmitterState',['Loop Behavior']),'inputData':{'struct':{'refPath':X+'Enum'},'value':{'enum':{'refPath':LOOP},'enumName':'ENiagara_EmitterStateOptions::NewEnumerator1','displayName':'Once'}}})
    hl(e,EU,'EmitterState','Loop Duration','3.0')
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Count',str(count))
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time',t0)
    hl(e,SP,'InitializeParticle','Lifetime Min',life[0]); hl(e,SP,'InitializeParticle','Lifetime Max',life[1])
    call(S+'SetEmitterData',{'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'bRequiresPersistentIDs':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-1500,'y':-2500,'z':-300},'max':{'x':1500,'y':2500,'z':2500},'isValid':True}})}})
def mesh(e,count,t0,life,pos,scale,quat,dyn,col,sort=6):
    common(e,'UpwardMeshBurst',count,t0,life)
    for sc,m in ((SP,'AddVelocity'),(SP,'InitialMeshOrientation'),(UP,'GravityForce'),(UP,'UpdateMeshOrientation'),(UP,'Drag'),(UP,'ScaleColor'),(UP,'ScaleMeshSize')):
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,sc,m),'bEnabled':False})
    setp(e,SP,[('Particles.Position',POS,pos),('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)'),('Particles.MeshOrientation',QT,quat)])
    setp(e,UP,[('Particles.Scale',V3,scale),('Particles.DynamicMaterialParameter',V4,dyn),('Particles.Color',LC,col)],'SolveForcesAndVelocity')
    p={'Meshes':[{'mesh':sr(MESH),'scale':{'x':1,'y':1,'z':1}}],'bOverrideMaterials':True,'OverrideMaterials':[{'explicitMat':sr(M+'M_VFXC_FireToonMesh')}],'bCastShadows':False,'SortOrderHint':sort}
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
def sprite(e,mat,count,t0,life,pos,vel,size,col,dyn=None,grid=None,lookup=None,grav=False,rend=None,spawn_extra=None,rot='0.0'):
    common(e,'OmnidirectionalBurst',count,t0,life)
    for m in ['ShapeLocation','AddVelocity','ScaleColor','ScaleSpriteSize']+([] if grav else ['GravityForce']):
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,SP if m in ('ShapeLocation','AddVelocity') else UP,m),'bEnabled':False})
    val(e,SP,'InitializeParticle','Sprite Rotation Angle Max',FL,{'value':0.0})
    setp(e,SP,[('Particles.Position',POS,pos),('Particles.Velocity',V3,vel),('Particles.SpriteRotation',FL,rot)]+(spawn_extra or []))
    up=[('Particles.SpriteSize',V2,size),('Particles.Color',LC,col)]
    if dyn: up.append(('Particles.DynamicMaterialParameter',V4,dyn))
    setp(e,UP,up,'SolveForcesAndVelocity')
    p={'Material':sr(mat),'SortOrderHint':5}
    if grid:
        call(S+'AddModule',{'moduleLocationRef':ref(e,UP,'SolveForcesAndVelocity'),'moduleAsset':{'refPath':'/Niagara/Modules/Update/SubUV/SubUVAnimation.SubUVAnimation'}})
        val(e,UP,'SubUVAnimation','Number Of Frames',FL,{'value':float(grid[0]*grid[1])})
        hl(e,UP,'SubUVAnimation','SubUV Lookup Index',lookup or 'frac(%s * 0.6 + %s) * 0.999'%(AGE,h(8.3)))
        p.update({'SubImageSize':{'x':grid[0],'y':grid[1]},'bSubImageBlend':False})
    p.update(rend or {})
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
def ero(a,b): return 'saturate((%s - %s) / %s)'%(AGE,a,b)          # 0 avant a, 1 à a + b
HQ='float4(0.0, 0.7071, 0.0, 0.7071)'                                # croissant couché (horizontal)
ID='float4(0.0, 0.0, 0.0, 1.0)'
def etape_a():
    R1='(260.0 * User.Scale * (1.0 + 0.35 * %s))'%G3
    mesh('LameSol',1,'0.0',('0.55','0.55'),'float3(0.0, 0.0, 70.0 * User.Scale)',
         'float3(%s, -1.0 * %s, %s) / 100.0'%(R1,R1,R1),HQ,
         'float4(%s / 0.15, %s, 0.0, 0.0)'%(AGE,ero(0.15,0.32)),
         'float4(User.Color.rgb * User.Intensity, %s + %s)'%(G1,G3))
    R2='(330.0 * User.Scale)'
    mesh('MurC',1,'0.0',('0.5','0.5'),'float3(0.0, 0.0, 210.0 * User.Scale)',
         'float3(%s, -1.0 * %s, %s) / 100.0'%(R2,R2,R2),ID,
         'float4(%s / 0.12, %s, 0.0, 0.0)'%(AGE,ero(0.14,0.3)),
         'float4(User.Color.rgb * User.Intensity, %s)'%G2)
    # traînées : croissants déjà très érodés (il ne reste que des filets courbes), légèrement décalés
    mesh('Trainees',3,'0.1',('0.4','0.45'),'float3(30.0 * %s, 0.0, (70.0 + 140.0 * %s + 80.0 * %s) * User.Scale)'%(h(1.7),G2,h(2.3)),
         'float3(1.0, -1.0, 1.0) * (240.0 + 80.0 * %s) * User.Scale / 100.0'%h(3.1),
         'lerp(%s, %s, %s)'%(HQ,ID,G2),
         'float4(1.2 + 0.0 * %s, 0.55 + 0.4 * %s, 0.0, 0.0)'%(AGE,ero(0.0,0.4)),
         'float4(float3(1.0, 0.35, 0.15) * User.Color.rgb * User.Intensity, 1.0)',sort=4)
    sprite('Braises',M+'MI_Embers_B',40,'0.08',('0.5','0.9'),
           'float3(0.0, (%s - 0.5) * 520.0, (60.0 + 160.0 * %s + 300.0 * %s * %s) * User.Scale)'%(h(1.3),G2,G3,h(2.2)),
           'float3((%s - 0.5) * 200.0, (%s - 0.5) * 500.0, 150.0 + 350.0 * %s) * User.Scale'%(h(4.4),h(5.5),h(6.6)),
           'float2(1.0, 1.0) * User.Scale * lerp(14.0, 34.0, %s) * (1.0 - %s)'%(h(7.7),NA),
           'float4(float3(1.0, 0.55, 0.15) * User.Color.rgb * User.Intensity * 3.0, step(%s, 0.34 * %s + 0.34))'%(h(9.9),CH),
           grid=(6,6),lookup='%s * 0.999'%h(8.8))
def etape_b():
    sprite('Flash1',GLOW,1,'0.1',('0.16','0.16'),'float3(-40.0, 0.0, 120.0 * User.Scale)','float3(0.0, 0.0, 0.0)',
           'float2(1.0, 1.0) * User.Scale * 700.0 * (0.5 + %s)'%NA,'float4(float3(1.0, 0.9, 0.7) * 4.0, (1.0 - %s) * %s)'%(NA,G3))
    for e,mat,dl,off,sz,tint in (('Dragon',M+'MI_FireToon_DragonA',0.30,0.0,460.0,'1.0, 1.0, 1.0'),
                                  ('DragonCouche',M+'MI_FireToon_DragonB',0.33,-90.0,540.0,'1.0, 0.55, 0.4'),
                                  ('DragonEclats',M+'MI_FireToon_DragonA',0.36,-200.0,380.0,'1.0, 0.4, 0.25')):
        sprite(e,mat,1,str(dl),('0.55','0.55'),
               'float3(-60.0 * %s, (-520.0 + %s) * User.Scale, 260.0 * User.Scale)'%(1.0 if e=='Dragon' else 0.0,off),
               'float3(0.0, 1050.0, 40.0) * User.Scale',
               'float2(1.0, 1.0) * User.Scale * %s * (0.85 + 0.15 * saturate(%s / 0.08))'%(sz,AGE),
               'float4(float3(%s) * User.Color.rgb * User.Intensity, %s)'%(tint,G3),
               dyn='float4(0.0, max(1.0 - %s / 0.07, %s), 0.0, 0.0)'%(AGE,ero(0.42,0.13)),
               rend={'SortOrderHint':7 if e=='Dragon' else 6})
    sprite('Flash2',GLOW,1,'0.82',('0.2','0.2'),'float3(-200.0, 450.0 * User.Scale, 300.0 * User.Scale)','float3(0.0, 0.0, 0.0)',
           'float2(1.0, 1.0) * User.Scale * 2600.0 * (0.6 + 0.4 * %s)'%NA,'float4(float3(1.0, 0.95, 0.85) * 6.0, (1.0 - %s) * %s)'%(NA,G3))
def etape_c():
    XE='450.0 * User.Scale'
    sprite('Colonne',GLOW,2,'0.84',('0.7','0.8'),'float3(0.0, %s, 700.0 * User.Scale)'%XE,'float3(0.0, 0.0, 0.0)',
           'float2(260.0 * (1.0 - 0.6 * %s), 1700.0) * User.Scale'%NA,'float4(float3(1.0, 0.75, 0.35) * 3.0, (1.0 - %s) * %s)'%(NA,G3))
    sprite('Tessons',M+'MI_FireToon_FlammeB',16,'0.85',('0.4','0.55'),
           'float3(0.0, %s, 250.0 * User.Scale)'%XE,
           'float3(0.0, cos(%s * 6.2832), sin(%s * 6.2832) * 0.8 + 0.3) * (900.0 + 500.0 * %s) * User.Scale'%(h(1.1),h(1.1),h(2.2)),
           'float2(1.0, 2.0) * User.Scale * lerp(70.0, 130.0, %s)'%h(3.3),
           'float4(User.Color.rgb * User.Intensity, %s)'%G3,
           dyn='float4(0.0, %s, 0.0, 0.0)'%ero(0.15,0.35),grid=(8,8),
           rend={'Alignment':'VelocityAligned'})
    sprite('FeuSol',M+'MI_FireToon_FlammeA',9,'0.86',('1.0','1.3'),
           'float3((%s - 0.5) * 120.0, %s + (%s - 0.5) * 700.0 * User.Scale, 0.0)'%(h(1.9),XE,h(2.9)),
           'float3(0.0, 0.0, 0.0)',
           'float2(1.0, 2.0) * User.Scale * lerp(110.0, 190.0, %s) * saturate(%s / 0.1)'%(h(3.9),AGE),
           'float4(User.Color.rgb * User.Intensity, %s)'%G3,
           dyn='float4(0.0, %s, 0.0, 0.0)'%'saturate((Particles.NormalizedAge - 0.6) / 0.4)',grid=(8,8),
           rend={'PivotInUVSpace':{'x':0.5,'y':1.0}})
    sprite('Langue',M+'MI_FireToon_FlammeC',2,'0.9',('1.5','1.6'),
           'float3(20.0 * %s, %s + (%s - 0.5) * 120.0 * User.Scale, 0.0)'%(h(1.3),XE,h(2.4)),
           'float3(0.0, 0.0, 0.0)',
           'float2(1.0, 2.0) * User.Scale * lerp(380.0, 460.0, %s) * saturate(%s / 0.12)'%(h(3.5),AGE),
           'float4(User.Color.rgb * User.Intensity, %s)'%G3,
           dyn='float4(0.0, %s, 0.0, 0.0)'%'saturate((Particles.NormalizedAge - 0.7) / 0.3)',grid=(8,8),
           rend={'PivotInUVSpace':{'x':0.5,'y':1.0},'SortOrderHint':6})
    sprite('BraisesFinale',M+'MI_Embers_B',50,'0.9',('0.8','1.6'),
           'float3(0.0, %s + (%s - 0.5) * 300.0 * User.Scale, (50.0 + 500.0 * %s) * User.Scale)'%(XE,h(1.3),h(2.2)),
           'float3((%s - 0.5) * 200.0, (%s - 0.5) * 400.0, 120.0 + 320.0 * %s) * User.Scale'%(h(4.4),h(5.5),h(6.6)),
           'float2(1.0, 1.0) * User.Scale * lerp(14.0, 32.0, %s) * (1.0 - %s)'%(h(7.7),NA),
           'float4(float3(1.0, 0.55, 0.15) * User.Color.rgb * User.Intensity * 3.0, %s)'%G3,
           grid=(6,6),lookup='%s * 0.999'%h(8.8))
def user():
    def u(n,d,t,v): return {'name':n,'description':d,'type':{'classStructOrEnum':{'refPath':t}},'defaultValue':{'struct':{'refPath':t},'value':v}}
    call(S+'AddUserVariables',{'system':sr(T),'variablesToAdd':[
        u('User.Charge','Niveau de charge : 1 croissant au sol, 2 mur en C, 3 coup final (dragon + explosion)',FL,{'value':3.0}),
        u('User.Color','Teinte multipliee a la rampe du feu',LC,{'r':1.0,'g':1.0,'b':1.0,'a':1.0}),
        u('User.Scale','Echelle globale',FL,{'value':1.0}),
        u('User.Intensity','Eclat du feu',FL,{'value':1.0})]})
def comp():
    for _ in range(80):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:300] for x in cs['scripts'] if x['errorSummary']][:3]}
ETAPE='a'
def run():
    o={}
    if not call(A+'exists',{'path':T}):
        call(S+'CreateNiagaraSystem',{'assetName':T.split('/')[-1],'assetPath':T.rsplit('/',1)[0],'templateSystem':{'refPath':'/Niagara/DefaultAssets/DefaultSystem.DefaultSystem'}})
    if 'Fountain' in ems(): call(S+'RemoveEmitter',{'emitterToRemove':ref('Fountain')})
    if 'User.Charge' not in [u['name'] for u in call(S+'GetUserVariables',{'system':sr(T)})['userVariables']]: user()
    have=ems()
    if ETAPE=='a' and 'LameSol' not in have: etape_a()
    if ETAPE=='b' and 'Dragon' not in have: etape_b()
    if ETAPE=='c' and 'Colonne' not in have: etape_c()
    o['c']=comp(); o['ems']=ems()
    if not o['c']['err']: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
