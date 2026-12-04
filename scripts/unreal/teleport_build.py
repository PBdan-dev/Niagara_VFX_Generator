# Script execute_tool_script (2026-12-03, exercice 02) : NS_C_Teleport (une fois, ~2,4 s).
# User.TargetPosition (Vector, décalage local depuis l'origine du système) commande VRAIMENT l'arrivée : toutes les
# positions d'arrivée sont calculées à partir de lui à chaque image (aucune simulation).
#  - Corps : 220 points de lumière en forme de silhouette (capsule 180 cm) au départ ; ils se détachent de bas en haut
#    (0,3 -> 0,9 s), volent en arc vers la cible avec un écart latéral, et reforment la silhouette à l'arrivée puis s'éteignent.
#  - Etincelles : 50 étincelles alignées sur la vitesse qui jaillissent du corps pendant la dissolution (balistique calculée).
#  - AnneauDepart : anneau au sol au départ (0,25 s), qui s'élargit et s'efface.
#  - Convergence : 60 points qui spiralent vers la cible depuis 3,5 m (0,8 -> 1,7 s).
#  - Colonne : colonne de lumière verticale à la cible (0,95 -> 1,85 s), s'ouvre puis se referme.
#  - AnneauArrivee : anneau au sol à la cible (1,05 s), qui s'élargit et s'efface.
# User : TargetPosition, Scale. Lancer avec ETAPE 'a' (Corps, Etincelles, AnneauDepart) puis 'b' (le reste).
import json, time
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,V2,V3,V4,POS,QT='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/CoreUObject.Vector2f','/Script/CoreUObject.Vector3f','/Script/CoreUObject.Vector4f','/Script/Niagara.NiagaraPosition','/Script/CoreUObject.Quat4f'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
T='/Game/VFXCreator/Test/Exercice_02/NS_C_Teleport'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
M='/Game/VFXCreator/Materials/'
# tout en flash cel froid : les additifs (MI_V2_Ember_Flux, MI_Shockwave_Flux_Additive) disparaissaient sur le désert clair,
# et MI_Column_Grad restait couché. D.y = trou (anneau), D.z = étoile ; DynParam toujours écrit explicitement.
DOT=SPARK=RING=COL=M+'M_VFXC_FlashCelCold'
D0='float4(0.0, 0.0, 0.0, 0.0)'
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
AGE='Particles.Age'
TG='User.TargetPosition'
def sprite(e,mat,count,life,upd,rend=None,sort=3):
    call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':TPL+'OmnidirectionalBurst.OmnidirectionalBurst'},'emitterName':e})
    hl(e,EU,'EmitterState','Loop Duration','3.0')
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Count',str(count))
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time','0.0')
    hl(e,SP,'InitializeParticle','Lifetime Min',life); hl(e,SP,'InitializeParticle','Lifetime Max',life)
    call(S+'SetEmitterData',{'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'bRequiresPersistentIDs':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-3000,'y':-3000,'z':-300},'max':{'x':3000,'y':3000,'z':2000},'isValid':True}})}})
    for m in ['ShapeLocation','AddVelocity','ScaleColor','ScaleSpriteSize','GravityForce']:
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,SP if m in ('ShapeLocation','AddVelocity') else UP,m),'bEnabled':False})
    setp(e,SP,[('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)')])
    setp(e,UP,upd,'SolveForcesAndVelocity')
    p={'Material':sr(mat),'SortOrderHint':sort}; p.update(rend or {})
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
# silhouette : capsule, plus étroite en haut (tête) ; P0 = position de départ, PT = même point dans la silhouette à la cible
def body():
    a='(%s * 6.2832)'%h(1.1); z='(%s * 180.0)'%h(3.3)
    r='(38.0 * sqrt(%s) * (%s > 145.0 ? 0.55 : (%s > 125.0 ? 0.35 : 1.0)))'%(h(2.2),z,z)
    P0='float3(%s * cos(%s), %s * sin(%s), %s)'%(r,a,r,a,z)
    return a,z,r,P0
