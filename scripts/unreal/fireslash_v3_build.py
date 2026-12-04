# Script execute_tool_script (2026-12-03, exercice 02) : NS_C_FireSlash_v3, slash de feu cel-shadé d'après references/slash_feu_reference.md.
# Reprend la v2 AVEC tous ses réglages finaux (croissant large incliné de 40°, dragon ×1,6 à 1 500 cm/s, etc.) et ajoute :
#  - charge 1/3 : 2e lame décalée (LameSol2) pour l'épaisseur vue de face ;
#  - charge 2  : vrai croissant VERTICAL en arche (SM_SlashArch, langues sur le bord supérieur) + traînées en arche ;
#  - flashs cel à bord net (M_VFXC_FlashCel : disque / étoile, 2 paliers, onde qui s'ouvre) au lieu des lueurs floues ;
#  - colonne de lumière cel ; éclats opaques en crocs (MI_FireToon_Shard) projetés en rayons ;
#  - grandes langues irrégulières au sol (MI_FireToon_Tongue, tailles et rotations variées, images tenues à 6 i/s) ;
#  - fumée sombre cel (MI_FireToon_Smoke) qui monte après l'explosion.
# Assets requis : scripts/unreal/fireslash_v3_assets.py (textures, MI, SM_SlashArch, M_VFXC_FlashCel), feu_toon_materiaux.py,
#                 MI_FireToon_SmokeB (T_SmokeToon_B_4x4 de scripts/fumee_toon_b.py, importée comme les autres),
#                 SM_SlashCrescent_Wide (scripts/swoosh_obj.py 0.7 SM_SlashCrescent_Wide).
# Lancer avec ETAPE = 'a', puis 'b', puis 'c' (chaque étape compile et enregistre). Temps en secondes absolues depuis l'activation.
import json, time
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,V2,V3,V4,POS,QT='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/CoreUObject.Vector2f','/Script/CoreUObject.Vector3f','/Script/CoreUObject.Vector4f','/Script/Niagara.NiagaraPosition','/Script/CoreUObject.Quat4f'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
T='/Game/VFXCreator/Test/Exercice_02/NS_C_FireSlash_v3'
LOOP='/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
M='/Game/VFXCreator/Materials/'
FLASH=M+'M_VFXC_FlashCel'
WIDE='/Game/VFXCreator/Meshes/SM_SlashCrescent_Wide'
ARCH='/Game/VFXCreator/Meshes/SM_SlashArch'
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
XE='450.0 * User.Scale'                                   # centre de l'explosion (charge 3)
def common(e,tpl,count,t0,life):
    call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':TPL+tpl+'.'+tpl},'emitterName':e})
    call(S+'SetStackInputData',{'stackInputRef':ref(e,EU,'EmitterState',['Loop Behavior']),'inputData':{'struct':{'refPath':X+'Enum'},'value':{'enum':{'refPath':LOOP},'enumName':'ENiagara_EmitterStateOptions::NewEnumerator1','displayName':'Once'}}})
    hl(e,EU,'EmitterState','Loop Duration','3.0')
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Count',str(count))
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time',t0)
    hl(e,SP,'InitializeParticle','Lifetime Min',life[0]); hl(e,SP,'InitializeParticle','Lifetime Max',life[1])
    call(S+'SetEmitterData',{'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'bRequiresPersistentIDs':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-2000,'y':-2500,'z':-300},'max':{'x':2000,'y':2500,'z':3000},'isValid':True}})}})
def mesh(e,meshp,count,t0,life,pos,scale,quat,dyn,col,sort=6):
    common(e,'UpwardMeshBurst',count,t0,life)
    for sc,m in ((SP,'AddVelocity'),(SP,'InitialMeshOrientation'),(UP,'GravityForce'),(UP,'UpdateMeshOrientation'),(UP,'Drag'),(UP,'ScaleColor'),(UP,'ScaleMeshSize')):
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,sc,m),'bEnabled':False})
    setp(e,SP,[('Particles.Position',POS,pos),('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)'),('Particles.MeshOrientation',QT,quat)])
    setp(e,UP,[('Particles.Scale',V3,scale),('Particles.DynamicMaterialParameter',V4,dyn),('Particles.Color',LC,col)],'SolveForcesAndVelocity')
    p={'Meshes':[{'mesh':sr(meshp),'scale':{'x':1,'y':1,'z':1}}],'bOverrideMaterials':True,'OverrideMaterials':[{'explicitMat':sr(M+'M_VFXC_FireToonMesh')}],'bCastShadows':False,'SortOrderHint':sort}
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
def sprite(e,mat,count,t0,life,pos,vel,size,col,dyn=None,grid=None,lookup=None,grav=False,rend=None,rot='0.0'):
    common(e,'OmnidirectionalBurst',count,t0,life)
    for m in ['ShapeLocation','AddVelocity','ScaleColor','ScaleSpriteSize']+([] if grav else ['GravityForce']):
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,SP if m in ('ShapeLocation','AddVelocity') else UP,m),'bEnabled':False})
    val(e,SP,'InitializeParticle','Sprite Rotation Angle Max',FL,{'value':0.0})
    setp(e,SP,[('Particles.Position',POS,pos),('Particles.Velocity',V3,vel),('Particles.SpriteRotation',FL,rot)])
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
TQ='float4(0.0, 0.4226, 0.0, 0.9063)'      # croissant couché puis relevé de 40° (lisible de face comme de dessus)
TQ2='float4(0.0, 0.5150, 0.0, 0.8572)'     # 2e lame : relevée de 28°
ID='float4(0.0, 0.0, 0.0, 1.0)'
HELD='frac(floor(%s * 6.0) * 0.37 + %s) * 0.999'%(AGE,h(8.3))   # image tenue, change 6 fois par seconde (style anime)
def etape_a():
    R1='(600.0 * User.Scale * (1.0 + 0.3 * %s))'%G3
    mesh('LameSol',WIDE,1,'0.0',('0.55','0.55'),'float3(0.0, 0.0, 70.0 * User.Scale)',
         'float3(%s, -1.0 * %s, %s) / 100.0'%(R1,R1,R1),TQ,
         'float4(%s / 0.15, %s, 0.0, 0.0)'%(AGE,ero(0.15,0.32)),
         'float4(User.Color.rgb * User.Intensity, %s + %s)'%(G1,G3))
    mesh('LameSol2',WIDE,1,'0.03',('0.5','0.5'),'float3(-120.0, 0.0, 220.0 * User.Scale)',
         'float3(%s, -1.0 * %s, %s) * 0.82 / 100.0'%(R1,R1,R1),TQ2,
         'float4(%s / 0.15, %s, 0.0, 0.0)'%(AGE,ero(0.12,0.3)),
         'float4(float3(1.0, 0.55, 0.35) * User.Color.rgb * User.Intensity, %s + %s)'%(G1,G3),sort=5)
    R2='(620.0 * User.Scale)'
    mesh('MurC',ARCH,1,'0.0',('0.5','0.5'),'float3(0.0, 0.0, 0.0)',
         'float3(1.0, 1.0, 1.15) * %s / 100.0'%R2,ID,
         'float4(%s / 0.14, %s, 0.0, 0.0)'%(AGE,ero(0.16,0.3)),
         'float4(User.Color.rgb * User.Intensity, %s)'%G2)
    mesh('TraineesC',ARCH,2,'0.1',('0.38','0.42'),'float3(50.0 * %s - 20.0, 0.0, 15.0 * %s * User.Scale)'%(h(1.7),h(2.3)),
         'float3(1.0, 1.0, 1.15) * (650.0 + 90.0 * %s) * User.Scale / 100.0'%h(3.1),ID,
         'float4(1.2, 0.55 + 0.4 * %s, 0.0, 0.0)'%ero(0.0,0.4),
         'float4(float3(1.0, 0.35, 0.15) * User.Color.rgb * User.Intensity, %s)'%G2,sort=4)
    mesh('Trainees',WIDE,3,'0.1',('0.4','0.45'),'float3(30.0 * %s, 0.0, (70.0 + 80.0 * %s) * User.Scale)'%(h(1.7),h(2.3)),
         'float3(1.0, -1.0, 1.0) * (480.0 + 140.0 * %s) * User.Scale / 100.0'%h(3.1),TQ,
         'float4(1.2, 0.55 + 0.4 * %s, 0.0, 0.0)'%ero(0.0,0.4),
         'float4(float3(1.0, 0.35, 0.15) * User.Color.rgb * User.Intensity, %s + %s)'%(G1,G3),sort=4)
    sprite('Braises',M+'MI_Embers_B',40,'0.08',('0.5','0.9'),
           'float3(0.0, (%s - 0.5) * 520.0, (60.0 + 160.0 * %s + 300.0 * %s * %s) * User.Scale)'%(h(1.3),G2,G3,h(2.2)),
           'float3((%s - 0.5) * 200.0, (%s - 0.5) * 500.0, 150.0 + 350.0 * %s) * User.Scale'%(h(4.4),h(5.5),h(6.6)),
           'float2(1.0, 1.0) * User.Scale * lerp(14.0, 34.0, %s) * (1.0 - %s)'%(h(7.7),NA),
           'float4(float3(1.0, 0.55, 0.15) * User.Color.rgb * User.Intensity * 3.0, step(%s, 0.34 * %s + 0.34))'%(h(9.9),CH),
           grid=(6,6),lookup='%s * 0.999'%h(8.8))
