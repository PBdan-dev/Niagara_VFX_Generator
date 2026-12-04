# Script execute_tool_script : foudre v4A procedurale (nuit 2026-12-03).
# Copie de NS_T_Lightning_v3 ; Arc, Arc2 et Branches remplaces par Tronc (coeur), Halo et Branches4.
# Le trace principal est une fonction pure de (position le long du trace, graine de l'acteur) : coeur, halo et
# departs des branches calculent le MEME trace et restent alignes (defaut de la v3). Bruit fractal 3 octaves.
# Enveloppe : traceur descendant (0 a 0,09 LT), coup de retour, 2 reamorcages sur le meme canal, scintillement 30 Hz.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
FL,I32,POS,LC='/Script/Niagara.NiagaraFloat','/Script/Niagara.NiagaraInt32','/Script/Niagara.NiagaraPosition','/Script/CoreUObject.LinearColor'
T='/Game/VFXCreator/Templates/Flux/NS_T_Lightning_v4A'
SRC='/Game/VFXCreator/Templates/Flux/NS_T_Lightning_v3'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
N,NB,M=32,6,11
H='(600.0 * User.Scale)'
SEED='(frac(Engine.Owner.Position.x * 0.0131 + Engine.Owner.Position.y * 0.0071) * 100.0)'
def h(a,b): return '(frac(sin((%s) * 12.9898 + %s.0 * 78.233 + %s * 0.37719) * 43758.5453) * 2.0 - 1.0)'%(a,b,SEED)
def h01(a,b): return '(frac(sin((%s) * 12.9898 + %s.0 * 78.233 + %s * 0.37719) * 43758.5453))'%(a,b,SEED)
def octave(u,fq,b):
    k='((%s) * %s)'%(u,fq); f='frac(%s)'%k
    return 'lerp(%s, %s, %s * %s * (3.0 - 2.0 * %s))'%(h('floor(%s)'%k,b),h('floor(%s) + 1.0'%k,b),f,f,f)
