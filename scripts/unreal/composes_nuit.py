# Script execute_tool_script : 5 composes de la nuit du 2026-12-03 dans /Game/VFXCreator/Composed/.
# ChainLightning, Campfire, Summon, WaterImpact, FireExplosion. Variables communes : Couleur, Echelle.
# Iteration 3 (version executee) : feu de camp sans NS_B_Rising (les braises du feu v4B suffisent) ; chaine : eclair 1,3,
# arcs 0,4 s, flashs plus forts. Iteration 2 : travail/composes_nuit_iter2.py.
# Iteration 2 : arcs 1,4 ; halo du feu de camp reduit ; colonne 320 cm ; fumees plus denses ;
# CouleurAnneau separee (eau, explosion) ; explosion Flux 0,9 et petits feux plus grands. Iteration 1 : travail/composes_nuit_iter1.py
# TEST "effet cree correctement" : chaque apparition est suivie d'un IsValid ; si l'effet n'a pas ete cree
# (culling, asset manquant), le Blueprint affiche et journalise "VFXC : effet non cree : <nom>" et continue
# sans erreur "Accessed None". Construction : Sequence(then_0 = test + reglages, then_1 = suite du deroule).
import json
A='editor_toolset.toolsets.asset.AssetTools.'
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
AC='editor_toolset.toolsets.actor.ActorTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
BR='/Game/VFXCreator/Bricks/'
FX='/Game/VFXCreator/Templates/Flux/'
PK='/Game/VFXCreator/Templates/Pack/'
WA='/Game/VFXCreator/Generated/Water/'
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def mv(x,y,z): return '(Math|Vector|MakeVector :X %s :Y %s :Z %s)'%(x,y,z)
def at(dx,dy,dz,org='base'): return '(+ %s %s)'%(org,mv('(* ech %s)'%dx,'(* ech %s)'%dy,'(* ech %s)'%dz))
# --- etapes du deroule, repliees en Sequence imbriquees ---
def SP(v,path,loc,scale,col='c',life=None,floats=(),vecs=()):
    n=path.split('/')[-1]
    st=['(Niagara|SetNiagaraVariable(Float) :self %s :InVariableName \"User.Scale\" :InValue (* ech %s))'%(v,scale)]
    if col: st.append('(Niagara|SetNiagaraVariable(LinearColor) :self %s :InVariableName \"User.Color\" :InValue %s)'%(v,col))
    if life: st.append('(Niagara|SetNiagaraVariable(Float) :self %s :InVariableName \"User.LifeTime\" :InValue %s)'%(v,life))
    for k,x in floats: st.append('(Niagara|SetNiagaraVariable(Float) :self %s :InVariableName \"User.%s\" :InValue %s)'%(v,k,x))
    for k,x in vecs: st.append('(Niagara|SetNiagaraVariable(Vector3) :self %s :InVariableName \"User.%s\" :InValue %s)'%(v,k,x))
    return ('sp',v,'(bind %s (Niagara|SpawnSystematLocation :SystemTemplate \"%s.%s\" :Location %s))'%(v,path,n,loc),st,n)
def OFF(v): return ('off',v)
def RAW(s): return ('raw',s)
def DELAY(t): return ('raw','(Utilities|FlowControl|Delay :Duration %s)'%t)
def fold(steps):
    code=''
    for s in reversed(steps):
        if s[0]=='raw': code=s[1]+'\n'+code
        elif s[0]=='sp':
            _,v,spawn,st,n=s
            test='(Utilities|IsValid %s (:\"Is Valid\" %s) (:\"Is Not Valid\" (Development|PrintString :InString \"VFXC : effet non cree : %s\" :Duration 5.0)))'%(v,' '.join(st),n)
            code=spawn+'\n'+('(Utilities|FlowControl|Sequence (:then_0 %s) (:then_1 %s))'%(test,code) if code.strip() else test)+'\n'
        elif s[0]=='off':
            test='(Utilities|IsValid %s (:\"Is Valid\" (Components|Activation|Deactivate :self %s)) (:\"Is Not Valid\"))'%(s[1],s[1])
            code=('(Utilities|FlowControl|Sequence (:then_0 %s) (:then_1 %s))'%(test,code) if code.strip() else test)+'\n'
    return code
