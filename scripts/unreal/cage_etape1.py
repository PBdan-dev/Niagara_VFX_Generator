# Script execute_tool_script (2026-12-03, exercice 01) : NS_C_LightningCage, etape 1.
# Cree le systeme dans Test/Exercice_01, ajoute les User Parameters, puis deux rubans proceduraux :
# - Barreaux : User.BarCount barreaux verticaux, 14 points chacun (1er et dernier de largeur nulle = saut invisible
#   entre barreaux), zigzag par bruit 2 octaves, regeneres a 14 Hz (graine = floor(Engine.Time * 14)), scintillement.
# - Anneaux : 2 anneaux d'arcs (bas et haut), 50 points chacun, meme principe.
# Tout est en espace local, boucle infinie (duree indefinie). Aucune simulation.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
FL,I32,POS,LC='/Script/Niagara.NiagaraFloat','/Script/Niagara.NiagaraInt32','/Script/Niagara.NiagaraPosition','/Script/CoreUObject.LinearColor'
T='/Game/VFXCreator/Test/Exercice_01/NS_C_LightningCage'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
LOOP='/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions'
SEED='(floor(Engine.Time * 14.0) * 7.31 + frac(Engine.Owner.Position.x * 0.0131 + Engine.Owner.Position.y * 0.0071) * 100.0)'
R='(User.Radius * User.Scale)'
H='(User.Height * User.Scale)'
I='(Particles.UniqueID * 1.0)'
NB='(User.BarCount * 1.0)'
def h(a,b): return '(frac(sin((%s) * 12.9898 + (%s) * 78.233 + %s * 0.37719) * 43758.5453) * 2.0 - 1.0)'%(a,b,SEED)
def octave(u,fq,b):
    k='((%s) * %s)'%(u,fq); f='frac(%s)'%k
    return 'lerp(%s, %s, %s * %s * (3.0 - 2.0 * %s))'%(h('floor(%s)'%k,b),h('floor(%s) + 1.0'%k,b),f,f,f)
def flk(k): return 'lerp(0.55, 1.0, frac(sin(floor(Particles.Age * 60.0) * 91.7 + %s * 13.1) * 4375.85))'%k
def call(n, k):
    r=execute_tool(n, json.dumps(k)); r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary', {'system':sr(T)})['emitters']]
