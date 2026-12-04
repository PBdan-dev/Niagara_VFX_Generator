# Script pour ProgrammaticToolset.execute_tool_script : constructeur des reprises v2.
# Couches possibles : 'sprite' (OmnidirectionalBurst), 'beam' (StaticBeam, ruban), 'mesh' (UpwardMeshBurst).
# Options : boucle limitee (loops), alignement sur la vitesse, flipbook SubUV, sprite a plat
# (facing + alignement fixe), meshes du moteur. Tout est relie a User.Color / Scale / LifeTime.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,I32,BO,V3='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/Niagara.NiagaraInt32','/Script/Niagara.NiagaraBool','/Script/CoreUObject.Vector3f'
SCR={'emitterSpawnScript':'EmitterSpawnScript','emitterUpdateScript':'EmitterUpdateScript','particleSpawnScript':'ParticleSpawnScript','particleUpdateScript':'ParticleUpdateScript'}
TPL={'sprite':'/Niagara/DefaultAssets/Templates/Emitters/OmnidirectionalBurst.OmnidirectionalBurst',
     'beam':'/Niagara/DefaultAssets/Templates/Emitters/StaticBeam.StaticBeam',
     'mesh':'/Niagara/DefaultAssets/Templates/Emitters/UpwardMeshBurst.UpwardMeshBurst'}
MOD={'rot':'/Niagara/Modules/Update/Orientation/SpriteRotationRate.SpriteRotationRate',
     'face':'/Niagara/Modules/Update/Renderers/Sprite/SpriteFacingAndAlignment.SpriteFacingAndAlignment',
     'shape':'/Niagara/Modules/Spawn/Location/V2/ShapeLocation.ShapeLocation',
     'subuv':'/Niagara/Modules/Update/SubUV/SubUVAnimation.SubUVAnimation'}
ENUM_LOOP='/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions'
M='/Game/VFXCreator/Materials/'
V2=M+'V2/'
GLOW='/Game/Hack_And_Slash_FX/Materials/Glow/MI_VFX_Glow_2'
AGE='Particles.NormalizedAge'
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def L(kind, name, mat, **k):
    d=dict(kind=kind, name=name, mat=mat, n=1, interval=None, loops=None, life=('1.0','1.0'), col='float4(User.Color.rgb, 1.0)',
           size=('100.0','100.0'), sf='float2(1.0, 1.0)', alpha='1.0', rot=(0.0,0.0), off='float3(0.0, 0.0, 0.0)',
           rad='1.0', vel=('0.0','0.0'), vorig='float3(0.0, 0.0, 0.0)', grav='float3(0.0, 0.0, 0.0)', drag=1.0,
           rotrate=None, facing=None, align=None, velalign=False, subuv=None, pivot=(0.5,0.5), hint=0, bounds=800.0,
           beam_end='float3(0.0, 0.0, 600.0)', width='20.0', jitter='0.0', tiling=200.0, mesh=None, meshscale='float3(1.0, 1.0, 1.0)', msf='float3(1.0, 1.0, 1.0)')
    d.update(k); return d
