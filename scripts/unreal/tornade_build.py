# Script execute_tool_script (2026-12-03, exercice 02) : NS_C_SandTornado, tornade de sable en boucle infinie.
# Assets : scripts/unreal/tornade_assets.py (SM_TornadoFunnel, SM_Rock_A/B, M_VFXC_SandFunnel, M_VFXC_DebrisLit) ; MI_Mist_Flux (bibliothèque).
# Principe : aucune simulation. Chaque émetteur fait UN burst au départ ; les particules vivent 3 600 s (boucle « infinie » :
# un recommencement par heure) et leur position / rotation est recalculée à chaque image à partir de l'âge et d'un hasard par particule.
#  - ColonneCoeur : entonnoir en mesh (1 500 cm), sable qui défile (2 bruits), tourne à 0,5 tour/s x SpinSpeed.
#  - ColonneVoile : 2e entonnoir plus large (x1,3) et plus transparent, tourne à 0,32 tour/s -> casse la répétition.
#  - Debris : 26 cailloux (SM_Rock_A) qui montent en spirale le long de la paroi et retombent en bas (cycle de 4,5 s).
#  - Eclats : 60 petits éclats (SM_Rock_B) plus rapides, au ras de la paroi.
#  - AnneauSol : 28 nuages de poussière (MI_Mist_Flux, brun) en anneau au sol, qui tournent lentement.
#  - AnneauPlat : l'entonnoir écrasé (x11, z 0,45) posé au sol = disque de sable en spirale, lisible de dessus.
# User : Color (teinte), Scale, SpinSpeed. Lancer avec ETAPE 'a' puis 'b' puis 'c'.
import json, time, math
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,V2,V3,V4,POS,QT='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/CoreUObject.Vector2f','/Script/CoreUObject.Vector3f','/Script/CoreUObject.Vector4f','/Script/Niagara.NiagaraPosition','/Script/CoreUObject.Quat4f'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
T='/Game/VFXCreator/Test/Exercice_02/NS_C_SandTornado'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
M='/Game/VFXCreator/Materials/'
MS='/Game/VFXCreator/Meshes/'
LIFE='3600.0'
LOOP='/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions'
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
SPIN='User.SpinSpeed'
def zq(ang): return 'float4(0.0, 0.0, sin(%s * 0.5), cos(%s * 0.5))'%(ang,ang)       # rotation autour de Z
INFO={}
def common(e,tpl,count):
    call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':TPL+tpl+'.'+tpl},'emitterName':e})
    INFO[e]=call(S+'GetStackInputData',{'stackInputRef':ref(e,EU,'EmitterState',['Loop Behavior'])})['value'].get('displayName')
    # le gabarit est en 'Once' : passer en boucle infinie (NewEnumerator0 = Infinite, vérifié en relisant la valeur)
    call(S+'SetStackInputData',{'stackInputRef':ref(e,EU,'EmitterState',['Loop Behavior']),'inputData':{'struct':{'refPath':X+'Enum'},'value':{'enum':{'refPath':LOOP},'enumName':'ENiagara_EmitterStateOptions::NewEnumerator0','displayName':'Infinite'}}})
    hl(e,EU,'EmitterState','Loop Duration',LIFE)
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Count',str(count))
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time','0.0')
    hl(e,SP,'InitializeParticle','Lifetime Min',LIFE); hl(e,SP,'InitializeParticle','Lifetime Max',LIFE)
    call(S+'SetEmitterData',{'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'bRequiresPersistentIDs':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-1500,'y':-1500,'z':-200},'max':{'x':1500,'y':1500,'z':2500},'isValid':True}})}})
def mesh(e,meshp,mat,count,upd,sort=5):
    common(e,'UpwardMeshBurst',count)
    for sc,m in ((SP,'AddVelocity'),(SP,'InitialMeshOrientation'),(UP,'GravityForce'),(UP,'UpdateMeshOrientation'),(UP,'Drag'),(UP,'ScaleColor'),(UP,'ScaleMeshSize')):
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,sc,m),'bEnabled':False})
    setp(e,SP,[('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)')])
    setp(e,UP,upd,'SolveForcesAndVelocity')
    p={'Meshes':[{'mesh':sr(MS+meshp),'scale':{'x':1,'y':1,'z':1}}],'bOverrideMaterials':True,'OverrideMaterials':[{'explicitMat':sr(M+mat)}],'bCastShadows':False,'SortOrderHint':sort}
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
def sprite(e,mat,count,upd,rend=None):
    common(e,'OmnidirectionalBurst',count)
    for m in ['ShapeLocation','AddVelocity','ScaleColor','ScaleSpriteSize','GravityForce']:
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,SP if m in ('ShapeLocation','AddVelocity') else UP,m),'bEnabled':False})
    setp(e,SP,[('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)')])
    setp(e,UP,upd,'SolveForcesAndVelocity')
    p={'Material':sr(mat),'SortOrderHint':3}; p.update(rend or {})
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
def etape_a():
    mesh('ColonneCoeur','SM_TornadoFunnel','M_VFXC_SandFunnel',1,[
        ('Particles.Position',POS,'float3(25.0 * sin(%s * 0.9), 20.0 * sin(%s * 0.7 + 1.0), 0.0) * User.Scale'%(AGE,AGE)),
        ('Particles.MeshOrientation',QT,zq('%s * %s * 3.1416'%(AGE,SPIN))),
        ('Particles.Scale',V3,'float3(8.0, 8.0, 15.0) * User.Scale'),
        ('Particles.Color',LC,'float4(User.Color.rgb, 0.85)')],sort=5)
    mesh('ColonneVoile','SM_TornadoFunnel','M_VFXC_SandFunnel',1,[
        ('Particles.Position',POS,'float3(25.0 * sin(%s * 0.9), 20.0 * sin(%s * 0.7 + 1.0), -20.0) * User.Scale'%(AGE,AGE)),
        ('Particles.MeshOrientation',QT,zq('(%s * %s * 2.0106 + 1.7)'%(AGE,SPIN))),
        ('Particles.Scale',V3,'float3(10.4, 10.4, 15.8) * User.Scale'),
        ('Particles.Color',LC,'float4(User.Color.rgb * 1.15, 0.38)')],sort=4)
