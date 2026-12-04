# Script execute_tool_script : briques manquantes (nuit du 2026-12-03), d'apres le bilan des cas complexes.
#  - NS_B_RingGrow   : anneau au sol qui s'agrandit (rayon lu a chaque image), + anneau d'echo plus fin.
#  - NS_B_LightColumn: colonne de lumiere cylindrique (toujours verticale) + stries qui montent.
#  - NS_B_DarkSmoke  : fumee sombre qui monte, en boucle (copie de NS_T_Fire_v2 sans la flamme ; materiau de fumee du pack sA).
# Reglages communs : User.Color, User.Scale, User.LifeTime. Materiau additif M_VFXC_FlipbookAdditif (1 x 1).
import json
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
TX='editor_toolset.toolsets.texture.TextureTools.'
MI='editor_toolset.toolsets.material_instance.MaterialInstanceTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,I32,V3,V2,POS='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/Niagara.NiagaraInt32','/Script/CoreUObject.Vector3f','/Script/CoreUObject.Vector2f','/Script/Niagara.NiagaraPosition'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
BR='/Game/VFXCreator/Bricks/'
DIR='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/textures/nuit/'
T=None
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary', {'system':sr(T)})['emitters']]
def hl(e,sc,m,i,x): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
def val(e,sc,m,i,t,v): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':t},'value':v}})
DEF={V2:{'x':0.0,'y':0.0},FL:{'value':0.0},V3:{'x':0.0,'y':0.0,'z':0.0},POS:{'x':0.0,'y':0.0,'z':0.0},LC:{'r':1.0,'g':1.0,'b':1.0,'a':1.0}}
def setp(e,sc,entries,after=''):
    r=call(S+'AddSetParametersModule', {'moduleLocationRef':ref(e,sc,after),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    for n,t,x in entries: hl(e,sc,r['moduleName'],n,x)
    return r['moduleName']
def user(lst):
    have=str(call(S+'GetSystemSummary', {'system':sr(T)}).get('userVariables'))
    out=[]
    for n,d,t,v in lst:
        if "'User.%s'"%n in have: continue
        tt={'color':LC,'float':FL}[t]
        out.append({'name':'User.'+n,'description':d,'type':{'classStructOrEnum':{'refPath':tt}},'defaultValue':{'struct':{'refPath':tt},'value':v}})
    if out: call(S+'AddUserVariables', {'system':sr(T),'variablesToAdd':out})
def comp():
    for i in range(10):
        cs=call(S+'GetSystemCompileState', {'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:300] for x in cs['scripts'] if x['errorSummary']][:3]}
def h(a): return 'frac(sin((Particles.UniqueID * 1.0 + 1.0) * %s) * 43758.5453)'%a
def newsys(p):
    global T
    T=p
    if not call(A+'exists', {'path':T}):
        call(S+'CreateNiagaraSystem', {'assetName':T.split('/')[-1],'assetPath':T.rsplit('/',1)[0],'templateSystem':{'refPath':'/Niagara/DefaultAssets/DefaultSystem.DefaultSystem'}})
    for e in ems(): call(S+'RemoveEmitter', {'emitterToRemove':ref(e)})
def tex(name):
    p='/Game/VFXCreator/Textures/Nuit/'+name
    if not call(A+'exists', {'path':p}): call(TX+'import_file', {'folder_path':'/Game/VFXCreator/Textures/Nuit','asset_name':name,'source_file':DIR+name+'.png'})
    call(O+'set_properties', {'instance':sr(p),'values':json.dumps({'SRGB':False,'NeverStream':True,'LODGroup':'TEXTUREGROUP_Effects'})})
    m='/Game/VFXCreator/Materials/Nuit/MI_'+name[2:]
    if not call(A+'exists', {'path':m}): call(MI+'create', {'folder_path':'/Game/VFXCreator/Materials/Nuit','asset_name':'MI_'+name[2:],'parent':sr('/Game/VFXCreator/Materials/M_VFXC_FlipbookAdditif')})
    call(MI+'set_texture_parameter', {'instance':sr(m),'name':'Texture','value':sr(p)})
    call(A+'save_assets', {'asset_paths':[p,m]})
    return m
def unique(e, t0, life, sc=SP):
    # une seule particule, lancee a t0, qui vit 'life'
    call(S+'AddEmitter', {'system':sr(T),'templateEmitter':{'refPath':TPL+'OmnidirectionalBurst.OmnidirectionalBurst'},'emitterName':e})
    val(e,EU,'SpawnBurst_Instantaneous','Spawn Count',I32,{'value':1}); hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time',t0)
    hl(e,EU,'EmitterState','Loop Duration','4.0 * User.LifeTime')
    for m,s in (('ShapeLocation',SP),('AddVelocity',SP),('Drag',UP),('GravityForce',UP)):
        call(S+'SetModuleEnabled', {'moduleRef':ref(e,s,m),'bEnabled':False})
    val(e,SP,'InitializeParticle','Sprite Rotation Angle Max',FL,{'value':0.0})
def bounds(e,xy,z0,z1): call(S+'SetEmitterData', {'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-xy,'y':-xy,'z':z0},'max':{'x':xy,'y':xy,'z':z1},'isValid':True}})}})
def ring(mat):
    newsys(BR+'NS_B_RingGrow')
    user([('Color','Couleur (HDR possible)','color',{'r':0.5,'g':0.8,'b':1.0,'a':1.0}),('Scale','Echelle globale','float',{'value':1.0}),
          ('LifeTime','Duree de l expansion (s)','float',{'value':0.6}),('Radius','Rayon final (cm, a Scale 1)','float',{'value':250.0})])
    for e,t0,amp,a0,w in (('Anneau','0.0','2.4','1.0',1.0),('Echo','0.1 * User.LifeTime','1.4','0.55',0.8)):
        unique(e,t0,'')
        a='saturate(Particles.NormalizedAge)'
        setp(e,SP,[('Particles.Position',POS,'float3(0.0, 0.0, 2.0)'),('Particles.Lifetime',FL,'User.LifeTime'),('Particles.SpriteFacing',V3,'float3(0.0, 0.0, 1.0)'),('Particles.SpriteAlignment',V3,'float3(1.0, 0.0, 0.0)')])
        setp(e,UP,[('Particles.SpriteSize',V2,'float2(1.0, 1.0) * 2.0 * User.Radius * User.Scale * %.2f * lerp(0.08, 1.0, 1.0 - pow(1.0 - %s, 3.0))'%(w,a)),
                   ('Particles.Color',LC,'float4(User.Color.rgb * %s, %s * pow(1.0 - %s, 1.4))'%(amp,a0,a))],'ScaleColor')
        for m in ('ScaleColor','ScaleSpriteSize'):
            call(S+'SetModuleEnabled', {'moduleRef':ref(e,UP,m),'bEnabled':False})
        call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr(mat),'FacingMode':'CustomFacingVector','Alignment':'CustomAlignment','SortOrderHint':2})}})
        bounds(e,1200,-20,60)
    c=comp()
    if not c['err']: call(A+'save_assets', {'asset_paths':[T]})
    return c
def column(mat):
    newsys(BR+'NS_B_LightColumn')
    user([('Color','Couleur (HDR possible)','color',{'r':1.0,'g':0.85,'b':0.45,'a':1.0}),('Scale','Echelle globale','float',{'value':1.0}),
          ('LifeTime','Duree de la colonne (s)','float',{'value':1.5}),('Height','Hauteur (cm, a Scale 1)','float',{'value':450.0}),('Width','Largeur (cm, a Scale 1)','float',{'value':130.0})])
    a='saturate(Particles.NormalizedAge)'
    env='saturate(%s / 0.1) * (1.0 - saturate((%s - 0.6) / 0.4))'%(a,a)
    for e,wk,amp in (('Colonne',1.0,'2.2'),('Coeur',0.35,'3.0')):
        unique(e,'0.0','')
        setp(e,SP,[('Particles.Position',POS,'float3(0.0, 0.0, 0.0)'),('Particles.Lifetime',FL,'User.LifeTime'),('Particles.SpriteAlignment',V3,'float3(0.0, 0.0, 1.0)')])
        setp(e,UP,[('Particles.SpriteSize',V2,'float2(User.Width * %.2f * lerp(0.3, 1.0, saturate(%s / 0.15)), User.Height * lerp(0.6, 1.0, saturate(%s / 0.2))) * User.Scale'%(wk,a,a)),
                   ('Particles.Color',LC,'float4(User.Color.rgb * %s, %s)'%(amp,env))],'ScaleColor')
        for m in ('ScaleColor','ScaleSpriteSize'):
            call(S+'SetModuleEnabled', {'moduleRef':ref(e,UP,m),'bEnabled':False})
        call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr(mat),'Alignment':'CustomAlignment','PivotInUVSpace':{'x':0.5,'y':1.0},'SortOrderHint':2})}})
        bounds(e,400,-20,1500)
    e='Stries'
    call(S+'AddEmitter', {'system':sr(T),'templateEmitter':{'refPath':TPL+'Fountain.Fountain'},'emitterName':e})
    hl(e,EU,'SpawnRate','SpawnRate','40.0 * step(Emitter.Age, User.LifeTime * 0.7)')
    for m,s in (('ShapeLocation',SP),('AddVelocity',SP),('Drag',UP),('GravityForce',UP),('ScaleColor',UP)):
        call(S+'SetModuleEnabled', {'moduleRef':ref(e,s,m),'bEnabled':False})
    th='(6.2832 * %s)'%h('12.9898'); rr='(sqrt(%s) * 0.4 * User.Width)'%h('78.233')
    setp(e,SP,[('Particles.Position',POS,'float3(cos(%s) * %s, sin(%s) * %s, 10.0) * User.Scale'%(th,rr,th,rr)),
               ('Particles.Velocity',V3,'float3(0.0, 0.0, (1.2 + 0.8 * %s) * User.Height) * User.Scale'%h('9.31')),
               ('Particles.Lifetime',FL,'0.45 + 0.25 * %s'%h('2.17')),
               ('Particles.SpriteSize',V2,'float2(3.0 + 3.0 * %s, 45.0) * User.Scale'%h('4.41'))])
    setp(e,UP,[('Particles.Color',LC,'float4(User.Color.rgb * 4.0, sin(3.1416 * saturate(Particles.NormalizedAge)))')],'ScaleColor')
    call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr('/Game/VFXCreator/Materials/MI_Sparks_Flux'),'Alignment':'VelocityAligned','SortOrderHint':3})}})
    bounds(e,400,-20,1500)
    c=comp()
    if not c['err']: call(A+'save_assets', {'asset_paths':[T]})
    return c
