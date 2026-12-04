# Exercice 03 (04/12) : NS_C_EarthSpikes, jaillissement de pics de roche en cercle (une fois, ~2,4 s + HoldTime).
# Script de build rejouable (base du futur archetype « pics ») : chaque etape n'ajoute que les emetteurs absents.
#   ETAPE 'a' : systeme, parametres User, Fissures, LueurFissures, Pics_A/B/C (10 pics), PetitsPics (8).
#   ETAPE 'b' : Eclats (mesh, balistique calculee), Onde (anneau dechiquete).
#   ETAPE 'c' : copies de briques reglees par leurs User params + position/couleur surchargees : COPIES = liste de noms.
#   ETAPE 'touch' : recompilation forcee seulement.
# Mouvement des pics (fiche 4 bis) : courbe ecrite dans l'update, pas de vitesse :
#   fremissement -> sortie qui accelere en s'etirant -> depassement -> blocage net (tassement + flash de PC) -> secousse amortie
#   -> tenue (tremblement final) -> decollement -> aspire dans le sol en accelerant.
import json, time, re
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
O='editor_toolset.toolsets.object.ObjectTools.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
LC,FL,V2,V3,V4,POS,QT,I32='/Script/CoreUObject.LinearColor','/Script/Niagara.NiagaraFloat','/Script/CoreUObject.Vector2f','/Script/CoreUObject.Vector3f','/Script/CoreUObject.Vector4f','/Script/Niagara.NiagaraPosition','/Script/CoreUObject.Quat4f','/Script/Niagara.NiagaraInt32'
SP,UP,EU='ParticleSpawnScript','ParticleUpdateScript','EmitterUpdateScript'
T='/Game/VFXCreator/Test/Exercice_03/NS_C_EarthSpikes'
TPL='/Niagara/DefaultAssets/Templates/Emitters/'
F='/Game/VFXCreator/Test/Exercice_03/'
M3='/Game/VFXCreator/Templates/0_Meshes3D/'
ROCHE=F+'MI_VFXM_SolidCel_Roche_Pics'; DEB=F+'MI_VFXM_SolidCel_Roche_Debris'; ONDE=F+'MI_VFXM_SolidCel_Poussiere_Onde'
FIS=F+'MI_VFXM_SpriteCel_Fissure_Pics'; FISL=F+'MI_VFXM_SpriteCel_FissureLueur_Pics'
B='/Game/VFXCreator/Templates/1_Briques/'; TB='/Game/VFXCreator/Templates/2_Base/'
EARTH='float3(0.30, 0.24, 0.17)'
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary',{'system':sr(T)})['emitters']]
def hl(e,sc,m,i,x): call(S+'SetStackInputData',{'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
DEF={V2:{'x':0.0,'y':0.0},FL:{'value':0.0},V3:{'x':0.0,'y':0.0,'z':0.0},V4:{'x':0.0,'y':0.0,'z':0.0,'w':0.0},POS:{'x':0.0,'y':0.0,'z':0.0},LC:{'r':1.0,'g':1.0,'b':1.0,'a':1.0},QT:{'x':0.0,'y':0.0,'z':0.0,'w':1.0},I32:{'value':0}}
def setp(e,sc,entries,after=''):
    r=call(S+'AddSetParametersModule',{'moduleLocationRef':ref(e,sc,after),'parameters':[{'variable':{'name':n,'type':{'classStructOrEnum':{'refPath':t}}},'defaultValue':{'struct':{'refPath':t},'value':DEF[t]}} for n,t,x in entries]})
    for n,t,x in entries: hl(e,sc,r['moduleName'],n,x)
def hu(s): return '(frac(sin((Particles.UniqueID * 1.0 + 1.0) * %s) * 43758.5453))'%s
def hi(I,s): return '(frac(sin((%s + 1.0) * %s) * 43758.5453))'%(I,s)
AGE='Particles.Age'; NA='Particles.NormalizedAge'
LIFE='(2.6 + User.HoldTime)'
BOUNDS={'min':{'x':-1400,'y':-1400,'z':-450},'max':{'x':1400,'y':1400,'z':900},'isValid':True}
def emdata(e):
    call(S+'SetEmitterData',{'emitter':ref(e),'emitterData':{'propertyValues':json.dumps({'bLocalSpace':True,'bRequiresPersistentIDs':True,'CalculateBoundsMode':'Fixed','FixedBounds':BOUNDS})}})
def common(e,tpl,count,t0,lmin,lmax):
    call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':TPL+tpl+'.'+tpl},'emitterName':e})
    hl(e,EU,'EmitterState','Loop Duration','3.2 + User.HoldTime')
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Count',str(count))
    hl(e,EU,'SpawnBurst_Instantaneous','Spawn Time',t0)
    hl(e,SP,'InitializeParticle','Lifetime Min',lmin); hl(e,SP,'InitializeParticle','Lifetime Max',lmax)
    emdata(e)
def mesh(e,meshes,mat,count,t0,lmin,lmax,spawn,upd,sort=5):
    common(e,'UpwardMeshBurst',count,t0,lmin,lmax)
    for sc,m in [(SP,'AddVelocity'),(SP,'InitialMeshOrientation'),(UP,'UpdateMeshOrientation'),(UP,'Drag'),(UP,'ScaleColor'),(UP,'ScaleMeshSize'),(UP,'GravityForce')]:
        try: call(S+'SetModuleEnabled',{'moduleRef':ref(e,sc,m),'bEnabled':False})
        except Exception: pass
    setp(e,SP,spawn)
    setp(e,UP,upd,'SolveForcesAndVelocity')
    p={'Meshes':[{'mesh':sr(M3+x),'scale':{'x':1,'y':1,'z':1}} for x in meshes],'bOverrideMaterials':True,'OverrideMaterials':[{'explicitMat':sr(mat)}],'bCastShadows':False,'SortOrderHint':sort}
    call(S+'SetRendererData',{'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})

# ---------- pics : formules communes (I = indice du pic, 0..9) ----------
def pic(I):
    ST='(0.45 + %s * 0.12)'%hi(I,'12.9898')                       # depart du pic (decale de 0 a 0,12 s)
    ANG='(%s * 0.62832 + (%s - 0.5) * 0.35)'%(I,hi(I,'4.7311'))
    RAD='(User.Radius * lerp(0.88, 1.10, %s) * User.Scale)'%hi(I,'7.1937')
    FS='lerp(0.95, 1.5, %s)'%hi(I,'9.4417')
    TT='radians(User.Tilt + (%s - 0.5) * 16.0)'%hi(I,'3.3391')
    YW='(%s * 6.2832)'%hi(I,'5.8123')
    return ST,ANG,RAD,FS,TT,YW
def petit(I):
    ST='(0.50 + %s * 0.15)'%hi(I,'12.9898')
    ANG='(%s * 6.2832)'%hi(I,'4.7311')
    RAD='(User.Radius * lerp(0.55, 1.30, %s) * User.Scale)'%hi(I,'7.1937')
    FS='lerp(0.30, 0.52, %s)'%hi(I,'9.4417')
    TT='radians(User.Tilt * 1.3 + (%s - 0.5) * 24.0)'%hi(I,'3.3391')
    YW='(%s * 6.2832)'%hi(I,'5.8123')
    return ST,ANG,RAD,FS,TT,YW
KEXP=('(Particles.SpikeB >= 0.0) ? ((Particles.SpikeB < 0.08) ? 0.03 * sin(Particles.SpikeB * 19.63) : 0.03 - 1.15 * pow(saturate((Particles.SpikeB - 0.08) / 0.3), 2.5)) : '
      '((Particles.SpikeA < 0.0) ? ((Particles.SpikeA > -0.05) ? -0.93 + 0.02 * sin(Particles.SpikeA * 400.0) : -1.1) : '
      '((Particles.SpikeA < 0.085) ? -0.93 + 1.03 * pow(Particles.SpikeA / 0.085, 2.2) : '
      '((Particles.SpikeA < 0.11) ? lerp(0.10, 0.0, (Particles.SpikeA - 0.085) / 0.025) : 0.025 * exp(-(Particles.SpikeA - 0.11) * 22.0) * sin((Particles.SpikeA - 0.11) * 75.0))))')
SEXP=('(Particles.SpikeB >= 0.0) ? ((Particles.SpikeB < 0.08) ? 1.0 : 1.0 + 0.15 * saturate((Particles.SpikeB - 0.08) / 0.3)) : '
      '((Particles.SpikeA < 0.0) ? 1.0 : ((Particles.SpikeA < 0.085) ? 1.0 + 0.25 * pow(Particles.SpikeA / 0.085, 2.0) : '
      '((Particles.SpikeA < 0.11) ? lerp(1.25, 0.82, (Particles.SpikeA - 0.085) / 0.025) : 1.0 - 0.18 * exp(-(Particles.SpikeA - 0.11) * 16.0) * cos((Particles.SpikeA - 0.11) * 40.0))))')
def spikes(e,meshp,count,Iexpr,formule):
    ST,ANG,RAD,FS,TT,YW=formule(Iexpr)
    HH='(150.0 * %s * User.Scale)'%FS
    DIR='float3(sin(%s) * cos(%s), sin(%s) * sin(%s), cos(%s))'%(TT,ANG,TT,ANG,TT)
    a='(-sin(%s) * sin(%s * 0.5))'%(ANG,TT); b='(cos(%s) * sin(%s * 0.5))'%(ANG,TT); c='cos(%s * 0.5)'%TT
    s2='sin(%s * 0.5)'%YW; c2='cos(%s * 0.5)'%YW
    QUAT='float4(%s * %s + %s * %s, %s * %s - %s * %s, %s * %s, %s * %s)'%(c2,a,b,s2,c2,b,a,s2,c,s2,c,c2)
    TREM='float3(sin(%s * 97.0 + %s), cos(%s * 83.0 + %s), 0.0) * 1.5 * step(-0.15, Particles.SpikeB) * step(Particles.SpikeB, 0.0) * User.Scale'%(AGE,Iexpr,AGE,Iexpr)
    FLASH='(1.0 + 0.7 * exp(-max(Particles.SpikeA - 0.085, 0.0) * 28.0) * step(0.085, Particles.SpikeA))'
    mesh(e,[meshp],ROCHE,count,'0.0',LIFE,LIFE,
        [('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)')],
        [('Particles.SpikeA',FL,'%s - %s'%(AGE,ST)),('Particles.SpikeB',FL,'%s - %s - 0.22 - User.HoldTime'%(AGE,ST))],sort=5)
    setp(e,UP,[('Particles.SpikeK',FL,KEXP),('Particles.SpikeS',FL,SEXP)],'')
    setp(e,UP,[('Particles.Position',POS,'float3(%s * cos(%s), %s * sin(%s), 0.0) + %s * (Particles.SpikeK * %s) + %s'%(RAD,ANG,RAD,ANG,DIR,HH,TREM)),
               ('Particles.Scale',V3,'float3(rsqrt(Particles.SpikeS), rsqrt(Particles.SpikeS), Particles.SpikeS) * %s * User.Scale * step(-1.05, Particles.SpikeK)'%FS),
               ('Particles.MeshOrientation',QT,QUAT),
               ('Particles.Color',LC,'float4(User.RockColor.rgb * %s, 1.0)'%FLASH)],'')

def plan(e,mat,z,colexpr,sort):
    GROW='(0.3 + 0.7 * (1.0 - pow(1.0 - saturate(%s / 0.5), 3.0)))'%AGE
    mesh(e,['Plan/SM_VFX_Plane_Generic_Quad'],mat,1,'0.0',LIFE,LIFE,
        [('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)')],
        [('Particles.Position',POS,'float3(0.0, 0.0, %s) * User.Scale'%z),
         ('Particles.Scale',V3,'float3(1.0, 1.0, 1.0) * User.Radius * 2.6 / 200.0 * %s * User.Scale'%GROW),
         ('Particles.MeshOrientation',QT,'float4(0.0, 0.0, 0.3428, 0.9394)'),
         ('Particles.Color',LC,colexpr)],sort=sort)

def etape_a():
    have=ems()
    if 'Fissures' not in have:
        plan('Fissures',FIS,'1.5','float4(1.0, 1.0, 1.0, 1.0 - saturate((%s - (1.5 + User.HoldTime)) / 0.9))'%AGE,1)
    if 'LueurFissures' not in have:
        plan('LueurFissures',FISL,'2.0','float4(User.Color.rgb, saturate(%s / 0.45) * (1.0 - saturate((%s - 0.75) / 0.6)))'%(AGE,AGE),2)
    for k,mp in enumerate(('A','B','C')):
        n='Pics_'+mp
        if n not in have:
            spikes(n,'Pointe/SM_VFX_Spike_Rock_Angular_'+mp,(4,3,3)[k],'(Particles.UniqueID * 3.0 + %d.0)'%k,pic)
    if 'PetitsPics' not in have:
        spikes('PetitsPics','Pointe/SM_VFX_Spike_Rock_Angular_B',8,'(Particles.UniqueID * 1.0 + 20.0)',petit)

def etape_b():
    have=ems()
    if 'Eclats' not in have:
        J='floor(%s * 9.99)'%hu('1.7')
        ST,ANG,RAD,FS,TT,YW=pic(J)
        TAU='(%s - %s - 0.085)'%(AGE,ST)
        DA='(%s + (%s - 0.5) * 1.2)'%(ANG,hu('5.1'))
        VH='lerp(150.0, 520.0, %s)'%hu('3.3'); VZ='lerp(350.0, 850.0, %s)'%hu('4.4')
        P0='float3(%s * cos(%s), %s * sin(%s), 15.0)'%(RAD,ANG,RAD,ANG)
        PZ='max(2.0, 15.0 + %s * max(%s, 0.0) - 900.0 * max(%s, 0.0) * max(%s, 0.0))'%(VZ,TAU,TAU,TAU)
        mesh('Eclats',['Pointe/SM_VFX_Spike_Shard_Thin'],DEB,40,'0.0',LIFE,LIFE,
            [('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)')],
            [('Particles.Position',POS,'float3(%s * cos(%s) + cos(%s) * %s * max(%s, 0.0) * User.Scale, %s * sin(%s) + sin(%s) * %s * max(%s, 0.0) * User.Scale, %s * User.Scale)'%(RAD,ANG,DA,VH,TAU,RAD,ANG,DA,VH,TAU,PZ)),
             ('Particles.MeshOrientation',QT,'normalize(float4(%s - 0.5, %s - 0.5, %s - 0.5, 0.0) * sin(min(max(%s, 0.0), 0.6) * 9.0 + %s) + float4(0.0, 0.0, 0.0, cos(min(max(%s, 0.0), 0.6) * 9.0 + %s)))'%(hu('6.1'),hu('7.2'),hu('8.3'),TAU,hu('2.9'),TAU,hu('2.9'))),
             ('Particles.Scale',V3,'float3(1.0, 1.0, 1.0) * lerp(0.9, 2.2, %s) * step(0.0, %s) * (1.0 - saturate((%s - 0.9) / 0.5)) * User.Scale'%(hu('9.4'),TAU,TAU)),
             ('Particles.Color',LC,'float4(User.RockColor.rgb, 1.0)')],sort=6)
    if 'Onde' not in have:
        T0='0.56'
        GR='saturate((%s - %s) / 0.2)'%(AGE,T0)
        mesh('Onde',['Anneau/SM_VFX_Ring_Splash_Jagged'],ONDE,1,'0.0','1.4','1.4',
            [('Particles.Velocity',V3,'float3(0.0, 0.0, 0.0)')],
            [('Particles.Position',POS,'float3(0.0, 0.0, 3.0) * User.Scale'),
             ('Particles.Scale',V3,'float3(1.0, 1.0, 1.6) * lerp(4.0, User.Radius * 2.7 / 32.0, 1.0 - pow(1.0 - %s, 3.0)) * step(%s, %s) * User.Scale'%(GR,T0,AGE)),
             ('Particles.MeshOrientation',QT,'float4(0.0, 0.0, 0.0, 1.0)'),
             ('Particles.Color',LC,'float4(1.0, 1.0, 1.0, 1.0 - saturate((%s - %s - 0.12) / 0.35))'%(AGE,T0))],sort=3)

# ---------- copies de briques ----------
def base_j(s='1.7'):
    J='floor(%s * 9.99)'%hu(s)
    ST,ANG,RAD,FS,TT,YW=pic(J)
    return ANG,RAD
COPIES_DEF={
 # nom : (NS source, emetteur, nb, instant, spawn [(var,type,expr)], update [(var,type,expr)])
 'Halo':(B+'NS_B_GroundGlow_Flux','Halo','1','0.0',lambda:[('Particles.Position',POS,'float3(0.0, 0.0, 4.0) * User.Scale')],
         lambda:[('Particles.Color',LC,'float4(User.Color.rgb * 1.2, saturate(%s / 0.45) * (1.0 - saturate((%s - 0.6) / 0.4)) * 0.8)'%(AGE,AGE))]),
 'Cailloux':(B+'NS_B_Debris_Mesh_Proc','Debris','18','0.05',
         lambda:[('Particles.Position',POS,'float3(cos(%s * 6.2832), sin(%s * 6.2832), 0.0) * sqrt(%s) * User.Radius * 1.1 * User.Scale + float3(0.0, 0.0, 4.0)'%(hu('1.1'),hu('1.1'),hu('2.2'))),
                 ('Particles.Velocity',V3,'float3((%s - 0.5) * 60.0, (%s - 0.5) * 60.0, lerp(140.0, 260.0, %s)) * User.Scale'%(hu('3.1'),hu('3.2'),hu('3.3'))),
                 ('Particles.MeshIndex',I32,'0')],
         lambda:[('Particles.Color',LC,'float4(User.RockColor.rgb, 1.0 - saturate((%s - 0.45) / 0.2))'%AGE)]),
 'PoussiereAnticip':(TB+'NS_T_Dust_Flux','Nuages','8','0.08',
         lambda:[('Particles.Position',POS,'float3(cos(%s * 6.2832), sin(%s * 6.2832), 0.0) * User.Radius * lerp(0.7, 1.1, %s) * User.Scale'%(hu('1.1'),hu('1.1'),hu('2.2'))),
                 ('Particles.Velocity',V3,'float3(0.0, 0.0, 20.0) * User.Scale')],
         lambda:[('Particles.Color',LC,'float4(%s, Particles.Color.a * 0.6)'%EARTH)]),
 'Debris':(B+'NS_B_Debris_Mesh_Proc','Debris','User.Count','0.56',
         lambda:[('Particles.Position',POS,'float3(%s * cos(%s), %s * sin(%s), 25.0) + float3(0.0, 0.0, 0.0) * User.Scale'%(base_j()[1],base_j()[0],base_j()[1],base_j()[0])),
                 ('Particles.Velocity',V3,'float3(cos(%s + (%s - 0.5)) * lerp(200.0, 600.0, %s), sin(%s + (%s - 0.5)) * lerp(200.0, 600.0, %s), lerp(450.0, 1000.0, %s)) * User.Scale'%(base_j()[0],hu('5.5'),hu('6.6'),base_j()[0],hu('5.5'),hu('6.6'),hu('7.7'))),
                 ('Particles.MeshIndex',I32,'int(%s * 2.99)'%hu('8.8'))],
         lambda:[('Particles.Color',LC,'float4(User.RockColor.rgb, 1.0 - saturate((%s - 0.75) / 0.25))'%NA)]),
 'Poussiere':(TB+'NS_T_Dust_Flux','Nuages','20','0.58',
         lambda:[('Particles.Position',POS,'float3(%s * cos(%s), %s * sin(%s), 0.0) + float3(%s - 0.5, %s - 0.5, 0.0) * 80.0 * User.Scale'%(base_j()[1],base_j()[0],base_j()[1],base_j()[0],hu('2.1'),hu('2.3'))),
                 ('Particles.Velocity',V3,'float3(cos(%s) * lerp(60.0, 220.0, %s), sin(%s) * lerp(60.0, 220.0, %s), 30.0) * User.Scale'%(base_j()[0],hu('3.4'),base_j()[0],hu('3.4')))],
         lambda:[('Particles.Color',LC,'float4(%s, Particles.Color.a)'%EARTH)]),
 'Bouffee':(TB+'NS_T_Smoke_Flux','Puffs','10','0.60',
         lambda:[('Particles.Position',POS,'float3(%s * cos(%s), %s * sin(%s), 30.0) * User.Scale'%(base_j()[1],base_j()[0],base_j()[1],base_j()[0])),
                 ('Particles.Velocity',V3,'float3(cos(%s) * 120.0, sin(%s) * 120.0, lerp(60.0, 160.0, %s)) * User.Scale'%(base_j()[0],base_j()[0],hu('3.4')))],
         lambda:[('Particles.Color',LC,'float4(%s * 0.8, Particles.Color.a * 0.85)'%EARTH)]),
 'PoussiereRetour':(TB+'NS_T_Dust_Flux','Nuages','10','0.8 + User.HoldTime',
         lambda:[('Particles.Position',POS,'float3(%s * cos(%s), %s * sin(%s), 0.0) * User.Scale'%(base_j()[1],base_j()[0],base_j()[1],base_j()[0])),
                 ('Particles.Velocity',V3,'float3(0.0, 0.0, 25.0) * User.Scale')],
         lambda:[('Particles.Color',LC,'float4(%s, Particles.Color.a * 0.8)'%EARTH)]),
}
def obj_candidats(src,em):
    t=json.dumps(call(S+'GetEmitterTopology',{'emitterRef':{'system':sr(src),'emitterName':em,'scriptName':'','moduleName':'','rendererIndex':-1,'inputNameStack':[]}}))
    found=sorted(set(re.findall(r':([A-Za-z0-9_]+)\.NiagaraScriptSource',t)))
    return found or [em+'_0',em]
def copie(n,o):
    src,em,cnt,t0,spf,upf=COPIES_DEF[n]
    base=src+'.'+src.split('/')[-1]+':'
    ok=None
    for c in obj_candidats(src,em)[:2]:
        inh=None
        try:
            try:
                inh=call(O+'get_properties',{'instance':{'refPath':base+c},'properties':['bIsInheritable']})
                call(O+'set_properties',{'instance':{'refPath':base+c},'values':json.dumps({'bIsInheritable':False})})
            except Exception: inh=None
            call(S+'AddEmitter',{'system':sr(T),'templateEmitter':{'refPath':base+c},'emitterName':n}); ok=c
        except Exception as ex: o.setdefault('refus',[]).append(c+': '+str(ex)[:120])
        finally:
            if inh is not None:
                try: call(O+'set_properties',{'instance':{'refPath':base+c},'values':json.dumps({'bIsInheritable':True})})
                except Exception: pass
        if ok: break
    if not ok: return
    hl(n,EU,'EmitterState','Loop Duration','3.2 + User.HoldTime')
    hl(n,EU,'SpawnBurst_Instantaneous','Spawn Count',cnt)
    hl(n,EU,'SpawnBurst_Instantaneous','Spawn Time',t0)
    emdata(n)
    setp(n,SP,spf())
    setp(n,UP,upf(),'SolveForcesAndVelocity')
    if n in ('Debris','Cailloux'):
        try: hl(n,UP,'GravityForce','Gravity','float3(0.0, 0.0, -1800.0)')
        except Exception as ex: o['grav_'+n]=str(ex)[:120]
        meshes=['Roche/SM_VFX_Rock_Debris_Chunk','Roche/SM_VFX_Rock_Debris_Slab','Roche/SM_VFX_Rock_Debris_Mass'] if n=='Debris' else ['Roche/SM_VFX_Rock_Debris_Pebble']
        p={'Meshes':[{'mesh':sr(M3+x),'scale':{'x':1,'y':1,'z':1}} for x in meshes],'bOverrideMaterials':True,'OverrideMaterials':[{'explicitMat':sr(DEB)}]}
        call(S+'SetRendererData',{'renderer':ref(n,ri=0),'rendererData':{'propertyValues':json.dumps(p)}})
    o.setdefault('copies',[]).append(n)

USERS=[('User.Scale',FL,{'value':1.0},'Echelle globale'),('User.Radius',FL,{'value':300.0},'Rayon du cercle de pics (cm)'),
       ('User.Tilt',FL,{'value':20.0},'Inclinaison des pics vers l exterieur (degres)'),('User.HoldTime',FL,{'value':0.9},'Tenue des pics avant le retour (s)'),
       ('User.Color',LC,{'r':1.0,'g':0.32,'b':0.04,'a':1.0},'Lueur des fissures'),('User.RockColor',LC,{'r':1.0,'g':1.0,'b':1.0,'a':1.0},'Teinte de la roche (multiplie le materiau)'),
       ('User.Count',FL,{'value':30.0},'Nombre de debris'),('User.Force',FL,{'value':1.0},'Force des debris (brique)'),('User.LifeTime',FL,{'value':1.5},'Duree des couches de briques'),
       ('User.Intensity',FL,{'value':1.0},'Intensite du halo (brique)'),('User.Pulse',FL,{'value':0.0},'Pulsation du halo (brique)'),('User.PulseSpeed',FL,{'value':1.0},'Vitesse de pulsation (brique)')]
def users():
    have=[u['name'] for u in call(S+'GetUserVariables',{'system':sr(T)})['userVariables']]
    add=[{'name':n,'description':d,'type':{'classStructOrEnum':{'refPath':t}},'defaultValue':{'struct':{'refPath':t},'value':v}} for n,t,v,d in USERS if n not in have]
    if add: call(S+'AddUserVariables',{'system':sr(T),'variablesToAdd':add})
def touch():
    for e in ems():
        t=call(S+'GetEmitterTopology',{'emitterRef':ref(e)})
        for key,sc in (('particleSpawnScript',SP),('particleUpdateScript',UP)):
            mm=[x for x in t[key]['modules'] if x.get('bIsSetParametersModule')]
            if not mm: continue
            mm=mm[-1]; nm=mm['inputs'][0]['name']
            x=call(S+'GetStackInputData',{'stackInputRef':ref(e,sc,mm['moduleName'],[nm])})['value']['hlslExpression']
            hl(e,sc,mm['moduleName'],nm,x+' '); hl(e,sc,mm['moduleName'],nm,x)
def comp():
    time.sleep(0.5)
    for _ in range(150):
        cs=call(S+'GetSystemCompileState',{'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
        time.sleep(0.2)
    return cs['bHasErrors']
def refresh():
    for e in ems():
        try:
            call(S+'SetModuleEnabled',{'moduleRef':ref(e,EU,'SpawnBurst_Instantaneous'),'bEnabled':False}); comp()
            call(S+'SetModuleEnabled',{'moduleRef':ref(e,EU,'SpawnBurst_Instantaneous'),'bEnabled':True}); comp()
        except Exception: pass
ETAPE='a'
COPIES=[]
def run():
    o={}
    try:
        if not call(A+'exists',{'path':T}):
            call(S+'CreateNiagaraSystem',{'assetName':T.split('/')[-1],'assetPath':T.rsplit('/',1)[0],'templateSystem':{'refPath':'/Niagara/DefaultAssets/DefaultSystem.DefaultSystem'}})
        if 'Fountain' in ems(): call(S+'RemoveEmitter',{'emitterToRemove':ref('Fountain')})
        users()
        if ETAPE=='a': etape_a()
        if ETAPE=='b': etape_b()
        if ETAPE=='c':
            for n in COPIES:
                if n not in ems(): copie(n,o)
        o['c0']=comp()
        touch(); comp()
        if ETAPE in ('b','c','refresh'): refresh()
    except Exception as ex: o['ex']=str(ex)[:900]
    o['err']=comp(); o['ems']=ems()
    if not o['err'] and 'ex' not in o: o['save']=call(A+'save_assets',{'asset_paths':[T]})
    return o
