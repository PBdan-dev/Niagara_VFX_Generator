# Script pour ProgrammaticToolset.execute_tool_script : graphe de /Game/VFXCreator/Composed/BP_VFXC_ElectricBlast.
# Timeline : CHARGE (0 - 0,45 s) / DECHARGE (0,45 - 0,6 s) / EXPLOSION (0,6 s) / APRES-COUP (0,8 - 3 s).
import json
A='editor_toolset.toolsets.asset.AssetTools.'
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
P='/Game/VFXCreator/Composed/BP_VFXC_ElectricBlast'
BP={'refPath':P+'.BP_VFXC_ElectricBlast'}
G={'refPath':P+'.BP_VFXC_ElectricBlast:EventGraph'}
BR='/Game/VFXCreator/Bricks/'
FX='/Game/VFXCreator/Templates/Flux/'
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sp(v, path, loc, scale, col='c', life=None):
    n=path.split('/')[-1]
    s='  (bind %s (Niagara|SpawnSystematLocation :SystemTemplate "%s.%s" :Location %s))\n'%(v,path,n,loc)
    if col: s+='  (Niagara|SetNiagaraVariable(LinearColor) :self %s :InVariableName "User.Color" :InValue %s)\n'%(v,col)
    s+='  (Niagara|SetNiagaraVariable(Float) :self %s :InVariableName "User.Scale" :InValue (* ech %s))\n'%(v,scale)
    if life: s+='  (Niagara|SetNiagaraVariable(Float) :self %s :InVariableName "User.LifeTime" :InValue %s)\n'%(v,life)
    return s
def fl(v,name,x): return '  (Niagara|SetNiagaraVariable(Float) :self %s :InVariableName "%s" :InValue %s)\n'%(v,name,x)
def vec(v,name,x): return '  (Niagara|SetNiagaraVariable(Vector3) :self %s :InVariableName "%s" :InValue %s)\n'%(v,name,x)
def mv(x,y,z): return '(Math|Vector|MakeVector :X %s :Y %s :Z %s)'%(x,y,z)
def delay(t): return '  (Utilities|FlowControl|Delay :Duration %s)\n'%t
def off(v): return '  (Components|Activation|Deactivate :self %s)\n'%v
def run():
    if 'CouleurBrume' not in str(call(B+'list_variables', {'blueprint':BP})):
        call(B+'add_variable', {'blueprint':BP,'name':'CouleurBrume','type_name':'LinearColor'})
        call(B+'set_variable_instance_editable', {'blueprint':BP,'variable_name':'CouleurBrume','instance_editable':True})
        call(B+'compile_blueprint', {'blueprint':BP})
    for n in call(B+'find_nodes', {'graph':G,'title':''}):
        if 'K2Node_Event_' not in n['refPath']: call(B+'delete_node', {'node':n})
    c='(event EventBeginPlay\n'
    c+='  (bind c (Variables|Default|GetCouleur))\n  (bind ech (Variables|Default|GetEchelle))\n  (bind cible (Variables|Default|GetCible))\n'
    c+='  (bind base (Transformation|GetActorLocation))\n'
    c+='  (bind src (+ base '+mv('0.0','0.0','(Variables|Default|GetHauteurSource)')+'))\n'
    c+='  (bind tgt (+ base cible))\n'
    c+='  (bind rel (- tgt src))\n'
    # CHARGE
    c+=sp('arc1',BR+'NS_B_ElectricArc','src','0.5')+vec('arc1','User.EndPos','rel')
    c+=sp('arc2',BR+'NS_B_ElectricArc','src','0.35')+vec('arc2','User.EndPos','(+ rel '+mv('0.0','40.0','60.0')+')')
    c+=sp('halo',BR+'NS_B_GroundGlow','tgt','0.8')+fl('halo','User.Pulse','1.0')+fl('halo','User.PulseSpeed','3.0')+fl('halo','User.LifeTime','0.8')
    c+=sp('monte',BR+'NS_B_Rising','tgt','0.8')+fl('monte','User.Density','2.0')
    c+=sp('srcglow',BR+'NS_B_GroundGlow','base','0.5')+fl('srcglow','User.Pulse','1.0')+fl('srcglow','User.PulseSpeed','4.0')+fl('srcglow','User.LifeTime','0.8')
    c+=sp('srcmonte',BR+'NS_B_Rising','base','0.6')+fl('srcmonte','User.Density','1.5')
    c+=delay('0.45')
    # DECHARGE
    c+=off('arc1')+off('arc2')
    c+=sp('arcmain',BR+'NS_B_ElectricArc','src','2.2')+vec('arcmain','User.EndPos','rel')
    c+=sp('flash',BR+'NS_B_Flash','tgt','1.5')+fl('flash','User.LightIntensity','300.0')
    c+=delay('0.15')
    c+=off('arcmain')+off('monte')+off('srcglow')+off('srcmonte')
    # EXPLOSION
    c+=sp('onde',FX+'NS_T_Shockwave_Flux','tgt','1.2','c','0.5')
    c+=sp('etin',FX+'NS_T_Sparks_Flux_v2','(+ tgt '+mv('0.0','0.0','40.0')+')','1.2')
    c+=sp('deb','/Game/VFXCreator/Bricks/NS_B_Debris_Mesh','tgt','1.0',None)
    c+=sp('dist',BR+'NS_B_Distortion','tgt','1.2',None)+fl('dist','User.Rate','14.0')
    for i,(x,y,z) in enumerate([('220.0','0.0','60.0'),('-160.0','170.0','40.0'),('-60.0','-220.0','80.0'),('90.0','140.0','160.0')]):
        c+=sp('etoile%d'%i,BR+'NS_B_ElectricArc','(+ tgt '+mv('0.0','0.0','30.0')+')','0.4')+vec('etoile%d'%i,'User.EndPos',mv(x,y,z))
    c+=delay('0.3')
    for i in range(4): c+=off('etoile%d'%i)
    c+=off('dist')+off('halo')
    # APRES-COUP
    c+=sp('marque',BR+'NS_B_GroundMark_v2','tgt','1.0',None)
    c+=sp('brume',BR+'NS_T_Mist_SansPrechauffage','tgt','0.7','(Variables|Default|GetCouleurBrume)')+fl('brume','User.Radius','220.0')+fl('brume','User.Density','0.6')+fl('brume','User.LifeTime','3.0')
    c+=delay('0.2')
    c+=sp('residu',FX+'NS_T_Sparks_Flux_v2','tgt','0.5')
    c+=delay('1.5')
    c+=off('brume')
    c+='  (Actor|SetLifeSpan :InLifespan 1.0))\n'
    out={'write':str(call(B+'write_graph_dsl', {'graph':G,'code':c}))[:400]}
    out['comp']=str(call(B+'compile_blueprint', {'blueprint':BP,'warnings_as_errors':True}))[:400]
    cdo={'refPath':P+'.Default__BP_VFXC_ElectricBlast_C'}
    call(O+'set_properties', {'instance':cdo,'values':json.dumps({'Couleur':{'r':0.4,'g':0.75,'b':1.0,'a':1},'Echelle':1.0,'Cible':{'x':700.0,'y':0.0,'z':0.0},'HauteurSource':180.0,'CouleurBrume':{'r':0.45,'g':0.55,'b':0.7,'a':0.12}})})
    r=str(call(B+'read_graph_dsl', {'graph':G}))
    out['spawns']=r.count('SpawnSystemAtLocation'); out['vec']=r.count('Vector3'); out['delays']=r.count('Delay')
    out['saved']=call(A+'save_assets', {'asset_paths':[P]})
    return out
