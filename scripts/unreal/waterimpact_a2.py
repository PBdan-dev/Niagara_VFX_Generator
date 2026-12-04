# Script execute_tool_script (2026-12-03, demande de PB via le coordinateur) : BP_VFXC_WaterImpact passe du plouf
# cuit B2 (ecarte par PB : explosion non centree) au gros plouf A2 produit depuis NS_T_Water_Flux (Test/NS_Water_A2_Plouf).
# 1) copie de l'ancienne version -> A_Supprimer/Composed/BP_VFXC_WaterImpact_avant_A2 (conservee, non supprimee)
# 2) graphe reecrit dans Templates/3_Complexes/BP_VFXC_WaterImpact (memes etapes que composes_nuit.py, chemins du
#    rangement du 03/12 ; seuls le plouf, son echelle et le timing changent). Reglages : PLOUF_ECH, ANNEAU2_DELAI.
# NOTE : A2 a ensuite ete deplace vers Templates/2_Base/NS_T_Water_Splash_Flux (le BP a suivi) ; pour relancer, changer TE+'NS_Water_A2_Plouf'.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
BR='/Game/VFXCreator/Templates/1_Briques/'
BA='/Game/VFXCreator/Templates/2_Base/'
TE='/Game/VFXCreator/Test/'
PLOUF_ECH='1.1'
ANNEAU2_DELAI='0.3'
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
    P='/Game/VFXCreator/Templates/3_Complexes/'+name
    BP={'refPath':P+'.'+name}; G={'refPath':P+'.'+name+':EventGraph'}
    if not call(A+'exists', {'path':P}): call(B+'create', {'folder_path':'/Game/VFXCreator/Templates/3_Complexes','asset_name':name,'asset_type':{'refPath':'/Script/Engine.Actor'}})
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
def water():
    # Impact d'eau magique : plouf A2 (membrane qui monte puis se dechire vers 0,42 s), flash bleu, anneau, onde ;
    # 2e anneau au moment de la dechirure ; bruine.
    s=[SP('plouf',TE+'NS_Water_A2_Plouf','base',PLOUF_ECH,'(Variables|Default|GetCouleurEau)'),
       SP('flash',BR+'NS_B_Flash_Proc',at(0,0,40),'1.0','c',None,[('LightIntensity','120.0')]),
       SP('anneau',BR+'NS_B_RingGrow_Proc','base','1.0','(Variables|Default|GetCouleurAnneau)','0.55',[('Radius','280.0')]),
       SP('onde',BA+'NS_T_Shockwave_Flux',at(0,0,5),'1.0','c','0.5'),
       DELAY(ANNEAU2_DELAI),
       SP('anneau2',BR+'NS_B_RingGrow_Proc','base','1.0','(Variables|Default|GetCouleurAnneau)','0.7',[('Radius','380.0')]),
       SP('bruine',BR+'NS_B_Mist_NoWarmup_Flux','base','0.7','(Variables|Default|GetCouleurBrume)','2.0',[('Radius','220.0'),('Density','0.7')]),
       DELAY('2.0'),OFF('bruine'),RAW('(Actor|SetLifeSpan :InLifespan 2.0)')]
    return make('BP_VFXC_WaterImpact',V+[('CouleurEau','LinearColor'),('CouleurBrume','LinearColor'),('CouleurAnneau','LinearColor')],s,
                {'Couleur':{'r':0.35,'g':0.7,'b':1.0,'a':1},'CouleurEau':{'r':0.55,'g':0.8,'b':1.0,'a':1},'CouleurBrume':{'r':0.6,'g':0.75,'b':0.9,'a':0.12},'CouleurAnneau':{'r':0.15,'g':0.35,'b':0.7,'a':1},'Echelle':1.0})
def run():
    out={}
    old='/Game/VFXCreator/A_Supprimer/Composed/BP_VFXC_WaterImpact_avant_A2'
    if not call(A+'exists',{'path':old}):
        out['copie']=call(A+'duplicate',{'path':'/Game/VFXCreator/Templates/3_Complexes/BP_VFXC_WaterImpact','new_path':old})
        out['copie_saved']=call(A+'save_assets',{'asset_paths':[old]})
    out['water']=water()
    return out