def spiral(rate,rmul,radd,cyc):
    # hauteur qui monte en boucle (cycle de 'cyc' secondes), rayon qui suit l'entonnoir, angle qui tourne avec la colonne
    H='frac(%s / %s + %s)'%(AGE,cyc,h(1.3))
    R='((12.0 + 43.0 * pow(%s, 1.6)) * 8.0 * %s + %s)'%(H,rmul,radd)
    ANG='(%s * 6.2832 + %s * %s * 6.2832 * %s)'%(h(2.7),AGE,SPIN,rate)
    return H,R,ANG
def etape_b():
    H,R,ANG=spiral(0.6,1.02,40.0,'4.5')
    mesh('Debris','SM_Rock_A','M_VFXC_DebrisLit',26,[
        ('Particles.Position',POS,'float3(%s * cos(%s) + 25.0 * sin(%s * 0.9), %s * sin(%s), %s * 1450.0) * User.Scale'%(R,ANG,AGE,R,ANG,H)),
        ('Particles.MeshOrientation',QT,'normalize(float4(%s - 0.5, %s - 0.5, %s - 0.5, 0.0) * sin(%s * 2.0) + float4(0.0, 0.0, 0.0, cos(%s * 2.0)))'%(h(3.1),h(4.2),h(5.3),AGE,AGE)),
        ('Particles.Scale',V3,'float3(1.0, 1.0, 1.0) * lerp(0.55, 1.3, %s) * saturate((1.0 - %s) / 0.12) * saturate(%s / 0.05) * User.Scale'%(h(6.4),H,H)),
        ('Particles.Color',LC,'float4(float3(0.30, 0.23, 0.16) * lerp(0.7, 1.2, %s) * User.Color.rgb, 1.0)'%h(7.5))],sort=6)
    H,R,ANG=spiral(0.75,1.0,15.0,'3.2')
    mesh('Eclats','SM_Rock_B','M_VFXC_DebrisLit',60,[
        ('Particles.Position',POS,'float3(%s * cos(%s) + 25.0 * sin(%s * 0.9), %s * sin(%s), %s * 1500.0) * User.Scale'%(R,ANG,AGE,R,ANG,H)),
        ('Particles.MeshOrientation',QT,'normalize(float4(%s - 0.5, %s - 0.5, %s - 0.5, 0.0) * sin(%s * 3.0) + float4(0.0, 0.0, 0.0, cos(%s * 3.0)))'%(h(3.1),h(4.2),h(5.3),AGE,AGE)),
        ('Particles.Scale',V3,'float3(1.0, 1.0, 1.0) * lerp(0.2, 0.42, %s) * saturate((1.0 - %s) / 0.1) * User.Scale'%(h(6.4),H)),
        ('Particles.Color',LC,'float4(float3(0.55, 0.43, 0.30) * lerp(0.8, 1.2, %s) * User.Color.rgb, 1.0)'%h(7.5))],sort=6)
