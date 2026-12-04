# Script execute_tool_script (2026-12-04, brief 4 « finition » du slash unique) : réécrit les expressions des modules
# SetParameters existants de NS_C_FireSlash_Single (aucun module ajouté), puis refresh, compile, enregistre.
# STEP = 1 : lisibilité (braises 8x30 cm, déplacement out 0,2–0,6 / up 0–0,4 ; pétales x1,4 ; fumée opacité 0,85, taille x1,3).
# STEP = 2 : + User.Mirror (échelle Y des meshes x Mirror ; composante Y des positions/vitesses des sprites x Mirror).
# STEP = 3 : + User.ArcAngle (ArcFrac = ArcAngle/285 dans DynParam.w d'ArcBody et des murs ; u des sprites x ArcFrac).
# Repère validé : P(u, r) = 250·r·(cos θ, +sin θ, 0), θ = −55° − 285°·u.
import json, time
STEP=1
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
FL='/Script/Niagara.NiagaraFloat'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
T='/Game/VFXCreator/Test/Slash_Unique/NS_C_FireSlash_Single'
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary',{'system':sr(T)})['emitters']]
def hl(e,sc,m,i,x): call(S+'SetStackInputData',{'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
MIR=STEP>=2; ARC=STEP>=3
MY='float3(1.0, User.Mirror, 1.0) * ' if MIR else ''
AF='clamp(User.ArcAngle / 285.0, 0.05, 1.0)' if ARC else '1.0'
def ua(u): return '(%s) * %s'%(u,AF) if ARC else u
OFF={'Petals':10,'Embers':20,'Smoke':30,'Haze':40}
K=['12.9898','78.233','37.719','93.989','19.191','63.726','45.164','27.891','81.457','55.373','33.071','71.933','16.661']
def R(e,k): return '(frac(sin(((float)User.Seed + %d.0 + 1.0) * %s + Particles.UniqueID * 7.31) * 43758.5453))'%(OFF[e],k)
def r(e,i): return R(e,K[i])
TP='(Particles.Age * 0.6 / User.LifeTime)'
SC='User.Scale'
def th(u): return '(-0.9599311 - 4.9741884 * (%s))'%u
def P(u,rr,z): t=th(u); return '(%s(float3(cos(%s), sin(%s), 0.0) * 250.0 * %s * (%s) + float3(0.0, 0.0, %s * %s)))'%(MY,t,t,SC,rr,z,SC)
def RAD(u): t=th(u); return '(%sfloat3(cos(%s), sin(%s), 0.0))'%(MY,t,t)
def TB(u): t=th(u); return '(%sfloat3(-sin(%s), cos(%s), 0.0))'%(MY,t,t)
def ss(a,b,x): s='saturate(((%s) - %s) / %s)'%(x,a,b-a); return '(%s * %s * (3.0 - 2.0 * %s))'%(s,s,s)
A_='saturate((%s - Particles.T0) / Particles.Vie)'%TP
ON='step(Particles.T0, %s)'%TP
def life(t0,vie): return '((%s) + (%s)) * User.LifeTime / 0.6'%(t0,vie)
def petals():
    e='Petals'; u=ua('pow(%s, 1.6) * 0.95'%r(e,0)); t0='(0.27 + 0.07 * %s + 0.10 * %s)'%('pow(%s, 1.6) * 0.95'%r(e,0),r(e,1)); vie='(0.16 + 0.14 * %s)'%r(e,2)
    r0='(0.95 + 0.25 * %s)'%r(e,3)
    dsp='250.0 * %s * ((0.15 + 0.30 * %s) * %s + (0.10 + 0.40 * %s) * float3(0.0, 0.0, 1.0) + (0.5 * %s) * %s)'%(SC,r(e,4),RAD(u),r(e,5),r(e,6),TB(u))
    VS='(Particles.Vie * User.LifeTime / 0.6)'
    EA='((1.0 - exp(-2.0 * %s * %s)) / (1.0 - exp(-2.0 * %s)))'%(A_,VS,VS)
    return {SP:[('Particles.T0',t0),('Particles.Vie',vie),('Particles.Lifetime',life(t0,vie)),
                ('Particles.Sz','500.0 * %s * (0.035 + 0.04 * %s) * 1.4'%(SC,r(e,9))),
                ('Particles.P0',P(u,r0,'5.0')),('Particles.Dsp',dsp),('Particles.Position',P(u,r0,'5.0'))],
            UP:[('Particles.Position','Particles.P0 + Particles.Dsp * %s'%EA)]}
def embers():
    e='Embers'; u=ua(r(e,0)); t0='(0.12 + 0.30 * %s)'%r(e,1); vie='(0.10 + 0.12 * %s)'%r(e,2); r0='(0.70 + 0.45 * %s)'%r(e,3)
    dsp='250.0 * %s * ((0.2 + 0.4 * %s) * %s + (0.4 * %s) * float3(0.0, 0.0, 1.0))'%(SC,r(e,4),RAD(u),r(e,5))
    return {SP:[('Particles.P0',P(u,r0,'5.0')),('Particles.Dsp',dsp),('Particles.Position',P(u,r0,'5.0')),
                ('Particles.Velocity','%s / (%s * User.LifeTime / 0.6)'%(dsp,vie))],
            UP:[('Particles.SpriteSize','float2(8.0, 30.0) * %s * %s * (1.0 - %s)'%(SC,ON,A_))]}
def smoke():
    e='Smoke'; u=ua('(0.02 + 0.26 * %s)'%r(e,0)); r0='(0.85 + 0.20 * %s)'%r(e,3)
    return {SP:[('Particles.P0',P(u,r0,'20.0')),('Particles.Position',P(u,r0,'20.0')),
                ('Particles.Sz','500.0 * %s * (0.10 + 0.06 * %s) * 1.3'%(SC,r(e,5)))],
            UP:[('Particles.Color','float4(46.0 / 255.0, 12.0 / 255.0, 10.0 / 255.0, 0.85 * %s * saturate(%s / 0.2) * saturate((1.0 - %s) / 0.4))'%(ON,A_,A_))]}
def haze():
    return {SP:[('Particles.Position',P(ua('0.45'),'1.0','87.0'))]}
TT='(saturate(Particles.NormalizedAge) * 0.6)'
XS='saturate((%s - 0.08) / 0.37)'%TT
SS='(%s * %s * (3.0 - 2.0 * %s))'%(XS,XS,XS)
MS=' * User.Mirror' if MIR else ''
DP='float4(%s, Particles.RunSh, Particles.RunOff, %s)'%(TT,AF if ARC else '0.0')
def arcbody():
    return {UP:[('Particles.DynamicMaterialParameter',DP),
                ('Particles.Scale','float3(1.0, -1.0%s, 1.0) * User.Scale * (1.0 + 0.07 * %s)'%(MS,SS))]}
WALLS={'Crest':(-0.04,1.45),'Back':(-0.16,1.05),'Front':(0.05,0.55)}
def wall(k):
    dr,hm=WALLS[k]
    XX='(User.Scale * (1.0 + (%s)) * (1.0 + 0.07 * %s))'%(repr(dr),SS)
    return {UP:[('Particles.DynamicMaterialParameter',DP),
                ('Particles.Scale','float3(%s, -%s%s, User.Scale * %s)'%(XX,XX,MS,repr(hm)))]}
SPR={'Petals':petals,'Embers':embers,'Smoke':smoke,'Haze':haze}
MESH={'ArcBody':arcbody,'FlameWall_Crest':lambda:wall('Crest'),'FlameWall_Back':lambda:wall('Back'),'FlameWall_Front':lambda:wall('Front')}
def apply(e,spec):
    n=0
    for sc,entries in spec.items():
        top=call(S+'GetScriptStackTopology',{'scriptRef':ref(e,sc)})
        mods=[x for x in top['modules'] if x['bIsSetParametersModule']]
        for name,x in entries:
            m=[mm['moduleName'] for mm in mods if any(i['name']==name for i in mm['inputs'])]
            if not m: raise Exception('%s %s : %s introuvable'%(e,sc,name))
            hl(e,sc,m[0],name,x); n+=1
    return n
def comp():
    time.sleep(0.5)
    for _ in range(100):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:400] for x in cs['scripts'] if x['errorSummary']][:3]}
def refresh():
    for e in ems():
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,EU,'SpawnBurst_Instantaneous'),'bEnabled':False}); comp()
        call(S+'SetModuleEnabled',{'moduleRef':ref(e,EU,'SpawnBurst_Instantaneous'),'bEnabled':True}); comp()
def run():
    o={'n':{}}
    try:
        todo=dict(SPR)
        if STEP>=2: todo.update(MESH)
        for e,f in todo.items(): o['n'][e]=apply(e,f())
        o['c0']=comp(); refresh()
    except Exception as ex: o['ex']=str(ex)[:900]
    o['c']=comp()
    if not o['c']['err'] and 'ex' not in o: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
