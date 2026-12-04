# Script execute_tool_script : feu v4B (simulation de fluide 2D cuite en flipbook boucle 8 x 8, scripts/feu_fluide.py).
# Copie de NS_T_Fire_v2 (Pack) : flamme Pack retiree, fumee Pack gardee. 3 sprites cylindriques jouent la boucle
# avec des phases differentes (0, 0,37, 0,71), + braises. Boucle : 64 images a 24 i/s = 2,667 s.
# Reglages appliques ensuite dans l'asset (iterations 2-3, voir rapports/2026-12-03_feu_v4.md) : texture
# T_Fire_v4B_8x8_v2 (essai6, pied adouci) ; tailles 190/140/120 ; Flamme1 en miroir (Scale Factor -1,1) ;
# positions Flamme1 (38,26,0) et Flamme2 (-36,-22,0) ; Braises : rate 14, vie 1,3-2,6 s, taille 4-8, couleur
# (6,2.2,0.5), gravite +25, MI_Sparks_Flux, bLocalSpace True.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
TX='editor_toolset.toolsets.texture.TextureTools.'
MI='editor_toolset.toolsets.material_instance.MaterialInstanceTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
FL,I32,V3,POS,LC='/Script/Niagara.NiagaraFloat','/Script/Niagara.NiagaraInt32','/Script/CoreUObject.Vector3f','/Script/Niagara.NiagaraPosition','/Script/CoreUObject.LinearColor'
T='/Game/VFXCreator/Templates/Pack/NS_T_Fire_v4B'
SRC='/Game/VFXCreator/Templates/Pack/NS_T_Fire_v2'
TEX='/Game/VFXCreator/Textures/Nuit/T_Fire_v4B_8x8'
MAT='/Game/VFXCreator/Materials/Nuit/MI_Fire_v4B_Additif'
PNG='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/textures/nuit/T_Fire_v4B_8x8.png'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
LOOP='2.6667'
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary', {'system':sr(T)})['emitters']]
def mods(e):
    t=call(S+'GetEmitterTopology', {'emitterRef':ref(e)})
    return {k:[m['moduleName'] for m in v.get('modules',[])] for k,v in t.items() if isinstance(v,dict) and 'modules' in v}
def hl(e,sc,m,i,x): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
def val(e,sc,m,i,t,v): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':t},'value':v}})
def enum(e,sc,m,i,en,v): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'Enum'},'value':{'enum':{'refPath':en},'enumName':v}}})
DEF={FL:{'value':0.0},V3:{'x':0.0,'y':0.0,'z':0.0},POS:{'x':0.0,'y':0.0,'z':0.0},LC:{'r':1.0,'g':1.0,'b':1.0,'a':1.0}}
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
def flamme(e,off,size,phase,bright):
    call(S+'AddEmitter', {'system':sr(T),'templateEmitter':{'refPath':'/Niagara/DefaultAssets/Templates/Emitters/OmnidirectionalBurst.OmnidirectionalBurst'},'emitterName':e})
    # une particule par boucle, qui vit exactement une boucle : la suivante prend le relais sur l'image 0
    val(e,EU,'SpawnBurst_Instantaneous','Spawn Count',I32,{'value':1}); hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time','0.0')
    enum(e,EU,'EmitterState','Loop Behavior','/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions','ENiagara_EmitterStateOptions::NewEnumerator0')
    hl(e,EU,'EmitterState','Loop Duration',LOOP)
    for m,sc in (('ShapeLocation',SP),('AddVelocity',SP),('Drag',UP),('GravityForce',UP)):
        call(S+'SetModuleEnabled', {'moduleRef':ref(e,sc,m),'bEnabled':False})
    hl(e,SP,'InitializeParticle','Color','float4(%s, %s, %s, 1.0)'%(bright,bright,bright))
    val(e,SP,'InitializeParticle','Sprite Rotation Angle Max',FL,{'value':0.0})
    hl(e,SP,'InitializeParticle','Uniform Sprite Size Min','%s * User.Scale'%size); hl(e,SP,'InitializeParticle','Uniform Sprite Size Max','%s * User.Scale'%size)
    setp(e,SP,[('Particles.Position',POS,'float3(%s) * User.Scale'%off),('Particles.Lifetime',FL,LOOP),('Particles.SpriteAlignment',V3,'float3(0.0, 0.0, 1.0)')])
    hl(e,UP,'ScaleSpriteSize','Scale Factor','float2(1.0, 1.0)')
    hl(e,UP,'ScaleColor','Scale Alpha','1.0')
    call(S+'AddModule', {'moduleLocationRef':ref(e,UP,'SolveForcesAndVelocity'),'moduleAsset':{'refPath':'/Niagara/Modules/Update/SubUV/SubUVAnimation.SubUVAnimation'}})
    val(e,UP,'SubUVAnimation','Number Of Frames',FL,{'value':64.0})
    hl(e,UP,'SubUVAnimation','SubUV Lookup Index','frac(Particles.NormalizedAge + %s)'%phase)
    call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr(MAT),'SubImageSize':{'x':8,'y':8},'PivotInUVSpace':{'x':0.5,'y':0.95},'Alignment':'CustomAlignment','SortOrderHint':3})}})
    call(S+'SetEmitterData', {'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-300,'y':-300,'z':-50},'max':{'x':300,'y':300,'z':500},'isValid':True}})}})
def braises(e):
    call(S+'AddEmitter', {'system':sr(T),'templateEmitter':{'refPath':'/Niagara/DefaultAssets/Templates/Emitters/Fountain.Fountain'},'emitterName':e})
    return mods(e)
def run():
    out={}
    if not call(A+'exists', {'path':TEX}):
        call(TX+'import_file', {'folder_path':'/Game/VFXCreator/Textures/Nuit','asset_name':'T_Fire_v4B_8x8','source_file':PNG})
    call(O+'set_properties', {'instance':sr(TEX),'values':json.dumps({'SRGB':False,'NeverStream':True,'LODGroup':'TEXTUREGROUP_Effects'})})
    if not call(A+'exists', {'path':MAT}):
        call(MI+'create', {'folder_path':'/Game/VFXCreator/Materials/Nuit','asset_name':'MI_Fire_v4B_Additif','parent':sr('/Game/VFXCreator/Materials/M_VFXC_FlipbookAdditif')})
    call(MI+'set_texture_parameter', {'instance':sr(MAT),'name':'Texture','value':sr(TEX)})
    call(A+'save_assets', {'asset_paths':[TEX,MAT]})
    if not call(A+'exists', {'path':T}): call(A+'duplicate', {'path':SRC,'new_path':T})
    for e in ('NE_Flame_Basic_001','Flamme0','Flamme1','Flamme2','Braises'):
        if e in ems(): call(S+'RemoveEmitter', {'emitterToRemove':ref(e)})
    flamme('Flamme0','0.0, 0.0, 0.0','170.0','0.0','1.7')
    flamme('Flamme1','22.0, 14.0, 0.0','125.0','0.37','1.4')
    flamme('Flamme2','-20.0, -12.0, 0.0','110.0','0.71','1.3')
    out['c1']=comp()
    if out['c1']['err']: return out
    out['braises_mods']=braises('Braises')
    out['ems']=ems()
    return out