def etape_c():
    ANG='(%s * 6.2832 + %s * %s * 1.3)'%(h(1.1),AGE,SPIN)
    R='(lerp(300.0, 560.0, %s) + 25.0 * sin(%s * 1.7 + %s * 6.0))'%(h(2.2),AGE,h(3.3))
    sprite('AnneauSol',M+'MI_Mist_Flux',28,[
        ('Particles.Position',POS,'float3(%s * cos(%s), %s * sin(%s), lerp(15.0, 55.0, %s)) * User.Scale'%(R,ANG,R,ANG,h(4.4))),
        ('Particles.SpriteSize',V2,'float2(1.0, 1.0) * lerp(300.0, 480.0, %s) * (1.0 + 0.08 * sin(%s * 2.3 + %s * 6.0)) * User.Scale'%(h(5.5),AGE,h(6.6))),
        ('Particles.SpriteRotation',FL,'%s * 360.0 + %s * 25.0'%(h(7.7),AGE)),
        ('Particles.Color',LC,'float4(float3(0.30, 0.22, 0.15) * User.Color.rgb, 0.8)')])
    mesh('AnneauPlat','SM_TornadoFunnel','M_VFXC_SandFunnel',1,[
        ('Particles.Position',POS,'float3(0.0, 0.0, 4.0) * User.Scale'),
        ('Particles.MeshOrientation',QT,zq('%s * %s * 3.1416 * 0.7'%(AGE,SPIN))),
        ('Particles.Scale',V3,'float3(11.0, 11.0, 0.45) * User.Scale'),
        ('Particles.Color',LC,'float4(User.Color.rgb * 0.8, 0.75)')],sort=2)
def user():
    def u(n,d,t,v): return {'name':n,'description':d,'type':{'classStructOrEnum':{'refPath':t}},'defaultValue':{'struct':{'refPath':t},'value':v}}
    call(S+'AddUserVariables',{'system':sr(T),'variablesToAdd':[
        u('User.Color','Teinte du sable (multipliee)',LC,{'r':1.0,'g':1.0,'b':1.0,'a':1.0}),
        u('User.Scale','Echelle globale (1 = 15 m de haut)',FL,{'value':1.0}),
        u('User.SpinSpeed','Vitesse de rotation (1 = 0,5 tour/s pour le coeur)',FL,{'value':1.0})]})
def touch():
    for e in ems():
        t=call(S+'GetEmitterTopology',{'emitterRef':ref(e)})
        for key,sc in (('particleSpawnScript',SP),('particleUpdateScript',UP)):
            mm=[x for x in t[key]['modules'] if x.get('bIsSetParametersModule')][0]
            nm=mm['inputs'][0]['name']
            d=call(S+'GetStackInputData',{'stackInputRef':ref(e,sc,mm['moduleName'],[nm])})
            x=d['value']['hlslExpression']
            hl(e,sc,mm['moduleName'],nm,x+' '); hl(e,sc,mm['moduleName'],nm,x)
def comp():
    time.sleep(0.5)
    for _ in range(100):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    return {'err':cs['bHasErrors']}
ETAPE='a'
def run():
    o={}
    try:
        if not call(A+'exists',{'path':T}):
            call(S+'CreateNiagaraSystem',{'assetName':T.split('/')[-1],'assetPath':T.rsplit('/',1)[0],'templateSystem':{'refPath':'/Niagara/DefaultAssets/DefaultSystem.DefaultSystem'}})
        o['avant']=ems()                                     # liste des émetteurs avant tout AddEmitter
        if 'Fountain' in o['avant']: call(S+'RemoveEmitter',{'emitterToRemove':ref('Fountain')})
        if 'User.SpinSpeed' not in [u['name'] for u in call(S+'GetUserVariables',{'system':sr(T)})['userVariables']]: user()
        have=ems()
        if ETAPE=='a' and 'ColonneCoeur' not in have: etape_a()
        if ETAPE=='b' and 'Debris' not in have: etape_b()
        if ETAPE=='c' and 'AnneauSol' not in have: etape_c()
        o['loop']=INFO
        o['c0']=comp()
        touch()
    except Exception as ex: o['ex']=str(ex)[:800]
    o['c']=comp(); o['ems']=ems()
    if not o['c']['err'] and 'ex' not in o: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