def etape_b():
    # flash du balayage : étoile cel qui s'ouvre en anneau
    sprite('Flash1',FLASH,1,'0.1',('0.12','0.12'),'float3(-60.0, 0.0, 130.0 * User.Scale)','float3(0.0, 0.0, 0.0)',
           'float2(1.0, 1.0) * User.Scale * 520.0 * (0.6 + %s)'%NA,'float4(User.Color.rgb, %s)'%G3,
           dyn='float4(0.0, %s * 0.9, 1.0, 0.0)'%NA,rend={'SortOrderHint':8})
    for e,mat,dl,off,sz,tint in (('Dragon',M+'MI_FireToon_DragonA',0.30,0.0,740.0,'1.0, 1.0, 1.0'),
                                  ('DragonCouche',M+'MI_FireToon_DragonB',0.33,-90.0,860.0,'1.0, 0.55, 0.4'),
                                  ('DragonEclats',M+'MI_FireToon_DragonA',0.36,-200.0,600.0,'1.0, 0.4, 0.25')):
        sprite(e,mat,1,str(dl),('0.55','0.55'),
               'float3(-60.0 * %s, (-520.0 + %s) * User.Scale, 260.0 * User.Scale)'%(1.0 if e=='Dragon' else 0.0,off),
               'float3(0.0, 1500.0, 40.0) * User.Scale',
               'float2(1.0, 1.0) * User.Scale * %s * (0.85 + 0.15 * saturate(%s / 0.08))'%(sz,AGE),
               'float4(float3(%s) * User.Color.rgb * User.Intensity, %s)'%(tint,G3),
               dyn='float4(0.0, max(1.0 - %s / 0.07, %s), 0.0, 0.0)'%(AGE,ero(0.42,0.13)),
               rend={'SortOrderHint':7 if e=='Dragon' else 6})
    # impact : disque blanc plein (0,1 s) + grande étoile qui s'ouvre en onde (0,16 s)
    sprite('Flash2',FLASH,1,'0.82',('0.16','0.16'),'float3(-250.0, %s, 300.0 * User.Scale)'%XE,'float3(0.0, 0.0, 0.0)',
           'float2(1.0, 1.0) * User.Scale * 3400.0 * (0.5 + 0.5 * %s)'%NA,'float4(User.Color.rgb, %s)'%G3,
           dyn='float4(0.0, pow(%s, 0.7), 1.0, 0.0)'%NA,rend={'SortOrderHint':9})
    sprite('Flash2Coeur',FLASH,1,'0.82',('0.1','0.1'),'float3(-260.0, %s, 300.0 * User.Scale)'%XE,'float3(0.0, 0.0, 0.0)',
           'float2(1.0, 1.0) * User.Scale * 1500.0 * (1.0 - 0.5 * %s)'%NA,'float4(float3(1.0, 1.0, 1.0) * User.Color.rgb, %s)'%G3,
           dyn='float4(0.0, 0.0, 0.0, 0.0)',rend={'SortOrderHint':10})