def build(T, lt, layers, et, user=None):
    def ref(e,s='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':s,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
    W={}
    def where(e,m):
        if (e,m) not in W:
            t=call(S+'GetEmitterTopology', {'emitterRef':ref(e)})
            for k,v in t.items():
                if k in SCR and isinstance(v,dict):
                    for mm in v.get('modules',[]): W[(e,mm['moduleName'])]=SCR[k]
        return W.get((e,m))
    def forget(e):
        for k in [k for k in W if k[0]==e]: W.pop(k)
    def hl(e,m,st,x): call(S+'SetStackInputData', {'stackInputRef':ref(e,where(e,m),m,st),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
    def val(e,m,st,t,v): call(S+'SetStackInputData', {'stackInputRef':ref(e,where(e,m),m,st),'inputData':{'struct':{'refPath':t},'value':v}})
    def addmod(e,script,path,name):
        if not where(e,name):
            call(S+'AddModule', {'moduleLocationRef':ref(e,script,''),'moduleAsset':{'refPath':path}}); forget(e)
    def comp():
        for i in range(10):
            cs=call(S+'GetSystemCompileState', {'system':sr(T)})
            if not cs['bIsCompiling'] and not cs['bIsStale']: break
        iss=call(S+'GetStackIssues', {'system':sr(T)})
        return {'ok':not cs['bIsCompiling'] and not cs['bHasErrors'] and not cs['bIsStale'] and iss['numErrors']==0,'err':iss['numErrors'],'warn':iss['numWarnings'],
                'msg':[s['errorSummary'][:160] for s in cs['scripts'] if s['errorSummary']][:2]}
    if not call(A+'exists', {'path':T}):
        call(S+'CreateNiagaraSystem', {'assetName':T.split('/')[-1],'assetPath':T.rsplit('/',1)[0],'templateSystem':{'refPath':'/Niagara/DefaultAssets/DefaultSystem.DefaultSystem'}})
    call('EditorToolset.EditorAppToolset.OpenEditorForAsset', {'assetPath':T})
    if 'Fountain' in [e['emitterName'] for e in call(S+'GetSystemSummary', {'system':sr(T)})['emitters']]: call(S+'RemoveEmitter', {'emitterToRemove':ref('Fountain')})
    uc=user or {'r':1,'g':1,'b':1,'a':1}
    call(S+'AddUserVariables', {'system':sr(T),'variablesToAdd':[
      {'name':'User.Color','description':'Teinte','type':{'classStructOrEnum':{'refPath':LC}},'defaultValue':{'struct':{'refPath':LC},'value':uc}},
      {'name':'User.Scale','description':'Echelle (1 par defaut)','type':{'classStructOrEnum':{'refPath':FL}},'defaultValue':{'struct':{'refPath':FL},'value':{'value':1.0}}},
      {'name':'User.LifeTime','description':'Duree de reference en secondes','type':{'classStructOrEnum':{'refPath':FL}},'defaultValue':{'struct':{'refPath':FL},'value':{'value':lt}}}]})
    steps=[]
    for d in layers:
        e=d['name']
        if e not in [x['emitterName'] for x in call(S+'GetSystemSummary', {'system':sr(T)})['emitters']]:
            call(S+'AddEmitter', {'system':sr(T),'templateEmitter':{'refPath':TPL[d['kind']]},'emitterName':e}); forget(e)
        val(e,'SpawnBurst_Instantaneous',['Spawn Count'],I32,{'value':d['n']})
        if d['interval']:
            lb='NewEnumerator2' if d['loops'] else 'NewEnumerator0'
            val(e,'EmitterState',['Loop Behavior'],X+'Enum',{'enum':{'refPath':ENUM_LOOP},'enumName':'ENiagara_EmitterStateOptions::'+lb,'displayName':'Multiple' if d['loops'] else 'Infinite'})
            if d['loops']: val(e,'EmitterState',['Loop Count'],I32,{'value':d['loops']})
            hl(e,'EmitterState',['Loop Duration'],'User.LifeTime * '+d['interval'])
        else:
            hl(e,'EmitterState',['Loop Duration'],'User.LifeTime')
        if d['kind']=='beam':
            hl(e,'InitializeParticle',['Lifetime'],'User.LifeTime * '+d['life'][1])
            hl(e,'BeamEmitterSetup',['Beam End'],d['beam_end']+' * User.Scale')
            hl(e,'BeamWidth',['Beam Width'],d['width']+' * User.Scale')
            hl(e,'Color',['Color'],d['col'])
            hl(e,'Color',['Scale Alpha'],d['alpha'])
            if d['jitter']!='0.0':
                addmod(e,'ParticleSpawnScript',MOD['shape'],'ShapeLocation')
                hl(e,'ShapeLocation',['Sphere Radius'],d['jitter']+' * User.Scale')
            rd=json.loads(call(S+'GetRendererData', {'rendererRef':ref(e,ri=0)})['propertyValues'])
            uv=rd['UV0Settings']; uv['distributionMode']='TiledOverRibbonLength'; uv['tilingLength']=d['tiling']
            call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr(d['mat']),'UV0Settings':uv,'SortOrderHint':d['hint']})}})
        else:
            hl(e,'InitializeParticle',['Lifetime Min'],'User.LifeTime * '+d['life'][0]); hl(e,'InitializeParticle',['Lifetime Max'],'User.LifeTime * '+d['life'][1])
            hl(e,'InitializeParticle',['Color'],d['col'])
            if d['kind']=='sprite':
                hl(e,'InitializeParticle',['Uniform Sprite Size Min'],d['size'][0]+' * User.Scale'); hl(e,'InitializeParticle',['Uniform Sprite Size Max'],d['size'][1]+' * User.Scale')
                val(e,'InitializeParticle',['Sprite Rotation Angle Min'],FL,{'value':d['rot'][0]}); val(e,'InitializeParticle',['Sprite Rotation Angle Max'],FL,{'value':d['rot'][1]})
                hl(e,'ScaleSpriteSize',['Scale Factor'],d['sf'])
            else:
                # Mesh : echelle non uniforme, pas de rotation ni de vitesse d'origine.
                val(e,'InitializeParticle',['Mesh Scale Mode'],X+'Enum',{'enum':{'refPath':'/Niagara/Enums/ENiagara_SizeScaleMode.ENiagara_SizeScaleMode'},'enumName':'ENiagara_SizeScaleMode::NewEnumerator4','displayName':'Non-Uniform'})
                hl(e,'InitializeParticle',['Mesh Scale'],d['meshscale']+' * User.Scale')
                for mm,sc in (('InitialMeshOrientation','ParticleSpawnScript'),('UpdateMeshOrientation','ParticleUpdateScript'),('AddVelocity','ParticleSpawnScript')):
                    if where(e,mm): call(S+'SetModuleEnabled', {'moduleRef':ref(e,sc,mm),'bEnabled':False})
                if where(e,'ScaleMeshSize'): hl(e,'ScaleMeshSize',['Scale Factor'],d['msf'])
            val(e,'InitializeParticle',['UsePositionOffset'],BO,{'value':-1})
            hl(e,'InitializeParticle',['Position Offset'],d['off']+' * User.Scale')
            if where(e,'ShapeLocation'): hl(e,'ShapeLocation',['Sphere Radius'],d['rad']+' * User.Scale')
            if where(e,'AddVelocity') and d['kind']=='sprite':
                hl(e,'AddVelocity',['Velocity Speed','Minimum'],d['vel'][0]+' * User.Scale'); hl(e,'AddVelocity',['Velocity Speed','Maximum'],d['vel'][1]+' * User.Scale')
                hl(e,'AddVelocity',['Origin Offset'],'('+d['off']+' + '+d['vorig']+') * User.Scale')
            if where(e,'GravityForce'): hl(e,'GravityForce',['Gravity'],d['grav']+' * User.Scale')
            if where(e,'Drag'): val(e,'Drag',['Drag'],FL,{'value':d['drag']})
            if where(e,'ScaleColor'): hl(e,'ScaleColor',['Scale Alpha'],d['alpha'])
            if d['rotrate']:
                addmod(e,'ParticleUpdateScript',MOD['rot'],'SpriteRotationRate'); hl(e,'SpriteRotationRate',['Rotation Rate'],d['rotrate'])
            pv={'SortOrderHint':d['hint']} if d['kind']=='mesh' else {'Material':sr(d['mat']),'SortOrderHint':d['hint']}
            if d['kind']=='sprite':
                pv.update({'PivotInUVSpace':{'x':d['pivot'][0],'y':d['pivot'][1]},'SubImageSize':{'x':d['subuv'] or 1,'y':d['subuv'] or 1}})
                if d['subuv']:
                    addmod(e,'ParticleUpdateScript',MOD['subuv'],'SubUVAnimation')
                if d['facing'] or d['align']:
                    addmod(e,'ParticleUpdateScript',MOD['face'],'SpriteFacingAndAlignment')
                    if d['facing']:
                        val(e,'SpriteFacingAndAlignment',['WriteFacing'],BO,{'value':-1}); val(e,'SpriteFacingAndAlignment',['Sprite Facing'],V3,dict(zip('xyz',d['facing']))); pv['FacingMode']='CustomFacingVector'
                    else:
                        val(e,'SpriteFacingAndAlignment',['WriteFacing'],BO,{'value':0})
                    if d['align']:
                        val(e,'SpriteFacingAndAlignment',['WriteAlignment'],BO,{'value':-1}); val(e,'SpriteFacingAndAlignment',['Sprite Alignment'],V3,dict(zip('xyz',d['align']))); pv['Alignment']='CustomAlignment'
                    else:
                        val(e,'SpriteFacingAndAlignment',['WriteAlignment'],BO,{'value':0}); pv['Alignment']='Unaligned'
                elif d['velalign']: pv['Alignment']='VelocityAligned'
            call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(pv)}})
            if d['kind']=='mesh' and d['mesh']:
                rd=json.loads(call(S+'GetRendererData', {'rendererRef':ref(e,ri=0)})['propertyValues'])
                ms=rd.get('Meshes') or []
                if ms:
                    ms[0]['mesh']={'refPath':d['mesh']+'.'+d['mesh'].split('/')[-1]}
                    call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Meshes':ms,'bOverrideMaterials':True,'OverrideMaterials':[{'explicitMat':sr(d['mat'])}]})}})
        b=d['bounds']
        call(S+'SetEmitterData', {'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-b,'y':-b,'z':-200},'max':{'x':b,'y':b,'z':b+600},'isValid':True}})}})
        c=comp(); steps.append([e,c])
        if not c['ok']: return {'steps':steps}
    call(S+'SetSystemData', {'system':sr(T),'systemData':{'propertyValues':json.dumps({'EffectType':sr('/Game/VFXCreator/EffectTypes/'+et)})}})
    c=comp(); steps.append(['ET',c])
    return {'steps':steps,'saved':call(A+'save_assets', {'asset_paths':[T]}) if c['ok'] else None}

def run():
    # Iteration 2 : effets plus grands et plus lumineux, colonnes sur un cylindre VFX ouvert (sans couvercle).
    out={}
    W2=V2+'MI_V2_'
    CYL='/Game/Hack_And_Slash_FX/Meshes/SM_VFX_Cylinder'
    out['Water']=build('/Game/VFXCreator/Templates/Flux/NS_T_Water_v2', 1.0, [
      L('sprite','Gouttes',W2+'WaterDrop_Flux',n=40,life=('0.45','0.85'),col='float4(User.Color.rgb * 1.8, 1.0)',size=('26.0','50.0'),sf='float2(0.5, 1.6)',
        alpha='1.0 - pow('+AGE+', 2.0)',off='float3(0.0, 0.0, 20.0)',rad='35.0',vel=('450.0','900.0'),vorig='float3(0.0, 0.0, -80.0)',grav='float3(0.0, 0.0, -980.0)',drag=0.6,velalign=True,hint=4),
      L('sprite','Couronne',W2+'WaterCrown_Flipbook_4x4',n=1,life=('0.75','0.75'),col='float4(User.Color.rgb * 1.8, 1.0)',size=('460.0','460.0'),
        sf='float2(0.85 + 0.35 * saturate('+AGE+' * 3.0), (0.25 + 0.9 * saturate('+AGE+' * 4.0)) * (1.0 - 0.45 * saturate(('+AGE+' - 0.5) * 2.0)))',alpha='1.0',pivot=(0.5,0.95),subuv=4,hint=3),
      L('sprite','CouronneNette',W2+'WaterCrown_Flux',n=1,life=('0.6','0.6'),col='float4(User.Color.rgb * 1.5, 1.0)',size=('300.0','300.0'),
        sf='float2(0.7 + 0.5 * saturate('+AGE+' * 3.0), 0.3 + 0.9 * saturate('+AGE+' * 5.0) - 0.5 * saturate(('+AGE+' - 0.5) * 2.0))',alpha='1.0 - pow('+AGE+', 3.0)',pivot=(0.5,0.95),hint=3),
      L('sprite','Bruine',W2+'WaterMist_Flux',n=9,life=('0.5','0.95'),col='float4(User.Color.rgb * 1.4, 0.8)',size=('100.0','200.0'),sf='float2(1.0, 1.0) * (0.6 + 0.8 * '+AGE+')',
        alpha='0.7 * (1.0 - '+AGE+')',off='float3(0.0, 0.0, 50.0)',rad='45.0',vel=('120.0','300.0'),vorig='float3(0.0, 0.0, -40.0)',grav='float3(0.0, 0.0, -200.0)',drag=2.0,rot=(0.0,360.0),hint=2),
      L('sprite','Onde',W2+'HealRing_Flux',n=1,life=('0.8','0.8'),col='float4(User.Color.rgb * 1.4, 1.0)',size=('200.0','200.0'),sf='float2(1.0, 1.0) * (1.0 + 3.0 * '+AGE+')',
        alpha='1.0 - '+AGE,off='float3(0.0, 0.0, 3.0)',facing=(0.0,0.0,1.0),align=(1.0,0.0,0.0),hint=1),
      L('sprite','Onde2',W2+'HealRing_Flux',n=1,life=('1.0','1.0'),col='float4(User.Color.rgb, 0.8)',size=('100.0','100.0'),sf='float2(1.0, 1.0) * (1.0 + 4.0 * saturate(('+AGE+' - 0.2) / 0.8))',
        alpha='saturate(('+AGE+' - 0.2) * 5.0) * (1.0 - '+AGE+')',off='float3(0.0, 0.0, 3.0)',facing=(0.0,0.0,1.0),align=(1.0,0.0,0.0),hint=1),
      L('sprite','Reflet',GLOW,n=1,life=('0.25','0.25'),col='float4(User.Color.rgb * 2.0, 0.9)',size=('280.0','280.0'),alpha='1.0 - '+AGE,off='float3(0.0, 0.0, 50.0)',hint=5)],
      'ET_Water', {'r':0.55,'g':0.82,'b':1.0,'a':1})
    out['Heal']=build('/Game/VFXCreator/Templates/Flux/NS_T_Heal_v2', 1.6, [
      L('mesh','Colonne',W2+'HealColumn',n=1,life=('1.0','1.0'),col='float4(User.Color.rgb * 1.2, 0.6)',meshscale='float3(0.7, 0.7, 3.2)',mesh=CYL,
        msf='float3(1.0, 1.0, 0.4 + 0.6 * saturate('+AGE+' * 3.0))',alpha='saturate('+AGE+' * 4.0) * (1.0 - pow('+AGE+', 2.0))',off='float3(0.0, 0.0, 0.0)',hint=2)],
      'ET_Heal', {'r':0.45,'g':1.0,'b':0.55,'a':1})
    out['LevelUp']=build('/Game/VFXCreator/Templates/Flux/NS_T_LevelUp_v2', 1.5, [
      L('mesh','Colonne',W2+'LevelColumn',n=1,life=('1.0','1.0'),col='float4(User.Color.rgb * 1.4, 0.7)',meshscale='float3(0.6, 0.6, 4.0)',mesh=CYL,
        msf='float3(1.0, 1.0, 0.2 + 0.8 * saturate('+AGE+' * 5.0))',alpha='saturate('+AGE+' * 6.0) * (1.0 - pow('+AGE+', 1.5))',hint=2),
      L('sprite','Rayon','/Game/VFXCreator/Materials/MI_LevelUp_Flux',n=1,life=('0.8','0.8'),col='float4(User.Color.rgb * 1.8, 1.0)',size=('200.0','200.0'),
        sf='float2(0.8, 0.5 + 2.0 * saturate('+AGE+' * 5.0))',alpha='1.0 - pow('+AGE+', 2.0)',pivot=(0.5,1.0),align=(0.0,0.0,1.0),hint=3),
      L('sprite','Eclats',W2+'LevelShard_Flux',n=22,life=('0.6','1.0'),col='float4(User.Color.rgb * 2.0, 1.0)',size=('36.0','64.0'),sf='float2(0.5, 1.0)',alpha='1.0 - pow('+AGE+', 2.0)',
        off='float3(0.0, 0.0, 30.0)',rad='50.0',vel=('300.0','650.0'),vorig='float3(0.0, 0.0, -160.0)',grav='float3(0.0, 0.0, -200.0)',drag=1.5,velalign=True,hint=4)],
      'ET_LevelUp', {'r':1.0,'g':0.82,'b':0.35,'a':1})
    return out