def smoke():
    global T
    T=BR+'NS_B_DarkSmoke'
    if not call(A+'exists', {'path':T}): call(A+'duplicate', {'path':'/Game/VFXCreator/Templates/Pack/NS_T_Fire_v2','new_path':T})
    if 'NE_Flame_Basic_001' in ems(): call(S+'RemoveEmitter', {'emitterToRemove':ref('NE_Flame_Basic_001')})
    user([('Density','Densite (1 = 14 bouffees/s)','float',{'value':1.0})])
    e='NE_Smoke_Basic'
    val(e,EU,'SpawnBurst_Instantaneous','Spawn Count',I32,{'value':0})
    hl(e,EU,'SpawnRate','SpawnRate','14.0 * User.Density')
    hl(e,SP,'InitializeParticle','Lifetime','2.6 + 1.2 * %s'%h('2.17'))
    hl(e,SP,'InitializeParticle','Color','float4(User.Color.rgb * 0.10, 1.0)')
    setp(e,SP,[('Particles.SpriteSize',V2,'Particles.SpriteSize * (1.6 + 0.6 * %s) * User.Scale'%h('6.67'))])
    setp(e,UP,[('Particles.Velocity',V3,'Particles.Velocity + float3(0.0, 0.0, 55.0 * User.Scale * Engine.DeltaTime)')],'ScaleColor')
    c=comp()
    if not c['err']: call(A+'save_assets', {'asset_paths':[T]})
    return c
def run():
    out={}
    out['ring']=ring(tex('T_Ring_Soft'))
    out['column']=column(tex('T_Column_Grad'))
    out['smoke']=smoke()
    return out