def etape_c():
    sprite('Colonne',FLASH,1,'0.84',('0.6','0.6'),'float3(-30.0, %s, 1100.0 * User.Scale)'%XE,'float3(0.0, 0.0, 0.0)',
           'float2(460.0 * (1.0 - 0.85 * %s), 2300.0 * (1.0 + 0.2 * %s)) * User.Scale'%(NA,NA),'float4(User.Color.rgb, %s)'%G3,
           dyn='float4(0.0, 0.0, 0.0, 0.0)',rend={'SortOrderHint':7,'Alignment':'CustomAlignment'})
    setp('Colonne',SP,[('Particles.SpriteAlignment',V3,'float3(0.0, 0.0, 1.0)')])   # colonne verticale, ne se couche pas vue de dessus
    sprite('Tessons',M+'MI_FireToon_Shard',14,'0.84',('0.45','0.6'),
           'float3(-150.0, %s, 220.0 * User.Scale)'%XE,
           'float3((%s - 0.5) * 0.8, cos(%s * 6.2832), sin(%s * 6.2832) * 0.8 + 0.35) * (1500.0 + 700.0 * %s) * User.Scale'%(h(4.1),h(1.1),h(1.1),h(2.2)),
           'float2(0.8, 1.2) * User.Scale * lerp(300.0, 480.0, %s)'%h(3.3),
           'float4(User.Color.rgb * User.Intensity, %s)'%G3,
           dyn='float4(0.0, %s, 0.0, 0.0)'%ero(0.2,0.35),grid=(4,4),lookup='%s * 0.999'%h(8.8),grav=True,
           rend={'Alignment':'VelocityAligned','SortOrderHint':8})
    sprite('LanguesSol',M+'MI_FireToon_Tongue',5,'0.86',('0.9','1.2'),
           'float3((%s - 0.5) * 250.0, %s + (%s - 0.5) * 900.0 * User.Scale, 0.0)'%(h(1.9),XE,h(2.9)),
           'float3(0.0, 0.0, 0.0)',
           'float2(0.9, 1.0) * User.Scale * lerp(380.0, 700.0, %s) * saturate(%s / 0.08)'%(h(3.9),AGE),
           'float4(User.Color.rgb * User.Intensity, %s)'%G3,
           dyn='float4(0.0, saturate((Particles.NormalizedAge - 0.55) / 0.45), 0.0, 0.0)',grid=(4,4),lookup=HELD,
           rend={'PivotInUVSpace':{'x':0.5,'y':1.0}},rot='(%s - 0.5) * 30.0'%h(5.1))
    sprite('Langue',M+'MI_FireToon_Tongue',1,'0.9',('1.55','1.55'),
           'float3(-20.0, %s, 0.0)'%XE,'float3(0.0, 0.0, 0.0)',
           'float2(0.85, 1.0) * User.Scale * 1300.0 * saturate(%s / 0.12)'%AGE,
           'float4(User.Color.rgb * User.Intensity, %s)'%G3,
           dyn='float4(0.0, saturate((Particles.NormalizedAge - 0.7) / 0.3), 0.0, 0.0)',grid=(4,4),
           lookup='frac(floor(%s * 5.0) * 0.37 + 0.11) * 0.999'%AGE,
           rend={'PivotInUVSpace':{'x':0.5,'y':1.0},'SortOrderHint':6})
    sprite('Fumee',M+'MI_FireToon_SmokeB',6,'0.95',('1.0','1.4'),
           'float3(80.0 + (%s - 0.5) * 300.0, %s + (%s - 0.5) * 600.0 * User.Scale, (250.0 + 300.0 * %s) * User.Scale)'%(h(1.4),XE,h(2.5),h(3.6)),
           'float3(0.0, (%s - 0.5) * 120.0, 180.0 + 120.0 * %s) * User.Scale'%(h(4.7),h(5.8)),
           'float2(1.0, 1.0) * User.Scale * lerp(380.0, 600.0, %s) * (0.7 + 0.6 * %s)'%(h(6.9),NA),
           'float4(0.055, 0.057, 0.075, %s * (1.0 - saturate((Particles.NormalizedAge - 0.55) / 0.45)))'%G3,
           dyn='float4(0.0, 0.0, 0.0, 0.0)',grid=(4,4),lookup='%s * 0.999'%h(8.8),
           rend={'SortOrderHint':3},rot='(%s - 0.5) * 360.0'%h(7.3))
    sprite('BraisesFinale',M+'MI_Embers_B',50,'0.9',('0.8','1.6'),
           'float3(0.0, %s + (%s - 0.5) * 300.0 * User.Scale, (50.0 + 500.0 * %s) * User.Scale)'%(XE,h(1.3),h(2.2)),
           'float3((%s - 0.5) * 200.0, (%s - 0.5) * 400.0, 120.0 + 320.0 * %s) * User.Scale'%(h(4.4),h(5.5),h(6.6)),
           'float2(1.0, 1.0) * User.Scale * lerp(14.0, 32.0, %s) * (1.0 - %s)'%(h(7.7),NA),
           'float4(float3(1.0, 0.55, 0.15) * User.Color.rgb * User.Intensity * 3.0, %s)'%G3,
           grid=(6,6),lookup='%s * 0.999'%h(8.8))
