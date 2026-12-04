# Script pour execute_tool_script : NS legers de la piste B (eau). Copie de NS_Water_A1/A2, sans la membrane,
# les gouttelettes et les rides ; un seul sprite joue le flipbook cuit 8x8 (64 images). Bruine, ondes, reflet et
# flaque de v3/v4 gardes. Le flipbook ne vaut que pour un angle de vue (sprite face camera).
import json
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
FL,I32,BO,V3,POS='/Script/Niagara.NiagaraFloat','/Script/Niagara.NiagaraInt32','/Script/Niagara.NiagaraBool','/Script/CoreUObject.Vector3f','/Script/Niagara.NiagaraPosition'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
SCR={'emitterSpawnScript':'EmitterSpawnScript','emitterUpdateScript':'EmitterUpdateScript','particleSpawnScript':'ParticleSpawnScript','particleUpdateScript':'ParticleUpdateScript'}
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
# (copie, source A, hauteur du sprite a Scale 1, rapport largeur/hauteur, duree du flipbook, materiau)
JOBS=[('/Game/VFXCreator/Generated/Water/NS_Water_B1_Petite','/Game/VFXCreator/Generated/Water/NS_Water_A1_Petite',276.0,2.0,1.6,'/Game/VFXCreator/Materials/Nuit/MI_Water_B1_Flipbook_8x8'),
      ('/Game/VFXCreator/Generated/Water/NS_Water_B2_Plouf','/Game/VFXCreator/Generated/Water/NS_Water_A2_Plouf',549.0,1.4,2.11,'/Game/VFXCreator/Materials/Nuit/MI_Water_B2_Flipbook_8x8')]
T=None
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary', {'system':sr(T)})['emitters']]
def where(e,m):
    t=call(S+'GetEmitterTopology', {'emitterRef':ref(e)})
    for k,v in t.items():
        if k in SCR and isinstance(v,dict) and m in [x['moduleName'] for x in v.get('modules',[])]: return SCR[k]
def hl(e,m,i,x,sc=None): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc or where(e,m),m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
def val(e,m,i,t,v,sc=None): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc or where(e,m),m,[i]),'inputData':{'struct':{'refPath':t},'value':v}})
DEF={FL:{'value':0.0},I32:{'value':0},V3:{'x':0.0,'y':0.0,'z':0.0},POS:{'x':0.0,'y':0.0,'z':0.0}}
def setp(e,sc,entries):
    r=call(S+'AddSetParametersModule', {'moduleLocationRef':ref(e,sc,''),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    for n,t,x in entries: hl(e,r['moduleName'],n,x,sc)
def comp():
    for i in range(10):
        cs=call(S+'GetSystemCompileState', {'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:300] for x in cs['scripts'] if x['errorSummary']][:3]}
def run():
    global T
    out={}
    for dst,src,hgt,ratio,dur,mat in JOBS:
        T=dst
        if not call(A+'exists', {'path':T}): call(A+'duplicate', {'path':src,'new_path':T})
        for e in ('Membrane0','Membrane1','Gouttelettes','Rides','Flipbook'):
            if e in ems(): call(S+'RemoveEmitter', {'emitterToRemove':ref(e)})
        e='Flipbook'
        call(S+'AddEmitter', {'system':sr(T),'templateEmitter':{'refPath':TPL+'OmnidirectionalBurst.OmnidirectionalBurst'},'emitterName':e})
        val(e,'SpawnBurst_Instantaneous','Spawn Count',I32,{'value':1}); hl(e,'SpawnBurst_Instantaneous','Spawn Time','0.0')
        hl(e,'EmitterState','Loop Duration','3.0 * User.LifeTime')
        for m,sc in (('ShapeLocation',SP),('AddVelocity',SP),('Drag',UP),('GravityForce',UP)):
            call(S+'SetModuleEnabled', {'moduleRef':ref(e,sc,m),'bEnabled':False})
        hl(e,'InitializeParticle','Color','float4(User.Color.rgb * 1.4 + 0.35, 0.75)'); val(e,'InitializeParticle','Sprite Rotation Angle Max',FL,{'value':0.0})
        hl(e,'InitializeParticle','Uniform Sprite Size Min','%.1f * User.Scale'%hgt); hl(e,'InitializeParticle','Uniform Sprite Size Max','%.1f * User.Scale'%hgt)
        setp(e,SP,[('Particles.Position',POS,'float3(0.0, 0.0, 0.0)'),('Particles.Lifetime',FL,'%.3f'%dur)])
        hl(e,'ScaleSpriteSize','Scale Factor','float2(%.2f, 1.0)'%ratio)
        hl(e,'ScaleColor','Scale Alpha','1.0 - saturate((Particles.NormalizedAge - 0.8) / 0.2)')
        call(S+'AddModule', {'moduleLocationRef':ref(e,UP,'SolveForcesAndVelocity'),'moduleAsset':{'refPath':'/Niagara/Modules/Update/SubUV/SubUVAnimation.SubUVAnimation'}})
        val(e,'SubUVAnimation','Number Of Frames',FL,{'value':64.0},UP)
        call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr(mat),'SubImageSize':{'x':8,'y':8},'PivotInUVSpace':{'x':0.5,'y':0.97},'SortOrderHint':3})}})
        call(S+'SetEmitterData', {'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-900,'y':-900,'z':-100},'max':{'x':900,'y':900,'z':900},'isValid':True}})}})
        c=comp()
        out[T.split('/')[-1]]={'comp':c,'ems':ems()}
        if not c['err']: call(A+'save_assets', {'asset_paths':[T]})
    return out