HEAD='(event EventBeginPlay\n(bind c (Variables|Default|GetCouleur))\n(bind ech (Variables|Default|GetEchelle))\n(bind base (Transformation|GetActorLocation))\n'
def make(name, variables, steps, cdo_vals):
    P='/Game/VFXCreator/Composed/'+name
    BP={'refPath':P+'.'+name}; G={'refPath':P+'.'+name+':EventGraph'}
    if not call(A+'exists', {'path':P}): call(B+'create', {'folder_path':'/Game/VFXCreator/Composed','asset_name':name,'asset_type':{'refPath':'/Script/Engine.Actor'}})
    have=str(call(B+'list_variables', {'blueprint':BP}))
    for n,t in variables:
        if n not in have: call(B+'add_variable', {'blueprint':BP,'name':n,'type_name':t})
        call(B+'set_variable_instance_editable', {'blueprint':BP,'variable_name':n,'instance_editable':True})
    call(B+'compile_blueprint', {'blueprint':BP})
    for n in call(B+'find_nodes', {'graph':G,'title':''}):
        if 'K2Node_Event_' not in n['refPath']: call(B+'delete_node', {'node':n})
    code=HEAD+fold(steps)+')\n'
    out={'write':str(call(B+'write_graph_dsl', {'graph':G,'code':code}))[:300]}
    out['comp']=str(call(B+'compile_blueprint', {'blueprint':BP,'warnings_as_errors':True}))[:300]
    call(O+'set_properties', {'instance':{'refPath':P+'.Default__'+name+'_C'},'values':json.dumps(cdo_vals)})
    r=str(call(B+'read_graph_dsl', {'graph':G}))
    out['spawns']=r.count('SpawnSystemAtLocation'); out['isvalid']=r.count('IsValid')
    out['saved']=call(A+'save_assets', {'asset_paths':[P]})
    return out
V=[('Couleur','LinearColor'),('Echelle','float')]
def chain():
    # Eclair du ciel (v4B) sur la 1re cible, puis arcs (v4A) qui sautent de cible en cible toutes les 0,12 s.
    s=[RAW('(bind p1 (+ base (Variables|Default|GetCible1)))'),RAW('(bind p2 (+ base (Variables|Default|GetCible2)))'),RAW('(bind p3 (+ base (Variables|Default|GetCible3)))')]
    s+=[SP('ciel',FX+'NS_T_Lightning_v4B','base','1.3','c','0.6'),DELAY('0.09')]
    s+=[SP('f0',BR+'NS_B_Flash','base','1.2','c',None,[('LightIntensity','200.0')]),SP('r0',BR+'NS_B_RingGrow','base','0.8','c','0.45'),SP('e0',FX+'NS_T_Sparks_Flux_v2',at(0,0,20),'0.9')]
    pts=['base','p1','p2','p3']
    for i in range(1,4):
        s+=[DELAY('0.12')]
        s+=[SP('a%d'%i,BR+'NS_B_ElectricArc',pts[i-1],'1.4','c','0.4',[],[('EndPos','(- %s %s)'%(pts[i],pts[i-1]))])]
        s+=[SP('f%d'%i,BR+'NS_B_Flash',pts[i],'1.0','c',None,[('LightIntensity','140.0')]),SP('r%d'%i,BR+'NS_B_RingGrow',pts[i],'0.5','c','0.35'),SP('e%d'%i,FX+'NS_T_Sparks_Flux_v2',at(0,0,20,pts[i]),'0.6')]
    s+=[DELAY('0.25')]+[OFF('a%d'%i) for i in range(1,4)]
    s+=[SP('brume',BR+'NS_T_Mist_v2_SansPrechauffage','base','0.6','(Variables|Default|GetCouleurBrume)','2.0',[('Radius','200.0'),('Density','0.6')])]
    s+=[DELAY('1.5'),OFF('brume'),RAW('(Actor|SetLifeSpan :InLifespan 2.0)')]
    return make('BP_VFXC_ChainLightning',V+[('Cible1','Vector'),('Cible2','Vector'),('Cible3','Vector'),('CouleurBrume','LinearColor')],s,
                {'Couleur':{'r':0.45,'g':0.7,'b':1.0,'a':1},'Echelle':1.0,'Cible1':{'x':0.0,'y':350.0,'z':0.0},'Cible2':{'x':-150.0,'y':650.0,'z':0.0},'Cible3':{'x':100.0,'y':950.0,'z':0.0},'CouleurBrume':{'r':0.45,'g':0.55,'b':0.7,'a':0.12}})