def lat(u,fi,b): return '((%s * 70.0 + %s * 45.0 + %s * 26.0) * User.Scale * pow(saturate(4.0 * (%s) * (1.0 - (%s))), 0.5))'%(octave(u,'3.0',b),octave(u,'9.0',b+1),h(fi,b+2),u,u)
def main(u,fi): return 'float3(%s, %s, %s * (1.0 - (%s)))'%(lat(u,fi,1),lat(u,fi,11),H,u)
I='(Particles.UniqueID * 1.0)'
TT='(Particles.Age / User.LifeTime)'
LEAD='(step(Particles.BoltU, %s / 0.09) * 0.6 * step(%s, 0.09))'%(TT,TT)
def pk(t0,a,k): return '(step(%s, %s) * %s * exp(-(%s - %s) * %s))'%(t0,TT,a,TT,t0,k)
FLICK='lerp(0.65, 1.0, frac(sin(floor(Particles.Age * 30.0) * 91.7) * 4375.85))'
E='((%s + %s + %s + %s) * %s)'%(LEAD,pk('0.09','1.0','22.0'),pk('0.32','0.85','28.0'),pk('0.52','0.6','30.0'),FLICK)
EB='((%s + %s + %s) * %s * step(0.5, Particles.BoltJ) * (1.0 - 0.6 * Particles.BoltS))'%(LEAD,pk('0.09','1.0','35.0'),pk('0.32','0.25','28.0'),FLICK)
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary', {'system':sr(T)})['emitters']]
def hl(e,sc,m,i,x): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
def val(e,sc,m,i,t,v): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':t},'value':v}})
def enum(e,sc,m,i,en,v): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'Enum'},'value':{'enum':{'refPath':en},'enumName':v}}})
DEF={FL:{'value':0.0},I32:{'value':0},POS:{'x':0.0,'y':0.0,'z':0.0},LC:{'r':1.0,'g':1.0,'b':1.0,'a':1.0}}
def setp(e,sc,entries,after=''):
    r=call(S+'AddSetParametersModule', {'moduleLocationRef':ref(e,sc,after),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    for n,t,x in entries: hl(e,sc,r['moduleName'],n,x)
def comp():
    for i in range(10):
        cs=call(S+'GetSystemCompileState', {'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:400] for x in cs['scripts'] if x['errorSummary']][:3]}
def ruban(e,n,width,alpha,rgb,stages):
    call(S+'AddEmitter', {'system':sr(T),'templateEmitter':{'refPath':'/Niagara/DefaultAssets/Templates/Emitters/StaticBeam.StaticBeam'},'emitterName':e})
    enum(e,EU,'EmitterState','Loop Behavior','/Niagara/Enums/ENiagara_EmitterStateOptions.ENiagara_EmitterStateOptions','ENiagara_EmitterStateOptions::NewEnumerator1')
    hl(e,EU,'EmitterState','Loop Duration','User.LifeTime')
    val(e,EU,'SpawnBurst_Instantaneous','Spawn Count',I32,{'value':n})
    hl(e,SP,'InitializeParticle','Lifetime','User.LifeTime')
    for m,sc in (('BeamEmitterSetup',EU),('SpawnBeam',SP),('BeamWidth',SP)):
        call(S+'SetModuleEnabled', {'moduleRef':ref(e,sc,m),'bEnabled':False})
    for st in stages: setp(e,SP,st)
    setp(e,UP,[('Particles.Color',LC,'float4(%s, %s)'%(rgb,alpha)),('Particles.RibbonWidth',FL,width)],'Color')
    call(S+'SetModuleEnabled', {'moduleRef':ref(e,UP,'Color'),'bEnabled':False})
    call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr('/Game/VFXCreator/Materials/V2/MI_V3_BoltCore'),'TessellationMode':'Disabled','SortOrderHint':2})}})
    call(S+'SetEmitterData', {'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'CalculateBoundsMode':'Fixed','FixedBounds':{'min':{'x':-700,'y':-700,'z':-100},'max':{'x':700,'y':700,'z':900},'isValid':True}})}})
def run():
    out={}
    if not call(A+'exists', {'path':T}): call(A+'duplicate', {'path':SRC,'new_path':T})
    for e in ('Arc','Arc2','Branches','Tronc','Halo','Branches4'):
        if e in ems(): call(S+'RemoveEmitter', {'emitterToRemove':ref(e)})
    tr=[[('Particles.BoltU',FL,'(%s / %d.0)'%(I,N-1))],[('Particles.Position',POS,main('Particles.BoltU',I)),('Particles.RibbonLinkOrder',FL,I)]]
    ruban('Tronc',N,'(26.0 * User.Scale * (0.7 + 0.5 * saturate(%s)))'%E,E,'User.Color.rgb * 4.0 + 0.6',tr)
    out['tronc']=comp()
    if out['tronc']['err']: return out
    ruban('Halo',N,'(90.0 * User.Scale * (0.6 + 0.6 * saturate(%s)))'%E,'(0.22 * %s)'%E,'User.Color.rgb * 1.5',tr)
    B='Particles.BoltB'
    st1=[('Particles.BoltB',FL,'floor(%s / %d.0)'%(I,M))]
    st2=[('Particles.BoltJ',FL,'(%s - %s * %d.0)'%(I,B,M)),('Particles.BoltUB',FL,'(0.12 + 0.55 * %s / %d.0 + 0.04 * %s)'%(B,NB-1,h(B,21))),
         ('Particles.BoltL',FL,'(%s * (0.40 - 0.03 * %s) * (0.8 + 0.4 * %s))'%(H,B,h01(B,23))),('Particles.BoltTh',FL,'(6.2832 * %s)'%h01(B,22))]
    st3=[('Particles.BoltS',FL,'(max(Particles.BoltJ - 1.0, 0.0) / %d.0)'%(M-2))]
    st4=[('Particles.BoltU',FL,'(Particles.BoltUB + Particles.BoltL * 0.8 * Particles.BoltS / %s)'%H),
         ('Particles.Position',POS,'%s + float3(cos(Particles.BoltTh) * 0.55, sin(Particles.BoltTh) * 0.55, -0.8) * Particles.BoltL * Particles.BoltS + float3(%s, %s, 0.5 * %s) * 22.0 * User.Scale * step(0.01, Particles.BoltS)'%(main('Particles.BoltUB','floor(Particles.BoltUB * %d.0)'%(N-1)),h(I,31),h(I,32),h(I,33))),
         ('Particles.RibbonLinkOrder',FL,I)]
    ruban('Branches4',NB*M,'(18.0 * User.Scale * (1.0 - Particles.BoltS) * step(0.5, Particles.BoltJ))',EB,'User.Color.rgb * 3.0 + 0.4',[st1,st2,st3,st4])
    for e in ('FlashImpact','AnneauSol','Etincelles'):
        try: hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time','0.09 * User.LifeTime')
        except Exception as x: out['st_'+e]=str(x)[:120]
    out['fin']=comp()
    out['ems']=ems()
    if not out['fin']['err']: call(A+'save_assets', {'asset_paths':[T]})
    return out