def user():
    def u(n,d,t,v): return {'name':n,'description':d,'type':{'classStructOrEnum':{'refPath':t}},'defaultValue':{'struct':{'refPath':t},'value':v}}
    call(S+'AddUserVariables',{'system':sr(T),'variablesToAdd':[
        u('User.Charge','Niveau de charge : 1 croissant au sol, 2 arche de feu dressee, 3 coup final (dragon + explosion)',FL,{'value':3.0}),
        u('User.Color','Teinte multipliee a la rampe du feu',LC,{'r':1.0,'g':1.0,'b':1.0,'a':1.0}),
        u('User.Scale','Echelle globale',FL,{'value':1.0}),
        u('User.Intensity','Eclat du feu',FL,{'value':1.0})]})
def comp():
    time.sleep(0.5)
    for _ in range(100):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:300] for x in cs['scripts'] if x['errorSummary']][:3]}
def touch():
    # le runtime garde des scripts périmés après une construction par MCP (les portes User.Charge restaient figées) :
    # réécrire une expression par script de particules force la recompilation.
    for e in ems():
        t=call(S+'GetEmitterTopology',{'emitterRef':ref(e)})
        for key,sc in (('particleSpawnScript',SP),('particleUpdateScript',UP)):
            mm=[x for x in t[key]['modules'] if x.get('bIsSetParametersModule')][0]
            nm=mm['inputs'][0]['name']
            d=call(S+'GetStackInputData',{'stackInputRef':ref(e,sc,mm['moduleName'],[nm])})
            x=d['value']['hlslExpression'] if 'value' in d else d['inputData']['value']['hlslExpression']
            hl(e,sc,mm['moduleName'],nm,x+' '); hl(e,sc,mm['moduleName'],nm,x)
ETAPE='a'
def run():
    o={}
    try:
        if not call(A+'exists',{'path':T}):
            call(S+'CreateNiagaraSystem',{'assetName':T.split('/')[-1],'assetPath':T.rsplit('/',1)[0],'templateSystem':{'refPath':'/Niagara/DefaultAssets/DefaultSystem.DefaultSystem'}})
        if 'Fountain' in ems(): call(S+'RemoveEmitter',{'emitterToRemove':ref('Fountain')})
        if 'User.Charge' not in [u['name'] for u in call(S+'GetUserVariables',{'system':sr(T)})['userVariables']]: user()
        have=ems()
        if ETAPE=='a' and 'LameSol' not in have: etape_a()
        if ETAPE=='b' and 'Dragon' not in have: etape_b()
        if ETAPE=='c' and 'Colonne' not in have: etape_c()
        touch()
    except Exception as ex: o['ex']=str(ex)[:800]
    o['c']=comp(); o['ems']=ems()
    if not o['c']['err'] and 'ex' not in o: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