SIDE='cross(normalize(float3(%s.x, %s.y, 0.0) + float3(0.001, 0.0, 0.0)), float3(0.0, 0.0, 1.0))'%(TG,TG)
def etape_a():
    a,z,r,P0=body()
    TS='(0.3 + 0.5 * %s / 180.0 + 0.08 * %s)'%(z,h(4.4))
    DUR='lerp(0.6, 0.9, %s)'%h(5.5)
    U='saturate((%s - %s) / %s)'%(AGE,TS,DUR)
    E='(%s * %s * (3.0 - 2.0 * %s))'%(U,U,U)
    PT='(%s + %s)'%(TG,P0)
    OFF='(float3(0.0, 0.0, sin(%s * 3.1416) * lerp(120.0, 320.0, %s)) + %s * sin(%s * 3.1416) * lerp(-180.0, 180.0, %s))'%(U,h(6.6),SIDE,U,h(7.7))
    SHIM='float3(0.0, 0.0, sin(%s * 30.0 + %s * 6.0) * 2.0)'%(AGE,h(8.8))
    FADE='(saturate(%s / 0.15) * (1.0 - saturate((%s - %s - %s - 0.15) / 0.35)))'%(AGE,AGE,TS,DUR)
    sprite('Corps',DOT,220,'2.4',[
        ('Particles.Position',POS,'(lerp(%s, %s, %s) + %s + %s) * User.Scale'%(P0,PT,E,OFF,SHIM)),
        ('Particles.SpriteSize',V2,'float2(1.0, 1.0) * lerp(14.0, 22.0, %s) * (1.0 + 0.6 * sin(%s * 3.1416)) * User.Scale'%(h(9.9),U)),
        ('Particles.Color',LC,'float4(lerp(float3(0.35, 0.85, 1.0), float3(0.6, 0.45, 1.0), sin(%s * 3.1416)), %s)'%(U,FADE)),
        ('Particles.DynamicMaterialParameter',V4,D0)],sort=6)
    # étincelles : naissent pendant la dissolution, trajectoire balistique calculée (pas de simulation)
    T0='(0.3 + 0.55 * %s)'%h(1.4)
    TT='(%s - %s)'%(AGE,T0)
    V='float3((%s - 0.5) * 500.0, (%s - 0.5) * 500.0, lerp(150.0, 520.0, %s))'%(h(2.5),h(3.6),h(4.7))
    sprite('Etincelles',SPARK,50,'2.4',[
        ('Particles.Position',POS,'(float3(0.0, 0.0, %s * 180.0) + %s * max(%s, 0.0) + float3(0.0, 0.0, -490.0) * max(%s, 0.0) * max(%s, 0.0)) * User.Scale'%(h(5.8),V,TT,TT,TT)),
        ('Particles.Velocity',V3,'%s + float3(0.0, 0.0, -980.0) * max(%s, 0.0)'%(V,TT)),
        ('Particles.SpriteSize',V2,'float2(7.0, 55.0) * step(0.0, %s) * (1.0 - saturate(%s / 0.5)) * User.Scale'%(TT,TT)),
        ('Particles.Color',LC,'float4(0.4, 0.9, 1.0, 1.0)'),
        ('Particles.DynamicMaterialParameter',V4,D0)],{'Alignment':'VelocityAligned'},sort=7)
    U2='saturate((%s - 0.25) / 0.55)'%AGE
    sprite('AnneauDepart',RING,1,'2.4',[
        ('Particles.Position',POS,'float3(0.0, 0.0, 4.0) * User.Scale'),
        ('Particles.SpriteFacing',V3,'float3(0.0, 0.0, 1.0)'),
        ('Particles.SpriteSize',V2,'float2(1.0, 1.0) * lerp(80.0, 520.0, %s) * step(0.25, %s) * User.Scale'%(U2,AGE)),
        ('Particles.Color',LC,'float4(0.35, 0.85, 1.0, 1.0 - %s)'%U2),
        ('Particles.DynamicMaterialParameter',V4,'float4(0.0, lerp(0.75, 0.93, %s), 0.0, 0.0)'%U2)],{'FacingMode':'CustomFacingVector'},sort=2)
