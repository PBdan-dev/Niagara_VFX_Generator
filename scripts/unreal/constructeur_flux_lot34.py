# Script pour ProgrammaticToolset.execute_tool_script (copie dans l'argument "script").
# Construit les versions Flux des lots 3 et 4 : un systeme par type, des couches
# OmnidirectionalBurst (moteur, CPU), toutes reliees a User.Color / User.Scale / User.LifeTime.
# Variable TYPES (en bas) : les types a construire lors de cet appel.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,I32='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/Niagara.NiagaraInt32'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
M='/Game/VFXCreator/Materials/'
GLOW='/Game/Hack_And_Slash_FX/Materials/Glow/MI_VFX_Glow_2'
OMNI='/Niagara/DefaultAssets/Templates/Emitters/OmnidirectionalBurst.OmnidirectionalBurst'
ROT='/Niagara/Modules/Update/Orientation/SpriteRotationRate.SpriteRotationRate'
FACE='/Niagara/Modules/Update/Renderers/Sprite/SpriteFacingAndAlignment.SpriteFacingAndAlignment'
AGE='Particles.NormalizedAge'
FOREVER='3600.0'
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def L(name, mat, **k):
    d=dict(name=name, mat=mat, n=1, loop=None, life=(1.0,1.0), forever=False, col='float4(User.Color.rgb, 1.0)',
           size=(100.0,100.0), sf='float2(1.0, 1.0)', alpha='1.0', rot=(0.0,0.0), off='float3(0.0, 0.0, 0.0)',
           rad=1.0, vel=(0.0,0.0), vorig='float3(0.0, 0.0, 0.0)', grav='float3(0.0, 0.0, 0.0)', drag=1.0,
           rotrate=None, facing=None, pivot=(0.5,0.5), hint=0, bounds=600.0)
    d.update(k); return d