def campfire():
    # Feu de camp en boucle : feu v4B + halo au sol qui palpite + braises lentes + fumee sombre au-dessus.
    s=[SP('feu',PK+'NS_T_Fire_v4B','base','1.0',None),
       SP('halo',BR+'NS_B_GroundGlow',at(0,0,2),'1.0','c',None,[('Radius','140.0'),('Intensity','0.5'),('Pulse','0.35'),('PulseSpeed','7.0')]),
       SP('fumee',BR+'NS_B_DarkSmoke',at(0,0,140),'0.8','(Variables|Default|GetCouleurFumee)',None,[('Density','1.0')])]
    return make('BP_VFXC_Campfire',V+[('CouleurFumee','LinearColor')],s,{'Couleur':{'r':1.0,'g':0.45,'b':0.12,'a':1},'CouleurFumee':{'r':1.0,'g':1.0,'b':1.0,'a':1},'Echelle':1.0})
def summon():
    # Invocation : cercle + anneaux qui s'ouvrent + braises, puis colonne de lumiere + eclat + fumee sombre.
    s=[SP('cercle',FX+'NS_T_MagicCircle_v2',at(0,0,2),'1.0'),
       SP('halo',BR+'NS_B_GroundGlow',at(0,0,1),'1.0','c','2.0',[('Radius','260.0'),('Pulse','0.5'),('PulseSpeed','3.0')]),
       SP('anneau1',BR+'NS_B_RingGrow','base','1.0','c','0.7',[('Radius','300.0')]),
       SP('monte',BR+'NS_B_Rising','base','1.0','c',None,[('Density','2.5'),('Height','350.0'),('Radius','160.0')]),
       DELAY('0.45'),
       SP('anneau2',BR+'NS_B_RingGrow','base','1.0','c','0.6',[('Radius','220.0')]),
       DELAY('0.45'),
       SP('colonne',BR+'NS_B_LightColumn','base','1.0','c','1.6',[('Height','520.0'),('Width','320.0')]),
       SP('flash',BR+'NS_B_Flash',at(0,0,120),'1.2','c',None,[('LightIntensity','150.0')]),
       SP('anneau3',BR+'NS_B_RingGrow','base','1.2','c','0.5',[('Radius','420.0')]),
       SP('fumee',BR+'NS_B_DarkSmoke','base','1.2','(Variables|Default|GetCouleurFumee)',None,[('Density','2.0')]),
       DELAY('0.7'),OFF('fumee'),
       DELAY('0.8'),OFF('cercle'),OFF('halo'),OFF('monte'),
       RAW('(Actor|SetLifeSpan :InLifespan 3.0)')]
    return make('BP_VFXC_Summon',V+[('CouleurFumee','LinearColor')],s,{'Couleur':{'r':0.7,'g':0.45,'b':1.0,'a':1},'CouleurFumee':{'r':0.6,'g':0.5,'b':0.8,'a':1},'Echelle':1.0})