def etape_b():
    TS='(0.8 + 0.4 * %s)'%h(1.2)
    U='saturate((%s - %s) / 0.5)'%(AGE,TS)
    E='(%s * %s * (3.0 - 2.0 * %s))'%(U,U,U)
    R='(350.0 * (1.0 - %s))'%E
    TH='(%s * 6.2832 + %s * 3.0)'%(h(2.3),E)
    Z='(lerp(20.0, 250.0, %s) * (1.0 - %s) + %s * lerp(50.0, 180.0, %s))'%(h(3.4),E,E,h(4.5))
    sprite('Convergence',DOT,60,'2.4',[
        ('Particles.Position',POS,'(%s + float3(%s * cos(%s), %s * sin(%s), %s)) * User.Scale'%(TG,R,TH,R,TH,Z)),
        ('Particles.SpriteSize',V2,'float2(1.0, 1.0) * lerp(14.0, 22.0, %s) * step(%s, %s) * (1.0 - step(1.0, %s)) * User.Scale'%(h(5.6),TS,AGE,U)),
        ('Particles.Color',LC,'float4(0.35, 0.85, 1.0, 1.0)'),
        ('Particles.DynamicMaterialParameter',V4,D0)],sort=6)
    UC='saturate((%s - 0.95) / 0.9)'%AGE
    sprite('Colonne',COL,1,'2.4',[
        ('Particles.Position',POS,'(%s + float3(0.0, 0.0, 0.0)) * User.Scale'%TG),
        ('Particles.Velocity',V3,'float3(0.0, 0.0, 1.0)'),   # colonne : sprite aligné sur cette vitesse verticale
        ('Particles.SpriteSize',V2,'float2(lerp(60.0, 220.0, saturate(%s * 3.0)) * sin(%s * 3.1416), 1100.0 * saturate(%s * 5.0)) * User.Scale'%(UC,UC,UC)),
        ('Particles.Color',LC,'float4(0.5, 0.9, 1.0, 0.9)'),
        ('Particles.DynamicMaterialParameter',V4,D0)],{'Alignment':'VelocityAligned','PivotInUVSpace':{'x':0.5,'y':1.0}},sort=5)
    U2='saturate((%s - 1.05) / 0.6)'%AGE
    sprite('AnneauArrivee',RING,1,'2.4',[
        ('Particles.Position',POS,'(%s + float3(0.0, 0.0, 4.0)) * User.Scale'%TG),
        ('Particles.SpriteFacing',V3,'float3(0.0, 0.0, 1.0)'),
        ('Particles.SpriteSize',V2,'float2(1.0, 1.0) * lerp(100.0, 620.0, %s) * step(1.05, %s) * User.Scale'%(U2,AGE)),
        ('Particles.Color',LC,'float4(0.35, 0.85, 1.0, 1.0 - %s)'%U2),
        ('Particles.DynamicMaterialParameter',V4,'float4(0.0, lerp(0.75, 0.93, %s), 0.0, 0.0)'%U2)],{'FacingMode':'CustomFacingVector'},sort=2)
def user():
    call(S+'AddUserVariables',{'system':sr(T),'variablesToAdd':[
        {'name':'User.TargetPosition','description':'Point d arrivee (decalage local, cm)','type':{'classStructOrEnum':{'refPath':V3}},'defaultValue':{'struct':{'refPath':V3},'value':{'x':900.0,'y':300.0,'z':0.0}}},
        {'name':'User.Scale','description':'Echelle globale','type':{'classStructOrEnum':{'refPath':FL}},'defaultValue':{'struct':{'refPath':FL},'value':{'value':1.0}}}]})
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
        if 'User.TargetPosition' not in [u['name'] for u in call(S+'GetUserVariables',{'system':sr(T)})['userVariables']]: user()
        have=ems()
        if ETAPE=='a' and 'Corps' not in have: etape_a()
        if ETAPE=='b' and 'Colonne' not in have: etape_b()
        o['c0']=comp()
        touch()
    except Exception as ex: o['ex']=str(ex)[:800]
    o['err']=comp(); o['ems']=ems()
    if not o['err'] and 'ex' not in o: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
