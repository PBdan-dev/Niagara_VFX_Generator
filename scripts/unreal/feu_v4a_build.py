# Script execute_tool_script : feu v4A procedural (temps reel leger).
# Copie de NS_T_Fire_v2 (Pack) : flamme Pack retiree, fumee Pack gardee.
# "Langues" : ~25 sprites cylindriques vivants, flipbook procedural 4 x 4 (scripts/feu_langues.py), montent avec une
# poussee (gravite inversee) + curl noise, retrecissent, couleur corps noir sur la vie (blanc-jaune -> orange -> rouge).
# "Braises" : memes reglages que v4B. Materiau additif M_VFXC_FlipbookAdditif.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
TX='editor_toolset.toolsets.texture.TextureTools.'
MI='editor_toolset.toolsets.material_instance.MaterialInstanceTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
FL,I32,V3,POS,V4='/Script/Niagara.NiagaraFloat','/Script/Niagara.NiagaraInt32','/Script/CoreUObject.Vector3f','/Script/Niagara.NiagaraPosition','/Script/CoreUObject.LinearColor'
T='/Game/VFXCreator/Templates/Pack/NS_T_Fire_v4A'
SRC='/Game/VFXCreator/Templates/Pack/NS_T_Fire_v2'
TEX='/Game/VFXCreator/Textures/Nuit/T_Fire_v4A_Langues_4x4'
MAT='/Game/VFXCreator/Materials/Nuit/MI_Fire_v4A_Langues'
PNG='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/textures/nuit/T_Fire_v4A_Langues_4x4_essai2.png'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
# Reglages (iterations)
RATE='26.0'; LIFE='0.75 + 0.35 * %s'; SIZE=('55.0','85.0'); RAD='24.0'; VZ='50.0 + 50.0 * %s'; BUOY='170.0'
CURL={'strength':'90.0','freq':'0.018'}
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary', {'system':sr(T)})['emitters']]
def hl(e,sc,m,i,x): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
def val(e,sc,m,i,t,v): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':t},'value':v}})
V2='/Script/CoreUObject.Vector2f'
DEF={V2:{'x':0.0,'y':0.0},FL:{'value':0.0},V3:{'x':0.0,'y':0.0,'z':0.0},POS:{'x':0.0,'y':0.0,'z':0.0},V4:{'r':1.0,'g':1.0,'b':1.0,'a':1.0}}
def setp(e,sc,entries,after=''):
    r=call(S+'AddSetParametersModule', {'moduleLocationRef':ref(e,sc,after),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    for n,t,x in entries: hl(e,sc,r['moduleName'],n,x)
    return r['moduleName']
def comp():
    for i in range(10):
        cs=call(S+'GetSystemCompileState', {'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:400] for x in cs['scripts'] if x['errorSummary']][:3]}
def h(a): return 'frac(sin((Particles.UniqueID * 1.0 + 1.0) * %s) * 43758.5453)'%a
def bounds(e): call(S+'SetEmitterData', {'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-300,'y':-300,'z':-50},'max':{'x':300,'y':300,'z':600},'isValid':True}})}})
def langues(e):
    call(S+'AddEmitter', {'system':sr(T),'templateEmitter':{'refPath':TPL+'Fountain.Fountain'},'emitterName':e})
    hl(e,EU,'SpawnRate','SpawnRate',RATE)
    for m,sc in (('ShapeLocation',SP),('AddVelocity',SP),('Drag',UP)):
        call(S+'SetModuleEnabled', {'moduleRef':ref(e,sc,m),'bEnabled':False})
    val(e,SP,'InitializeParticle','Sprite Rotation Angle Max',FL,{'value':0.0})
    hl(e,SP,'InitializeParticle','Uniform Sprite Size Min','%s * User.Scale'%SIZE[0]); hl(e,SP,'InitializeParticle','Uniform Sprite Size Max','%s * User.Scale'%SIZE[1])
    th='(6.2832 * %s)'%h('12.9898'); rr='(sqrt(%s) * %s)'%(h('78.233'),RAD)
    setp(e,SP,[('Particles.Position',POS,'float3(cos(%s) * %s, sin(%s) * %s, 0.0) * User.Scale'%(th,rr,th,rr)),
               ('Particles.Velocity',V3,'float3(0.0, 0.0, %s) * User.Scale'%(VZ%h('9.31'))),
               ('Particles.Lifetime',FL,LIFE%h('2.17')),
               ('Particles.SpriteAlignment',V3,'float3(0.0, 0.0, 1.0)'),
               ('Particles.BaseSize',FL,'(%s + (%s - %s) * %s) * User.Scale'%(SIZE[0],SIZE[1],SIZE[0],h('6.67')))])
    hl(e,UP,'GravityForce','Gravity','float3(0.0, 0.0, %s * User.Scale)'%BUOY)
    call(S+'AddModule', {'moduleLocationRef':ref(e,UP,'GravityForce'),'moduleAsset':{'refPath':'/Niagara/Modules/Update/Forces/CurlNoiseForce.CurlNoiseForce'}})
    a='Particles.NormalizedAge'
    col=('lerp(lerp(float3(2.6, 2.0, 1.1), float3(2.4, 0.85, 0.18), saturate(%s * 2.2)), float3(0.9, 0.14, 0.03), saturate(%s * 2.0 - 0.8))'%(a,a))
    alp='saturate(%s / 0.12) * pow(1.0 - %s, 1.3) * 0.55'%(a,a)
    # taille (le gabarit Fountain n'a pas ScaleSpriteSize) : pleine au debut, se resserre et s'allonge en montant
    setp(e,UP,[('Particles.Color',V4,'float4(%s, %s)'%(col,alp)),
               ('Particles.SpriteSize',V2,'float2(lerp(1.0, 0.45, %s), lerp(1.0, 1.25, %s)) * Particles.BaseSize'%(a,a))],'ScaleColor')
    call(S+'SetModuleEnabled', {'moduleRef':ref(e,UP,'ScaleColor'),'bEnabled':False})
    call(S+'AddModule', {'moduleLocationRef':ref(e,UP,'SolveForcesAndVelocity'),'moduleAsset':{'refPath':'/Niagara/Modules/Update/SubUV/SubUVAnimation.SubUVAnimation'}})
    val(e,UP,'SubUVAnimation','Number Of Frames',FL,{'value':16.0})
    hl(e,UP,'SubUVAnimation','SubUV Lookup Index','frac(Particles.NormalizedAge * 1.3 + %s)'%h('4.41'))
    call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr(MAT),'SubImageSize':{'x':4,'y':4},'PivotInUVSpace':{'x':0.5,'y':0.9},'Alignment':'CustomAlignment','SortOrderHint':3})}})
    bounds(e)
def braises(e):
    call(S+'AddEmitter', {'system':sr(T),'templateEmitter':{'refPath':TPL+'Fountain.Fountain'},'emitterName':e})
    hl(e,EU,'SpawnRate','SpawnRate','14.0')
    for m,sc in (('ShapeLocation',SP),('AddVelocity',SP)):
        call(S+'SetModuleEnabled', {'moduleRef':ref(e,sc,m),'bEnabled':False})
    hl(e,SP,'InitializeParticle','Color','float4(6.0, 2.2, 0.5, 1.0)')
    th='(6.2832 * %s)'%h('12.9898'); rr='(sqrt(%s) * 28.0)'%h('78.233')
    setp(e,SP,[('Particles.Position',POS,'float3(cos(%s) * %s, sin(%s) * %s, 15.0 + 25.0 * %s) * User.Scale'%(th,rr,th,rr,h('3.71'))),
               ('Particles.Velocity',V3,'float3((%s - 0.5) * 50.0, (%s - 0.5) * 50.0, 80.0 + 110.0 * %s) * User.Scale'%(h('5.13'),h('7.77'),h('9.31'))),
               ('Particles.Lifetime',FL,'1.3 + 1.3 * %s'%h('2.17'))])
    hl(e,SP,'InitializeParticle','Uniform Sprite Size Min','4.0 * User.Scale'); hl(e,SP,'InitializeParticle','Uniform Sprite Size Max','8.0 * User.Scale')
    hl(e,UP,'GravityForce','Gravity','float3(0.0, 0.0, 25.0)')
    hl(e,UP,'ScaleColor','Scale Alpha','(1.0 - Particles.NormalizedAge) * lerp(0.4, 1.0, frac(sin(floor(Particles.Age * 14.0) * 91.7 + Particles.UniqueID) * 4375.85))')
    call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr('/Game/VFXCreator/Materials/MI_Sparks_Flux'),'Alignment':'VelocityAligned','SortOrderHint':4})}})
    bounds(e)