# --- Designs (LifeTime par defaut, couches) ---
DESIGN={
 'Fire':(1.0,'loop',[
   L('Flammes',M+'MI_Fire_Flux',n=2,loop='0.08',life=(0.55,0.9),col='float4(User.Color.rgb * 0.95, 1.0)',size=(120.0,170.0),
     sf='float2(0.62, 1.0) * (0.5 + 0.8 * '+AGE+' * (1.3 - '+AGE+'))',alpha='1.0 - pow(saturate(('+AGE+' - 0.25) / 0.75), 1.3)',
     rot=(-6.0,6.0),off='float3(0.0, 0.0, 10.0)',rad=22.0,grav='float3(0.0, 0.0, 180.0)',pivot=(0.5,0.92),hint=2),
   L('Braises',GLOW,n=1,loop='0.15',life=(0.6,1.0),col='float4(User.Color.rgb * 2.5, 1.0)',size=(6.0,12.0),alpha='1.0 - '+AGE,
     off='float3(0.0, 0.0, 60.0)',rad=40.0,vel=(20.0,60.0),grav='float3(0.0, 0.0, 220.0)',hint=3)]),
 'Heal':(1.6,'once',[
   L('Croix',M+'MI_Heal_Flux',n=9,life=(0.6,1.0),col='float4(User.Color.rgb * 1.5, 1.0)',size=(28.0,50.0),
     sf='float2(1.0, 1.0) * saturate('+AGE+' * 6.0)',alpha='1.0 - pow('+AGE+', 2.0)',rot=(-12.0,12.0),off='float3(0.0, 0.0, 40.0)',
     rad=70.0,vel=(60.0,120.0),vorig='float3(0.0, 0.0, -60.0)',grav='float3(0.0, 0.0, 60.0)',drag=1.5,hint=3),
   L('Lueur',GLOW,life=(0.7,0.7),col='float4(User.Color.rgb * 1.2, 0.6)',size=(260.0,260.0),
     sf='float2(1.0, 1.0) * (0.6 + 0.4 * '+AGE+')',alpha='1.0 - '+AGE,off='float3(0.0, 0.0, 60.0)',hint=1)]),
 'Shield':(1.0,'once',[
   L('Bulle',M+'MI_Shield_Flux',forever=True,col='float4(User.Color.rgb * 1.2, 0.9)',size=(280.0,280.0),
     sf='float2(1.0, 1.0) * (1.0 + 0.03 * sin(Particles.Age * 3.0 / User.LifeTime))',
     alpha='saturate(Particles.Age * 4.0) * (0.85 + 0.15 * sin(Particles.Age * 5.0 / User.LifeTime))',off='float3(0.0, 0.0, 110.0)',hint=2)]),
 'Lightning':(0.5,'once',[
   L('Eclairs',M+'MI_Lightning_Flux',n=3,life=(0.5,1.0),col='float4(User.Color.rgb * 1.8, 1.0)',size=(240.0,300.0),
     sf='float2(0.5, 1.0)',alpha='saturate((frac('+AGE+' * 5.0 + Particles.UniqueID * 0.37) - 0.3) * 20.0) * (1.0 - '+AGE+')',
     rot=(-25.0,25.0),off='float3(0.0, 0.0, 150.0)',rad=40.0,hint=3),
   L('Flash',GLOW,life=(1.0,1.0),col='float4(User.Color.rgb * 2.0, 0.8)',size=(380.0,380.0),alpha='1.0 - '+AGE,off='float3(0.0, 0.0, 120.0)',hint=1)]),
 'MagicCircle':(2.0,'once',[
   L('Cercle',M+'MI_MagicCircle_Flux',forever=True,col='float4(User.Color.rgb * 1.3, 1.0)',size=(420.0,420.0),
     alpha='saturate(Particles.Age * 3.0)',off='float3(0.0, 0.0, 3.0)',rotrate='20.0',facing=(0.0,0.0,1.0),hint=1),
   L('Particules',M+'MI_Pickup_Flux',n=1,loop='0.12',life=(0.5,0.75),col='float4(User.Color.rgb * 1.5, 1.0)',size=(10.0,18.0),
     alpha='sin(3.1416 * '+AGE+')',off='float3(0.0, 0.0, 20.0)',rad=180.0,grav='float3(0.0, 0.0, 60.0)',hint=2)]),
 'Portal':(1.0,'once',[
   L('Spirale',M+'MI_Portal_Flux',forever=True,col='float4(User.Color.rgb * 1.2, 1.0)',size=(320.0,320.0),
     alpha='saturate(Particles.Age * 3.0)',off='float3(0.0, 0.0, 170.0)',rotrate='90.0',facing=(-1.0,0.0,0.0),hint=1),
   L('Coeur',M+'MI_Portal_Flux',forever=True,col='float4(User.Color.rgb * 0.8, 0.7)',size=(200.0,200.0),
     alpha='0.7 * saturate(Particles.Age * 3.0)',off='float3(0.0, 0.0, 170.0)',rotrate='-140.0',facing=(-1.0,0.0,0.0),hint=2),
   L('Aspiration',M+'MI_Pickup_Flux',n=1,loop='0.06',life=(0.7,0.9),col='float4(User.Color.rgb * 1.5, 1.0)',size=(10.0,18.0),
     alpha='sin(3.1416 * '+AGE+')',off='float3(0.0, 0.0, 170.0)',rad=170.0,vel=(-230.0,-150.0),drag=0.5,hint=3)]),
 'Pickup':(1.0,'once',[
   L('Etoile',M+'MI_Pickup_Flux',forever=True,col='float4(User.Color.rgb * 1.4, 1.0)',size=(110.0,110.0),
     sf='float2(1.0, 1.0) * (0.9 + 0.1 * sin(Particles.Age * 5.0))',alpha='saturate(Particles.Age * 4.0)',
     off='float3(0.0, 0.0, 70.0)',rotrate='45.0',hint=3),
   L('Lueur',GLOW,forever=True,col='float4(User.Color.rgb * 0.8, 0.5)',size=(220.0,220.0),alpha='saturate(Particles.Age * 4.0)',off='float3(0.0, 0.0, 70.0)',hint=1),
   L('Etincelles',M+'MI_Pickup_Flux',n=1,loop='0.2',life=(0.6,0.9),col='float4(User.Color.rgb * 1.5, 1.0)',size=(12.0,22.0),
     alpha='sin(3.1416 * '+AGE+')',off='float3(0.0, 0.0, 70.0)',rad=60.0,grav='float3(0.0, 0.0, 40.0)',hint=2)]),
 'LevelUp':(1.5,'once',[
   L('Colonne',M+'MI_LevelUp_Flux',life=(1.0,1.0),col='float4(User.Color.rgb * 1.4, 1.0)',size=(150.0,150.0),
     sf='float2(1.0, 2.6) * (0.3 + 0.7 * saturate('+AGE+' * 5.0))',alpha='1.0 - pow(saturate(('+AGE+' - 0.4) / 0.6), 1.5)',pivot=(0.5,0.97),hint=2),
   L('Etoiles',M+'MI_Pickup_Flux',n=14,life=(0.6,1.0),col='float4(User.Color.rgb * 1.5, 1.0)',size=(14.0,30.0),alpha='1.0 - '+AGE,
     off='float3(0.0, 0.0, 30.0)',rad=70.0,vel=(150.0,320.0),vorig='float3(0.0, 0.0, -120.0)',grav='float3(0.0, 0.0, 80.0)',hint=3),
   L('Anneau',M+'MI_MagicCircle_Flux',life=(0.4,0.4),col='float4(User.Color.rgb * 1.2, 1.0)',size=(120.0,120.0),
     sf='float2(1.0, 1.0) * (1.0 + 2.0 * '+AGE+')',alpha='1.0 - '+AGE,off='float3(0.0, 0.0, 3.0)',facing=(0.0,0.0,1.0),hint=1)]),
 'Dust':(0.8,'once',[
   L('Nuages',M+'MI_Dust_Flux',n=6,life=(0.6,1.0),col='float4(User.Color.rgb * 0.85, 1.0)',size=(70.0,120.0),
     sf='float2(1.0, 0.55) * (0.5 + 0.8 * pow('+AGE+', 0.5))',alpha='1.0 - pow(saturate(('+AGE+' - 0.2) / 0.8), 1.3)',
     off='float3(0.0, 0.0, 15.0)',rad=30.0,vel=(80.0,200.0),vorig='float3(0.0, 0.0, 10.0)',grav='float3(0.0, 0.0, 30.0)',drag=4.0,pivot=(0.5,0.8),hint=1)]),
 'Water':(0.9,'once',[
   L('Gerbe',M+'MI_Water_Flux',life=(1.0,1.0),col='float4(User.Color.rgb, 1.0)',size=(220.0,220.0),
     sf='float2(0.8 + 0.4 * saturate('+AGE+' * 3.0), 0.2 + 1.0 * saturate('+AGE+' * 3.5))',
     alpha='1.0 - pow(saturate(('+AGE+' - 0.35) / 0.65), 1.2)',pivot=(0.5,0.95),hint=2),
   L('Gouttes',GLOW,n=12,life=(0.5,0.9),col='float4(User.Color.rgb * 1.6, 1.0)',size=(10.0,20.0),alpha='1.0 - '+AGE,
     off='float3(0.0, 0.0, 20.0)',rad=20.0,vel=(250.0,450.0),vorig='float3(0.0, 0.0, -80.0)',grav='float3(0.0, 0.0, -980.0)',drag=0.5,hint=3),
   L('Onde',M+'MI_Shield_Flux',life=(0.7,0.7),col='float4(User.Color.rgb * 0.8, 1.0)',size=(120.0,120.0),
     sf='float2(1.0, 1.0) * (1.0 + 2.2 * '+AGE+')',alpha='1.0 - '+AGE,off='float3(0.0, 0.0, 3.0)',facing=(0.0,0.0,1.0),hint=1)]),
 'Ambient':(4.0,'loop',[
   L('Feuilles',M+'MI_Ambient_Flux',n=1,loop='0.04',life=(0.8,1.0),col='float4(User.Color.rgb * 0.9, 1.0)',size=(28.0,46.0),
     sf='float2(0.55, 1.0)',alpha='saturate('+AGE+' * 6.0) * saturate((1.0 - '+AGE+') * 6.0)',rot=(0.0,360.0),rotrate='60.0',
     off='float3(0.0, 0.0, 350.0)',rad=450.0,vel=(10.0,40.0),grav='float3(0.0, 0.0, -40.0)',drag=1.5,hint=2,bounds=900.0),
   L('Lucioles',GLOW,n=1,loop='0.06',life=(0.5,0.75),col='float4(User.Color.rgb * 2.5, 1.0)',size=(8.0,14.0),
     alpha='pow(sin(3.1416 * '+AGE+'), 2.0)',off='float3(0.0, 0.0, 200.0)',rad=400.0,vel=(10.0,30.0),hint=3,bounds=900.0)]),
}
def build(typ):
    T='/Game/VFXCreator/Templates/NS_T_'+typ+'_Flux'
    lt,mode,layers=DESIGN[typ]
    def ref(e,s='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':s,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
    def hl(e,s,m,st,x): call(S+'SetStackInputData', {'stackInputRef':ref(e,s,m,st),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
    def val(e,s,m,st,t,v): call(S+'SetStackInputData', {'stackInputRef':ref(e,s,m,st),'inputData':{'struct':{'refPath':t},'value':v}})
    def comp():
        for i in range(10):
            cs=call(S+'GetSystemCompileState', {'system':sr(T)})
            if not cs['bIsCompiling'] and not cs['bIsStale']: break
        iss=call(S+'GetStackIssues', {'system':sr(T)})
        return {'ok':not cs['bIsCompiling'] and not cs['bHasErrors'] and not cs['bIsStale'] and iss['numErrors']==0,'err':iss['numErrors'],'warn':iss['numWarnings']}
    if not call(A+'exists', {'path':T}):
        call(S+'CreateNiagaraSystem', {'assetName':'NS_T_'+typ+'_Flux','assetPath':'/Game/VFXCreator/Templates','templateSystem':{'refPath':'/Niagara/DefaultAssets/DefaultSystem.DefaultSystem'}})
    call('EditorToolset.EditorAppToolset.OpenEditorForAsset', {'assetPath':T})
    have=[e['emitterName'] for e in call(S+'GetSystemSummary', {'system':sr(T)})['emitters']]
    if 'Fountain' in have: call(S+'RemoveEmitter', {'emitterToRemove':ref('Fountain')})
    call(S+'AddUserVariables', {'system':sr(T),'variablesToAdd':[
      {'name':'User.Color','description':'Teinte (blanc par defaut)','type':{'classStructOrEnum':{'refPath':LC}},'defaultValue':{'struct':{'refPath':LC},'value':{'r':1,'g':1,'b':1,'a':1}}},
      {'name':'User.Scale','description':'Echelle (1 par defaut)','type':{'classStructOrEnum':{'refPath':FL}},'defaultValue':{'struct':{'refPath':FL},'value':{'value':1.0}}},
      {'name':'User.LifeTime','description':'Duree de reference en secondes','type':{'classStructOrEnum':{'refPath':FL}},'defaultValue':{'struct':{'refPath':FL},'value':{'value':lt}}}]})
    steps=[]
    for d in layers:
        e=d['name']
        have=[x['emitterName'] for x in call(S+'GetSystemSummary', {'system':sr(T)})['emitters']]
        if e not in have: call(S+'AddEmitter', {'system':sr(T),'templateEmitter':{'refPath':OMNI},'emitterName':e})
        val(e,EU,'SpawnBurst_Instantaneous',['Spawn Count'],I32,{'value':d['n']})
        if d['loop']:
            val(e,EU,'EmitterState',['Loop Behavior'],X+'Enum',{'enum':{'refPath':'/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions'},'enumName':'ENiagara_EmitterStateOptions::NewEnumerator0','displayName':'Infinite'})
            hl(e,EU,'EmitterState',['Loop Duration'],'User.LifeTime * '+d['loop'])
        else:
            hl(e,EU,'EmitterState',['Loop Duration'],'User.LifeTime')
        if d['forever']:
            hl(e,SP,'InitializeParticle',['Lifetime Min'],FOREVER); hl(e,SP,'InitializeParticle',['Lifetime Max'],FOREVER)
        else:
            hl(e,SP,'InitializeParticle',['Lifetime Min'],'User.LifeTime * %s'%d['life'][0]); hl(e,SP,'InitializeParticle',['Lifetime Max'],'User.LifeTime * %s'%d['life'][1])
        hl(e,SP,'InitializeParticle',['Color'],d['col'])
        hl(e,SP,'InitializeParticle',['Uniform Sprite Size Min'],'%s * User.Scale'%d['size'][0])
        hl(e,SP,'InitializeParticle',['Uniform Sprite Size Max'],'%s * User.Scale'%d['size'][1])
        val(e,SP,'InitializeParticle',['Sprite Rotation Angle Min'],FL,{'value':d['rot'][0]})
        val(e,SP,'InitializeParticle',['Sprite Rotation Angle Max'],FL,{'value':d['rot'][1]})
        val(e,SP,'InitializeParticle',['UsePositionOffset'],'/Script/Niagara.NiagaraBool',{'value':-1})
        hl(e,SP,'InitializeParticle',['Position Offset'],d['off']+' * User.Scale')
        hl(e,SP,'ShapeLocation',['Sphere Radius'],'%s * User.Scale'%d['rad'])
        hl(e,SP,'AddVelocity',['Velocity Speed','Minimum'],'%s * User.Scale'%d['vel'][0])
        hl(e,SP,'AddVelocity',['Velocity Speed','Maximum'],'%s * User.Scale'%d['vel'][1])
        hl(e,SP,'AddVelocity',['Origin Offset'],'('+d['off']+' + '+d['vorig']+') * User.Scale')
        hl(e,UP,'GravityForce',['Gravity'],d['grav']+' * User.Scale')
        val(e,UP,'Drag',['Drag'],FL,{'value':d['drag']})
        hl(e,UP,'ScaleSpriteSize',['Scale Factor'],d['sf'])
        hl(e,UP,'ScaleColor',['Scale Alpha'],d['alpha'])
        if d['rotrate']:
            mods=[m['moduleName'] for m in call(S+'GetEmitterTopology', {'emitterRef':ref(e)})['particleUpdateScript']['modules']]
            if 'SpriteRotationRate' not in mods: call(S+'AddModule', {'moduleLocationRef':ref(e,UP,''),'moduleAsset':{'refPath':ROT}})
            hl(e,UP,'SpriteRotationRate',['Rotation Rate'],d['rotrate']+' / User.LifeTime')
        pv={'Material':sr(d['mat']),'SortOrderHint':d['hint'],'SubImageSize':{'x':1,'y':1},'PivotInUVSpace':{'x':d['pivot'][0],'y':d['pivot'][1]}}
        if d['facing']:
            # La direction vient de l'attribut Particles.SpriteFacing, ecrit par ce module.
            mods=[m['moduleName'] for m in call(S+'GetEmitterTopology', {'emitterRef':ref(e)})['particleUpdateScript']['modules']]
            if 'SpriteFacingAndAlignment' not in mods: call(S+'AddModule', {'moduleLocationRef':ref(e,UP,''),'moduleAsset':{'refPath':FACE}})
            val(e,UP,'SpriteFacingAndAlignment',['WriteFacing'],'/Script/Niagara.NiagaraBool',{'value':-1})
            val(e,UP,'SpriteFacingAndAlignment',['Sprite Facing'],'/Script/CoreUObject.Vector3f',{'x':d['facing'][0],'y':d['facing'][1],'z':d['facing'][2]})
            val(e,UP,'SpriteFacingAndAlignment',['WriteAlignment'],'/Script/Niagara.NiagaraBool',{'value':0})
            pv.update({'FacingMode':'CustomFacingVector','Alignment':'Unaligned'})
        call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(pv)}})
        b=d['bounds']
        call(S+'SetEmitterData', {'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-b,'y':-b,'z':-200},'max':{'x':b,'y':b,'z':b+400},'isValid':True}})}})
        c=comp(); steps.append([e,c])
        if not c['ok']: return {'steps':steps}
    call(S+'SetSystemData', {'system':sr(T),'systemData':{'propertyValues':json.dumps({'EffectType':sr('/Game/VFXCreator/EffectTypes/ET_'+typ)})}})
    c=comp(); steps.append(['ET',c])
    return {'steps':steps,'saved':call(A+'save_assets', {'asset_paths':[T]}) if c['ok'] else None}
TYPES=['Fire']
def run():
    return {t:build(t) for t in TYPES}
