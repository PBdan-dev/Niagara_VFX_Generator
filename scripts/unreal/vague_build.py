# Script execute_tool_script (2026-12-03, exercice 01) : NS_C_WaterWave, profil analytique procedural (sans Blender).
# Corps : K tranches de ruban cote a cote (serpentin), M points par tranche ; chaque tranche est une coupe x-z de la vague.
# Facing "Custom" = normale du profil, donc la largeur du ruban s'etend selon Y et les tranches forment une surface.
# Phase phi = NormalizedAge (particules nees a t = 0, duree User.LifeTime), le centre est en avance sur les bords.
#   phi 0 -> 0,35 : la bosse nait du sol ; 0,25 -> 0,62 : la levre s'enroule ; 0,62 -> 0,95 : effondrement.
import json, time
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
TX='editor_toolset.toolsets.texture.TextureTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
MI='editor_toolset.toolsets.material_instance.MaterialInstanceTools.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,I32,V3,POS='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/Niagara.NiagaraInt32','/Script/CoreUObject.Vector3f','/Script/Niagara.NiagaraPosition'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
T='/Game/VFXCreator/Test/Exercice_01/NS_C_WaterWave'
TP='/Game/VFXCreator/Textures/Vague/T_WaveWater'
IP='/Game/VFXCreator/Materials/MI_WaveWater_Panner'
LOOP='/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions'
K,M=12,26
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary',{'system':sr(T)})['emitters']]
def hl(e,sc,m,i,x): call(S+'SetStackInputData',{'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
DEF={FL:{'value':0.0},V3:{'x':0.0,'y':0.0,'z':0.0},POS:{'x':0.0,'y':0.0,'z':0.0},LC:{'r':1.0,'g':1.0,'b':1.0,'a':1.0}}
def setp(e,sc,entries,after=''):
    r=call(S+'AddSetParametersModule',{'moduleLocationRef':ref(e,sc,after),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    for n,t,x in entries: hl(e,sc,r['moduleName'],n,x)
def comp():
    for _ in range(30):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:300] for x in cs['scripts'] if x['errorSummary']][:3]}
HM='(User.Height * User.Scale)'
def user():
    def u(n,d,t,v): return {'name':n,'description':d,'type':{'classStructOrEnum':{'refPath':t}},'defaultValue':{'struct':{'refPath':t},'value':v}}
    call(S+'AddUserVariables',{'system':sr(T),'variablesToAdd':[
        u('User.Color','Couleur de l eau',LC,{'r':0.1,'g':0.55,'b':0.85,'a':1.0}),
        u('User.Scale','Echelle globale',FL,{'value':1.0}),
        u('User.LifeTime','Duree de la vague (s)',FL,{'value':3.0}),
        u('User.Height','Hauteur de la vague (cm)',FL,{'value':300.0}),
        u('User.Width','Largeur du front (cm)',FL,{'value':700.0}),
        u('User.Travel','Avancee de la crete (cm)',FL,{'value':500.0}),
        u('User.Intensity','Eclat de l ecume',FL,{'value':1.2})]})
def materiau():
    if not call(A+'exists',{'path':TP}):
        call(TX+'import_file',{'folder_path':'/Game/VFXCreator/Textures/Vague','asset_name':'T_WaveWater','source_file':'C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/textures/vague/T_WaveWater.png'})
    if not call(A+'exists',{'path':IP}):
        call(MI+'create',{'folder_path':'/Game/VFXCreator/Materials','asset_name':'MI_WaveWater_Panner','parent':sr('/Game/VFXCreator/Materials/M_VFXC_Panner')})
    call(MI+'set_texture_parameter',{'instance':sr(IP),'name':'Texture','value':sr(TP)})
    for n,v in (('PanU',-0.5),('PanV',0.0),('FresnelWeight',0.5),('FresnelExp',3.0),('Intensity',1.0)):
        call(MI+'set_scalar_parameter',{'instance':sr(IP),'name':n,'value':v})
    call(A+'save_assets',{'asset_paths':[TP,IP]})
def ruban(e):
    call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':'/Niagara/DefaultAssets/Templates/Emitters/StaticBeam.StaticBeam'},'emitterName':e})
    call(S+'SetStackInputData',{'stackInputRef':ref(e,EU,'EmitterState',['Loop Behavior']),'inputData':{'struct':{'refPath':X+'Enum'},'value':{'enum':{'refPath':LOOP},'enumName':'ENiagara_EmitterStateOptions::NewEnumerator1','displayName':'Once'}}})
    hl(e,EU,'EmitterState','Loop Duration','User.LifeTime * 1.05')
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Count','%d'%(K*M))
    hl(e,SP,'InitializeParticle','Lifetime','User.LifeTime')
    for m,sc in (('BeamEmitterSetup',EU),('SpawnBeam',SP),('BeamWidth',SP)):
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,sc,m),'bEnabled':False})
    I='(Particles.UniqueID * 1.0)'
    setp(e,SP,[('Particles.CgB',FL,'floor(%s / %d.0)'%(I,M))])
    setp(e,SP,[('Particles.CgJ',FL,'(%s - Particles.CgB * %d.0)'%(I,M))])
    setp(e,SP,[('Particles.CgS',FL,'abs(frac(Particles.CgB * 0.5) * 2.0 - saturate((Particles.CgJ - 1.0) / %d.0))'%(M-3)),
               ('Particles.CgY',FL,'(Particles.CgB / %d.0) * 2.0 - 1.0'%(K-1)),('Particles.RibbonLinkOrder',FL,I)])
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr(IP),'FacingMode':'Custom','TessellationMode':'Disabled','SortOrderHint':3})}})
    call(S+'SetEmitterData',{'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-1500,'y':-900,'z':-100},'max':{'x':1500,'y':900,'z':1200},'isValid':True}})}})
def phase(e):
    # attributs communs : phase, hauteur, position de la crete
    a='saturate(Particles.NormalizedAge)'
    setp(e,UP,[('Particles.WvPhi',FL,'saturate(%s * 1.12 - 0.12 * Particles.CgY * Particles.CgY)'%a)],'Color')
    setp(e,UP,[('Particles.WvH',FL,'%s * (1.0 - 0.3 * Particles.CgY * Particles.CgY) * smoothstep(0.0, 0.35, Particles.WvPhi) * (1.0 - 0.85 * smoothstep(0.62, 0.95, Particles.WvPhi))'%HM),
               ('Particles.WvXc',FL,'(-0.5 + Particles.WvPhi) * User.Travel * User.Scale')],'Color')
def corps_pos(s):
    back='float3(Particles.WvXc - 2.4 * %s * (1.0 - saturate(%s / 0.65)), 0.0, Particles.WvH * (0.5 - 0.5 * cos(3.14159 * saturate(%s / 0.65))))'%(HM,s,s)
    v='saturate((%s - 0.65) / 0.35)'%s
    F='(0.25 * %s + 0.55 * %s * smoothstep(0.3, 0.7, Particles.WvPhi))'%(HM,HM)
    front='float3(Particles.WvXc + %s * %s, 0.0, Particles.WvH * pow(1.0 - %s, 1.6))'%(F,v,v)
    return 'lerp(%s, %s, step(0.65, %s))'%(back,front,s)
def finish(e,posfn,foam):
    yv='float3(0.0, Particles.CgY * 0.5 * User.Width * User.Scale, 0.0)'
    setp(e,UP,[('Particles.WvP0',V3,posfn('Particles.CgS')),('Particles.WvP1',V3,posfn('saturate(Particles.CgS + 0.02)'))],'Color')
    zr='saturate(Particles.WvP0.z / max(%s, 1.0))'%HM
    col='lerp(lerp(User.Color.rgb * 0.3, User.Color.rgb, %s), float3(1.0, 1.0, 1.0) * User.Intensity, %s)'%(zr,foam)
    setp(e,UP,[('Particles.Position',POS,'Particles.WvP0 + %s'%yv),
               ('Particles.RibbonFacing',V3,'normalize(cross(Particles.WvP1 - Particles.WvP0 + float3(0.0001, 0.0, 0.0), float3(0.0, 1.0, 0.0)))'),
               ('Particles.RibbonWidth',FL,'(User.Width * User.Scale / %d.0) * 1.15 * step(0.5, Particles.CgJ) * step(Particles.CgJ, %d.5)'%(K-1,M-2)),
               ('Particles.Color',LC,'float4(%s, 0.92 * (1.0 - smoothstep(0.88, 1.0, saturate(Particles.NormalizedAge))))'%col)],'Color')
    call(S+'SetModuleEnabled',{'moduleRef':ref(e,UP,'Color'),'bEnabled':False})
ETAPE=1
def run():
    o={}
    materiau()
    if not call(A+'exists',{'path':T}):
        call(S+'CreateNiagaraSystem',{'assetName':T.split('/')[-1],'assetPath':T.rsplit('/',1)[0],'templateSystem':{'refPath':'/Niagara/DefaultAssets/DefaultSystem.DefaultSystem'}})
    if 'Fountain' in ems(): call(S+'RemoveEmitter',{'emitterToRemove':ref('Fountain')})
    names=[u['name'] for u in call(S+'GetUserVariables',{'system':sr(T)})['userVariables']]
    if 'User.Travel' not in names: user()
    if 'Corps' not in ems():
        ruban('Corps'); phase('Corps')
        finish('Corps',corps_pos,'smoothstep(0.78, 1.0, %s) * smoothstep(0.2, 0.5, Particles.WvPhi)'%('saturate(Particles.WvP0.z / max(%s, 1.0))'%HM))
    o['c']=comp(); o['ems']=ems()
    if not o['c']['err']: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