def hl(e,sc,m,i,x): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
def enum(e,sc,m,i,en,v,d): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'Enum'},'value':{'enum':{'refPath':en},'enumName':v,'displayName':d}}})
DEF={FL:{'value':0.0},POS:{'x':0.0,'y':0.0,'z':0.0},LC:{'r':1.0,'g':1.0,'b':1.0,'a':1.0}}
def setp(e,sc,entries,after=''):
    r=call(S+'AddSetParametersModule', {'moduleLocationRef':ref(e,sc,after),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    for n,t,x in entries: hl(e,sc,r['moduleName'],n,x)
def comp():
    for i in range(10):
        cs=call(S+'GetSystemCompileState', {'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:300] for x in cs['scripts'] if x['errorSummary']][:3]}
def user():
    def u(n,d,t,v): return {'name':n,'description':d,'type':{'classStructOrEnum':{'refPath':t}},'defaultValue':{'struct':{'refPath':t},'value':v}}
    call(S+'AddUserVariables', {'system':sr(T),'variablesToAdd':[
        u('User.Color','Teinte electrique',LC,{'r':0.45,'g':0.75,'b':1.0,'a':1.0}),
        u('User.Scale','Echelle globale',FL,{'value':1.0}),
        u('User.Radius','Rayon de la cage (cm)',FL,{'value':220.0}),
        u('User.Height','Hauteur de la cage (cm)',FL,{'value':420.0}),
        u('User.BarCount','Nombre de barreaux (6 a 8 conseille)',I32,{'value':8}),
        u('User.Intensity','Intensite du halo au sol',FL,{'value':2.0}),
        u('User.LifeTime','Cycle des couches lentes (s)',FL,{'value':4.0}),
        u('User.Pulse','Pulsation du halo',FL,{'value':0.3}),
        u('User.PulseSpeed','Vitesse de pulsation',FL,{'value':1.5})]})
def ruban(e,count,life,stages,rgb,alpha,width):
    call(S+'AddEmitter', {'system':sr(T),'templateEmitter':{'refPath':'/Niagara/DefaultAssets/Templates/Emitters/StaticBeam.StaticBeam'},'emitterName':e})
    enum(e,EU,'EmitterState','Loop Behavior',LOOP,'ENiagara_EmitterStateOptions::NewEnumerator0','Infinite')
    hl(e,EU,'EmitterState','Loop Duration',life)
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Count',count)
    hl(e,SP,'InitializeParticle','Lifetime','(%s) * 1.15'%life)
    for m,sc in (('BeamEmitterSetup',EU),('SpawnBeam',SP),('BeamWidth',SP)):
        call(S+'SetModuleEnabled', {'moduleRef':ref(e,sc,m),'bEnabled':False})
    for st in stages: setp(e,SP,st)
    setp(e,UP,[('Particles.Color',LC,'float4(%s, %s)'%(rgb,alpha)),('Particles.RibbonWidth',FL,width)],'Color')
    call(S+'SetModuleEnabled', {'moduleRef':ref(e,UP,'Color'),'bEnabled':False})
    call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr('/Game/VFXCreator/Materials/V2/MI_V3_BoltCore'),'TessellationMode':'Disabled','SortOrderHint':2})}})
    call(S+'SetEmitterData', {'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-900,'y':-900,'z':-200},'max':{'x':900,'y':900,'z':1700},'isValid':True}})}})
def run():
    out={}
    if not call(A+'exists', {'path':T}):
        call(S+'CreateNiagaraSystem', {'assetName':T.split('/')[-1],'assetPath':T.rsplit('/',1)[0],'templateSystem':{'refPath':'/Niagara/DefaultAssets/DefaultSystem.DefaultSystem'}})
    if 'Fountain' in ems(): call(S+'RemoveEmitter', {'emitterToRemove':ref('Fountain')})
    names=[u['name'] for u in call(S+'GetUserVariables', {'system':sr(T)})['userVariables']]
    if 'User.BarCount' not in names: user()
    # --- Barreaux : 14 points par barreau
    M=14
    st=[[('Particles.CgL',FL,'(%s - floor(%s / (%s * %d.0)) * (%s * %d.0))'%(I,I,NB,M,NB,M))],
        [('Particles.CgB',FL,'floor(Particles.CgL / %d.0)'%M)],
        [('Particles.CgJ',FL,'(Particles.CgL - Particles.CgB * %d.0)'%M)],
        [('Particles.CgS',FL,'saturate((Particles.CgJ - 1.0) / %d.0)'%(M-3)),('Particles.CgTh',FL,'(6.2832 * (Particles.CgB + 0.5) / %s)'%NB)]]
    tap='pow(saturate(4.0 * Particles.CgS * (1.0 - Particles.CgS)), 0.6)'
    dt='((%s * 0.65 + %s * 0.35) * 30.0 * User.Scale * %s)'%(octave('Particles.CgS','5.0','Particles.CgB * 3.0 + 1.0'),octave('Particles.CgS','13.0','Particles.CgB * 3.0 + 2.0'),tap)
    dr='(%s * 16.0 * User.Scale * %s)'%(octave('Particles.CgS','7.0','Particles.CgB * 3.0 + 3.0'),tap)
    pos='float3(cos(Particles.CgTh) * (%s + %s) - sin(Particles.CgTh) * %s, sin(Particles.CgTh) * (%s + %s) + cos(Particles.CgTh) * %s, Particles.CgS * %s)'%(R,dr,dt,R,dr,dt,H)
    st.append([('Particles.Position',POS,pos),('Particles.RibbonLinkOrder',FL,I)])
    if 'Barreaux' not in ems():
        ruban('Barreaux','User.BarCount * %d'%M,'0.075',st,'User.Color.rgb * 4.0 + 0.5',flk('Particles.CgB'),
              '(9.0 * User.Scale * step(0.5, Particles.CgJ) * step(Particles.CgJ, %d.5) * %s)'%(M-2,flk('Particles.CgB')))
    out['barreaux']=comp()
    if out['barreaux']['err']: return out
    # --- Anneaux : 2 x 50 points
    K=50
    sa=[[('Particles.CgL',FL,'(%s - floor(%s / %d.0) * %d.0)'%(I,I,2*K,2*K))],
        [('Particles.CgB',FL,'floor(Particles.CgL / %d.0)'%K)],
        [('Particles.CgJ',FL,'(Particles.CgL - Particles.CgB * %d.0)'%K)],
        [('Particles.CgS',FL,'saturate((Particles.CgJ - 1.0) / %d.0)'%(K-3))]]
    tr='pow(abs(sin(3.14159 * Particles.CgS)), 0.3)'
    ang='(Particles.CgS * 6.2832 + Particles.CgB * 0.3)'
    rr='(%s * 20.0 * User.Scale * %s)'%(octave('Particles.CgS','16.0','Particles.CgB * 5.0 + 11.0'),tr)
    zz='(%s * 14.0 * User.Scale * %s)'%(octave('Particles.CgS','9.0','Particles.CgB * 5.0 + 12.0'),tr)
    sa.append([('Particles.Position',POS,'float3(cos(%s) * (%s + %s), sin(%s) * (%s + %s), Particles.CgB * %s + %s)'%(ang,R,rr,ang,R,rr,H,zz)),('Particles.RibbonLinkOrder',FL,I)])
    if 'Anneaux' not in ems():
        ruban('Anneaux','%d'%(2*K),'0.075',sa,'User.Color.rgb * 4.0 + 0.5',flk('Particles.CgB + 7.0'),
              '(7.0 * User.Scale * step(0.5, Particles.CgJ) * step(Particles.CgJ, %d.5) * %s)'%(K-2,flk('Particles.CgB + 7.0')))
    out['anneaux']=comp()
    out['ems']=ems()
    if not out['anneaux']['err']: out['save']=call(A+'save_assets', {'asset_paths':[T]})
    return out
