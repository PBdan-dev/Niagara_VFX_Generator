# Script execute_tool_script (2026-12-03, exercice 02) : NS_C_FireSlash, slash de feu à 3 niveaux (User.Charge 1/2/3).
# ETAPE 1 : système, User Parameters, Flash, Flammes (arc principal), Langues, Flammes2 (arc croisé, Charge >= 2)
# ETAPE 2 : Braises, Dragon (Charge = 3, flipbook T_DragonHead), SouffleDragon (traînée de flammes du dragon)
# Le croissant est dans le plan Y-Z (face à une caméra qui regarde +X), bombé vers +X ; balayage de gauche à droite.
import json, time
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,V3,V2,POS='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/CoreUObject.Vector3f','/Script/CoreUObject.Vector2f','/Script/Niagara.NiagaraPosition'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
T='/Game/VFXCreator/Test/Exercice_02/NS_C_FireSlash'
LOOP='/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
MAT='/Game/VFXCreator/Materials/'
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
def touch(e):
    t=call(S+'GetEmitterTopology',{'emitterRef':ref(e)})
    for key,sc in (('particleSpawnScript',SP),('particleUpdateScript',UP)):
        done=False
        for m in t[key]['modules']:
            for i in m.get('inputs',[]):
                r=ref(e,sc,m['moduleName'],[i['name']])
                try: d=call(S+'GetStackInputData',{'stackInputRef':r})
                except Exception: continue
                v=d.get('value') if isinstance(d,dict) else None
                if isinstance(v,dict) and 'hlslExpression' in v:
                    x=v['hlslExpression']
                    v['hlslExpression']=x+' '; call(S+'SetStackInputData',{'stackInputRef':r,'inputData':d})
                    v['hlslExpression']=x; call(S+'SetStackInputData',{'stackInputRef':r,'inputData':d})
                    done=True; break
            if done: break
def comp():
    for _ in range(60):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:300] for x in cs['scripts'] if x['errorSummary']][:3]}
