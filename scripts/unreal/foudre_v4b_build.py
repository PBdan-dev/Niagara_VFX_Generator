# Script execute_tool_script : foudre v4B (simulation de claquage dielectrique cuite, scripts/foudre_dbm.py).
# Copie de NS_T_Lightning_v4A sans les rubans ; 1 sprite joue l'atlas 8 x 4 (32 images) sur User.LifeTime.
# Sprite cylindrique (axe vertical fixe) : valable sous tous les angles horizontaux, pas en vue de dessus.
# Pivot sur le point d'impact de la simulation (x = 0,737 de la largeur, 97 % de la hauteur).
import json
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
TX='editor_toolset.toolsets.texture.TextureTools.'
MI='editor_toolset.toolsets.material_instance.MaterialInstanceTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
FL,I32,V3,POS='/Script/Niagara.NiagaraFloat','/Script/Niagara.NiagaraInt32','/Script/CoreUObject.Vector3f','/Script/Niagara.NiagaraPosition'
T='/Game/VFXCreator/Templates/Flux/NS_T_Lightning_v4B'
SRC='/Game/VFXCreator/Templates/Flux/NS_T_Lightning_v4A'
TEX='/Game/VFXCreator/Textures/Nuit/T_Lightning_v4B_8x4'
MAT='/Game/VFXCreator/Materials/Nuit/MI_Lightning_v4B_Flipbook_8x4'
PNG='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/textures/nuit/T_Lightning_v4B_8x4.png'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary', {'system':sr(T)})['emitters']]
def hl(e,sc,m,i,x): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
def val(e,sc,m,i,t,v): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':t},'value':v}})
DEF={FL:{'value':0.0},V3:{'x':0.0,'y':0.0,'z':0.0},POS:{'x':0.0,'y':0.0,'z':0.0}}
def setp(e,sc,entries,after=''):
    r=call(S+'AddSetParametersModule', {'moduleLocationRef':ref(e,sc,after),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    for n,t,x in entries: hl(e,sc,r['moduleName'],n,x)
def comp():
    for i in range(10):
        cs=call(S+'GetSystemCompileState', {'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:400] for x in cs['scripts'] if x['errorSummary']][:3]}
def run():
    out={}
    if not call(A+'exists', {'path':TEX}):
        call(TX+'import_file', {'folder_path':'/Game/VFXCreator/Textures/Nuit','asset_name':'T_Lightning_v4B_8x4','source_file':PNG})
    call(O+'set_properties', {'instance':sr(TEX),'values':json.dumps({'SRGB':False,'NeverStream':True,'LODGroup':'TEXTUREGROUP_Effects'})})
    if not call(A+'exists', {'path':MAT}):
        call(MI+'create', {'folder_path':'/Game/VFXCreator/Materials/Nuit','asset_name':'MI_Lightning_v4B_Flipbook_8x4','parent':sr('/Game/VFXCreator/Materials/M_VFXC_Erosion')})
    call(MI+'set_texture_parameter', {'instance':sr(MAT),'name':'Texture','value':sr(TEX)})
    call(A+'save_assets', {'asset_paths':[TEX,MAT]})
    if not call(A+'exists', {'path':T}): call(A+'duplicate', {'path':SRC,'new_path':T})
    for e in ('Tronc','Halo','Branches4','Flipbook'):
        if e in ems(): call(S+'RemoveEmitter', {'emitterToRemove':ref(e)})
    e='Flipbook'
    call(S+'AddEmitter', {'system':sr(T),'templateEmitter':{'refPath':'/Niagara/DefaultAssets/Templates/Emitters/OmnidirectionalBurst.OmnidirectionalBurst'},'emitterName':e})
    val(e,EU,'SpawnBurst_Instantaneous','Spawn Count',I32,{'value':1}); hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time','0.0')
    hl(e,EU,'EmitterState','Loop Duration','3.0 * User.LifeTime')
    for m,sc in (('ShapeLocation',SP),('AddVelocity',SP),('Drag',UP),('GravityForce',UP)):
        call(S+'SetModuleEnabled', {'moduleRef':ref(e,sc,m),'bEnabled':False})
    hl(e,SP,'InitializeParticle','Color','float4(User.Color.rgb * 5.0 + 0.8, 1.0)')
    val(e,SP,'InitializeParticle','Sprite Rotation Angle Max',FL,{'value':0.0})
    hl(e,SP,'InitializeParticle','Uniform Sprite Size Min','638.0 * User.Scale'); hl(e,SP,'InitializeParticle','Uniform Sprite Size Max','638.0 * User.Scale')
    setp(e,SP,[('Particles.Position',POS,'float3(0.0, 0.0, 0.0)'),('Particles.Lifetime',FL,'User.LifeTime'),('Particles.SpriteAlignment',V3,'float3(0.0, 0.0, 1.0)')])
    hl(e,UP,'ScaleSpriteSize','Scale Factor','float2(0.5, 1.0)')
    hl(e,UP,'ScaleColor','Scale Alpha','1.0')
    call(S+'AddModule', {'moduleLocationRef':ref(e,UP,'SolveForcesAndVelocity'),'moduleAsset':{'refPath':'/Niagara/Modules/Update/SubUV/SubUVAnimation.SubUVAnimation'}})
    val(e,UP,'SubUVAnimation','Number Of Frames',FL,{'value':32.0})
    call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr(MAT),'SubImageSize':{'x':8,'y':4},'PivotInUVSpace':{'x':0.737,'y':0.97},'Alignment':'CustomAlignment','SortOrderHint':2})}})
    call(S+'SetEmitterData', {'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-700,'y':-700,'z':-100},'max':{'x':700,'y':700,'z':900},'isValid':True}})}})
    out['comp']=comp(); out['ems']=ems()
    if not out['comp']['err']: call(A+'save_assets', {'asset_paths':[T]})
    return out