def water():
    # Impact d'eau magique : flash bleu + anneau + onde, plouf cuit (B2), bruine.
    s=[SP('flash',BR+'NS_B_Flash',at(0,0,40),'1.0','c',None,[('LightIntensity','120.0')]),
       SP('anneau',BR+'NS_B_RingGrow','base','1.0','(Variables|Default|GetCouleurAnneau)','0.55',[('Radius','280.0')]),
       SP('onde',FX+'NS_T_Shockwave_Flux',at(0,0,5),'1.0','c','0.5'),
       SP('plouf',WA+'NS_Water_B2_Plouf','base','0.8','(Variables|Default|GetCouleurEau)'),
       DELAY('0.15'),
       SP('anneau2',BR+'NS_B_RingGrow','base','1.0','(Variables|Default|GetCouleurAnneau)','0.7',[('Radius','380.0')]),
       SP('bruine',BR+'NS_T_Mist_v2_SansPrechauffage','base','0.7','(Variables|Default|GetCouleurBrume)','2.0',[('Radius','220.0'),('Density','0.7')]),
       DELAY('2.0'),OFF('bruine'),RAW('(Actor|SetLifeSpan :InLifespan 2.0)')]
    return make('BP_VFXC_WaterImpact',V+[('CouleurEau','LinearColor'),('CouleurBrume','LinearColor'),('CouleurAnneau','LinearColor')],s,
                {'Couleur':{'r':0.35,'g':0.7,'b':1.0,'a':1},'CouleurEau':{'r':0.55,'g':0.8,'b':1.0,'a':1},'CouleurBrume':{'r':0.6,'g':0.75,'b':0.9,'a':0.12},'CouleurAnneau':{'r':0.15,'g':0.35,'b':0.7,'a':1},'Echelle':1.0})
def explosion():
    # Explosion de feu : flash + boule Flux + anneau + debris + etincelles, puis petits feux v4B, fumee sombre, marque.
    s=[SP('flash',BR+'NS_B_Flash',at(0,0,80),'1.5','c',None,[('LightIntensity','300.0')]),
       SP('expl',FX+'NS_T_Explosion_Flux','base','0.9'),
       SP('anneau',BR+'NS_B_RingGrow','base','1.2','(Variables|Default|GetCouleurAnneau)','0.45',[('Radius','380.0')]),
       SP('deb',BR+'NS_B_Debris_Mesh','base','1.1',None,None,[('Force','600.0')]),
       SP('etin',FX+'NS_T_Sparks_Flux_v2',at(0,0,40),'1.3'),
       DELAY('0.2'),
       SP('feu1',PK+'NS_T_Fire_v4B',at(90,-40,0),'0.75',None),SP('feu2',PK+'NS_T_Fire_v4B',at(-70,70,0),'0.6',None),SP('feu3',PK+'NS_T_Fire_v4B',at(-30,-90,0),'0.5',None),
       SP('marque',BR+'NS_B_GroundMark_v2','base','1.3',None),
       DELAY('0.2'),
       SP('fumee',BR+'NS_B_DarkSmoke',at(0,0,60),'1.3','(Variables|Default|GetCouleurFumee)',None,[('Density','1.6')]),
       DELAY('1.6'),OFF('fumee'),
       DELAY('0.8'),OFF('feu1'),OFF('feu2'),OFF('feu3'),
       RAW('(Actor|SetLifeSpan :InLifespan 3.5)')]
    return make('BP_VFXC_FireExplosion',V+[('CouleurFumee','LinearColor'),('CouleurAnneau','LinearColor')],s,{'Couleur':{'r':1.6,'g':0.55,'b':0.12,'a':1},'CouleurAnneau':{'r':0.7,'g':0.25,'b':0.05,'a':1},'CouleurFumee':{'r':1.0,'g':0.9,'b':0.8,'a':1},'Echelle':1.0})
def run():
    out={}
    for f in (chain,campfire,summon,water,explosion):
        try: out[f.__name__]=f()
        except Exception as ex: out[f.__name__]='ERREUR '+str(ex)[:400]
    return out