NA='saturate(Particles.NormalizedAge)'
I='(Particles.UniqueID * 1.0)'
CH='clamp(User.Charge, 1.0, 3.0)'
R='(230.0 * User.Scale * (0.85 + 0.25 * %s))'%CH
Z0='(160.0 * User.Scale)'
LT='User.LifeTime'
def layer(e,mat,grid,count,t0,life,spawn,update,lookup,grav=False,extra_r=None,tpl='OmnidirectionalBurst',blend=False):
    call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':TPL+tpl+'.'+tpl},'emitterName':e})
    call(S+'SetStackInputData',{'stackInputRef':ref(e,EU,'EmitterState',['Loop Behavior']),'inputData':{'struct':{'refPath':X+'Enum'},'value':{'enum':{'refPath':LOOP},'enumName':'ENiagara_EmitterStateOptions::NewEnumerator1','displayName':'Once'}}})
    hl(e,EU,'EmitterState','Loop Duration','%s * 1.4'%LT)
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Count',str(count))
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time',t0)
    for m in ['ShapeLocation','AddVelocity','ScaleColor','ScaleSpriteSize']+([] if grav else ['GravityForce']):
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,SP if m in ('ShapeLocation','AddVelocity') else UP,m),'bEnabled':False})
    hl(e,SP,'InitializeParticle','Lifetime Min',life[0]); hl(e,SP,'InitializeParticle','Lifetime Max',life[1])
    val(e,SP,'InitializeParticle','Sprite Rotation Angle Max',FL,{'value':0.0})
    setp(e,SP,spawn)
    setp(e,UP,update,'SolveForcesAndVelocity')
    if grid:
        call(S+'AddModule',{'moduleLocationRef':ref(e,UP,'SolveForcesAndVelocity'),'moduleAsset':{'refPath':'/Niagara/Modules/Update/SubUV/SubUVAnimation.SubUVAnimation'}})
        val(e,UP,'SubUVAnimation','Number Of Frames',FL,{'value':float(grid[0]*grid[1])})
        hl(e,UP,'SubUVAnimation','SubUV Lookup Index',lookup)
    p={'Material':sr(mat),'Alignment':'Unaligned','FacingMode':'FaceCamera','SortOrderHint':5}
    if grid: p.update({'SubImageSize':{'x':grid[0],'y':grid[1]},'bSubImageBlend':blend})
    p.update(extra_r or {})
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
    call(S+'SetEmitterData',{'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'bRequiresPersistentIDs':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-1200,'y':-1500,'z':-200},'max':{'x':1500,'y':2000,'z':1500},'isValid':True}})}})
def arc(e,mat,n,sign,delay0,gate,szmin,szmax,vz,glow):
    u='(%s / %d.0)'%(I,n-1)
    phi='((%s * 2.0 - 1.0) * 1.31 + 0.08 * (%s - 0.5))'%(u,h(7.7))
    pos='float3(0.35 * %s * cos(%s), %s * sin(%s), %s %s 0.45 * %s * sin(%s)) + (float3(%s, %s, %s) - 0.5) * 40.0 * User.Scale'%(R,phi,R,phi,Z0,'-' if sign>0 else '+',R,phi,h(1.3),h(2.9),h(4.1))
    d='(%s + 0.16 * %s * %s)'%(delay0,LT,u)
    g='saturate((Particles.Age - Particles.FsD) / 0.05)'
    fade='(1.0 - saturate((%s - 0.55) / 0.45))'%NA
    w='(User.Scale * lerp(%s, %s, %s) * (0.8 + 0.25 * %s) * (0.55 + 0.45 * %s) * (1.0 - 0.5 * saturate((%s - 0.5) / 0.5)))'%(szmin,szmax,h(5.3),CH,g,NA)
    layer(e,mat,(8,8),n,'0.0',('%s * 0.85'%LT,'%s'%LT),
          [('Particles.Position',POS,pos),('Particles.Velocity',V3,'float3(0.0, 0.0, %s + 40.0 * %s) * User.Scale'%(vz,h(6.1))),('Particles.FsD',FL,d)],
          [('Particles.SpriteSize',V2,'float2(1.0, 2.0) * %s * step(Particles.FsD, Particles.Age)'%w),
           ('Particles.Color',LC,'float4(User.Color.rgb * User.Intensity * %s * (0.8 + 0.2 * %s), %s * %s * %s)'%(glow,CH,g,fade,gate))],
          'frac(Particles.Age * 0.33 + %s) * 0.999'%h(8.3))
def user():
    def u(n,d,t,v): return {'name':n,'description':d,'type':{'classStructOrEnum':{'refPath':t}},'defaultValue':{'struct':{'refPath':t},'value':v}}
    call(S+'AddUserVariables',{'system':sr(T),'variablesToAdd':[
        u('User.Charge','Niveau de charge : 1, 2 ou 3 (3 = tete de dragon)',FL,{'value':3.0}),
        u('User.Color','Teinte multipliee au degrade du feu',LC,{'r':1.0,'g':1.0,'b':1.0,'a':1.0}),
        u('User.Scale','Echelle globale',FL,{'value':1.0}),
        u('User.LifeTime','Duree totale (s)',FL,{'value':1.6}),
        u('User.Intensity','Eclat du feu',FL,{'value':1.0})]})
def etape1():
    layer('Flash',MAT[:-1].rsplit('/',2)[0]+'/Hack_And_Slash_FX/Materials/Glow/MI_VFX_Glow_2' if False else '/Game/Hack_And_Slash_FX/Materials/Glow/MI_VFX_Glow_2',None,1,'0.0',('0.3','0.3'),
          [('Particles.Position',POS,'float3(40.0, 0.0, %s)'%Z0),('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)')],
          [('Particles.SpriteSize',V2,'float2(1.0, 1.0) * User.Scale * 420.0 * (0.7 + 0.3 * %s) * (0.4 + 0.6 * saturate(%s / 0.3))'%(CH,NA)),
           ('Particles.Color',LC,'float4(float3(1.0, 0.55, 0.15) * User.Color.rgb * User.Intensity * 2.0, 1.0 - %s)'%NA)],None)
    arc('Flammes',MAT+'MI_FireSlash_A',60,1,'0.0','1.0','55.0','105.0','30.0','1.0')
    arc('Langues',MAT+'MI_FireSlash_B',30,1,'0.02','1.0','75.0','130.0','110.0','1.0')
    arc('Flammes2',MAT+'MI_FireSlash_C',50,-1,'(0.10 * %s)'%LT,'step(1.5, %s)'%CH,'55.0','100.0','30.0','1.1')
def run():
    o={}
    if not call(A+'exists',{'path':T}):
        call(S+'CreateNiagaraSystem',{'assetName':T.split('/')[-1],'assetPath':T.rsplit('/',1)[0],'templateSystem':{'refPath':'/Niagara/DefaultAssets/DefaultSystem.DefaultSystem'}})
    if 'Fountain' in ems(): call(S+'RemoveEmitter',{'emitterToRemove':ref('Fountain')})
    names=[u['name'] for u in call(S+'GetUserVariables',{'system':sr(T)})['userVariables']]
    if 'User.Charge' not in names: user()
    if ETAPE==1 and 'Flammes' not in ems(): etape1()
    for e in ems(): touch(e)
    o['c']=comp(); o['ems']=ems()
    if not o['c']['err']: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