def run():
    out={}
    if not call(A+'exists', {'path':TEX}):
        call(TX+'import_file', {'folder_path':'/Game/VFXCreator/Textures/Nuit','asset_name':'T_Fire_v4A_Langues_4x4','source_file':PNG})
    call(O+'set_properties', {'instance':sr(TEX),'values':json.dumps({'SRGB':False,'NeverStream':True,'LODGroup':'TEXTUREGROUP_Effects'})})
    if not call(A+'exists', {'path':MAT}):
        call(MI+'create', {'folder_path':'/Game/VFXCreator/Materials/Nuit','asset_name':'MI_Fire_v4A_Langues','parent':sr('/Game/VFXCreator/Materials/M_VFXC_FlipbookAdditif')})
    call(MI+'set_texture_parameter', {'instance':sr(MAT),'name':'Texture','value':sr(TEX)})
    call(A+'save_assets', {'asset_paths':[TEX,MAT]})
    if not call(A+'exists', {'path':T}): call(A+'duplicate', {'path':SRC,'new_path':T})
    for e in ('NE_Flame_Basic_001','Langues','Braises'):
        if e in ems(): call(S+'RemoveEmitter', {'emitterToRemove':ref(e)})
    langues('Langues')
    r=call(S+'GetModuleInputValues', {'moduleRef':ref('Langues',UP,'CurlNoiseForce')})
    names=[i['name'] for i in r['inputs']]
    out['curl_inputs']=names
    for n in names:
        if 'Strength' in n and 'Noise' in n: hl('Langues',UP,'CurlNoiseForce',n,'%s * User.Scale'%CURL['strength'])
        if 'Frequency' in n: hl('Langues',UP,'CurlNoiseForce',n,CURL['freq'])
    out['c1']=comp()
    if out['c1']['err']: return out
    braises('Braises')
    out['c2']=comp()
    out['ems']=ems()
    if not out['c2']['err']: call(A+'save_assets', {'asset_paths':[T]})
    return out
