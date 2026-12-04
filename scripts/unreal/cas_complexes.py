# Script pour ProgrammaticToolset.execute_tool_script : 4 cas complexes dans /Game/VFXCreator/Composed/.
# HealSpell, PortalOpen, FireSlash, Meteor. Variables communes : Couleur, Echelle.
# NOTE : version executee = celle-ci avec densites de brume 1,2 (soin, portail) et 1,5 (meteorite), alpha brume 0,1 a 0,15,
# et pour le portail un graphe refait (eclat, puis portail a pleine taille a 0,25 s, sans changement d'echelle).
import json
A='editor_toolset.toolsets.asset.AssetTools.'
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
AC='editor_toolset.toolsets.actor.ActorTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
BR='/Game/VFXCreator/Bricks/'
FX='/Game/VFXCreator/Templates/Flux/'
PK='/Game/VFXCreator/Templates/Pack/'
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def sp(v, path, loc, scale, col='c', life=None):
    n=path.split('/')[-1]
    s='  (bind %s (Niagara|SpawnSystematLocation :SystemTemplate "%s.%s" :Location %s))\n'%(v,path,n,loc)
    if col: s+='  (Niagara|SetNiagaraVariable(LinearColor) :self %s :InVariableName "User.Color" :InValue %s)\n'%(v,col)
    s+='  (Niagara|SetNiagaraVariable(Float) :self %s :InVariableName "User.Scale" :InValue (* ech %s))\n'%(v,scale)
    if life: s+='  (Niagara|SetNiagaraVariable(Float) :self %s :InVariableName "User.LifeTime" :InValue %s)\n'%(v,life)
    return s
def fl(v,name,x): return '  (Niagara|SetNiagaraVariable(Float) :self %s :InVariableName "%s" :InValue %s)\n'%(v,name,x)
def mv(x,y,z): return '(Math|Vector|MakeVector :X %s :Y %s :Z %s)'%(x,y,z)
def delay(t): return '  (Utilities|FlowControl|Delay :Duration %s)\n'%t
def off(v): return '  (Components|Activation|Deactivate :self %s)\n'%v
HEAD='(event EventBeginPlay\n  (bind c (Variables|Default|GetCouleur))\n  (bind ech (Variables|Default|GetEchelle))\n  (bind base (Transformation|GetActorLocation))\n'
def make(name, comps, variables, code, cdo_vals, comp_props):
    P='/Game/VFXCreator/Composed/'+name
    BP={'refPath':P+'.'+name}; G={'refPath':P+'.'+name+':EventGraph'}; C=P+'.'+name+'_C:'
    if not call(A+'exists', {'path':P}): call(B+'create', {'folder_path':'/Game/VFXCreator/Composed','asset_name':name,'asset_type':{'refPath':'/Script/Engine.Actor'}})
    cdo=call(B+'get_default_object', {'blueprint':BP})
    names=' '.join(c['refPath'] for c in call(AC+'get_components', {'actor':cdo}))
    for n,cls in comps:
        if n not in names: call(AC+'add_component', {'owner':BP,'component_type':{'refPath':cls},'name':n})
    have=str(call(B+'list_variables', {'blueprint':BP}))
    for n,t in variables:
        if n not in have: call(B+'add_variable', {'blueprint':BP,'name':n,'type_name':t})
        call(B+'set_variable_instance_editable', {'blueprint':BP,'variable_name':n,'instance_editable':True})
    call(B+'compile_blueprint', {'blueprint':BP})
    for n,vals in comp_props.items():
        call(O+'set_properties', {'instance':{'refPath':C+n+'_GEN_VARIABLE'},'values':json.dumps(vals)})
    for n in call(B+'find_nodes', {'graph':G,'title':''}):
        if 'K2Node_Event_' not in n['refPath']: call(B+'delete_node', {'node':n})
    out={'write':str(call(B+'write_graph_dsl', {'graph':G,'code':code}))[:300]}
    out['comp']=str(call(B+'compile_blueprint', {'blueprint':BP,'warnings_as_errors':True}))[:300]
    call(O+'set_properties', {'instance':{'refPath':P+'.Default__'+name+'_C'},'values':json.dumps(cdo_vals)})
    out['spawns']=str(call(B+'read_graph_dsl', {'graph':G})).count('SpawnSystemAtLocation')
    out['saved']=call(A+'save_assets', {'asset_paths':[P]})
    return out
def run():
    out={}
    V=[('Couleur','LinearColor'),('Echelle','float')]
    # 1. Sort de soin : ~1,8 s comme le soin Pack
    c=HEAD
    c+=sp('flash',BR+'NS_B_Flash','(+ base '+mv('0.0','0.0','60.0')+')','0.8')+fl('flash','User.LightIntensity','40.0')
    c+=sp('cercle',FX+'NS_T_MagicCircle_v2','base','1.0')
    c+=sp('halo',BR+'NS_B_GroundGlow','base','0.9')+fl('halo','User.Pulse','0.6')+fl('halo','User.PulseSpeed','2.0')+fl('halo','User.LifeTime','0.8')
    c+=sp('brume',BR+'NS_T_Mist_v2_SansPrechauffage','base','0.6','(Variables|Default|GetCouleurBrume)')+fl('brume','User.Radius','200.0')+fl('brume','User.Density','0.6')+fl('brume','User.LifeTime','2.5')
    c+=delay('0.2')
    c+=sp('monte',BR+'NS_B_Rising','base','1.0')+fl('monte','User.Density','3.0')+fl('monte','User.LifeTime','1.4')
    c+=delay('0.6')
    c+=sp('flash2',BR+'NS_B_Flash','(+ base '+mv('0.0','0.0','120.0')+')','0.6')+fl('flash2','User.LightIntensity','25.0')
    c+=delay('1.0')
    c+=off('cercle')+off('halo')+off('brume')+off('monte')
    c+='  (Actor|SetLifeSpan :InLifespan 3.0))\n'
    out['heal']=make('BP_VFXC_HealSpell',[],V+[('CouleurBrume','LinearColor')],c,{'Couleur':{'r':0.4,'g':1.0,'b':0.5,'a':1},'CouleurBrume':{'r':0.5,'g':0.8,'b':0.55,'a':0.12},'Echelle':1.0},{})
    # 2. Ouverture de portail puis maintien en boucle
    c=HEAD
    c+='  (bind centre (+ base '+mv('0.0','0.0','(* ech 160.0)')+'))\n'
    c+=sp('dist',BR+'NS_B_Distortion','centre','1.2',None)+fl('dist','User.Rate','12.0')
    c+=sp('flash',BR+'NS_B_Flash','centre','1.0')+fl('flash','User.LightIntensity','80.0')
    c+=sp('halo',BR+'NS_B_GroundGlow','base','1.0')+fl('halo','User.Pulse','0.4')
    c+=sp('brume',BR+'NS_T_Mist_v2_SansPrechauffage','base','0.8','(Variables|Default|GetCouleurBrume)')+fl('brume','User.Density','0.6')
    c+=sp('portail',FX+'NS_T_Portal_Flux','centre','0.35')
    c+=delay('0.12')
    c+=fl('portail','User.Scale','(* ech 0.65)')
    c+=delay('0.12')
    c+=fl('portail','User.Scale','ech')
    c+=sp('monte',BR+'NS_B_Rising','base','1.0')+fl('monte','User.Density','1.5')
    c+=delay('0.6')
    c+=fl('dist','User.Rate','3.0')+')\n'
    out['portal']=make('BP_VFXC_PortalOpen',[],V+[('CouleurBrume','LinearColor')],c,{'Couleur':{'r':0.6,'g':0.4,'b':1.0,'a':1},'CouleurBrume':{'r':0.5,'g':0.45,'b':0.7,'a':0.12},'Echelle':1.0},{})
    # 3. Coup d'epee enflamme : l'acteur tourne 0,3 s, une trainee suit la lame
    c=HEAD
    c+=sp('slash',FX+'NS_T_Slash_Flux','(+ base '+mv('0.0','0.0','110.0')+')','1.3')
    c+='  (Niagara|SetNiagaraVariable(LinearColor) :self (Variables|Default|GetTrainee) :InVariableName "User.Color" :InValue c)\n'
    c+='  (Niagara|SetNiagaraVariable(Float) :self (Variables|Default|GetTrainee) :InVariableName "User.Width" :InValue (* ech 55.0))\n'
    c+=delay('0.12')
    for i,(x,y) in enumerate([('130.0','-60.0'),('150.0','20.0'),('110.0','90.0')]):
        c+=sp('feu%d'%i,PK+'NS_T_Fire','(+ base '+mv(x,y,'90.0')+')','0.7',None)
    c+=sp('etin',FX+'NS_T_Sparks_Flux_v2','(+ base '+mv('140.0','0.0','110.0')+')','0.9')
    c+=sp('flash',BR+'NS_B_Flash','(+ base '+mv('140.0','0.0','110.0')+')','0.8')+fl('flash','User.LightIntensity','60.0')
    c+=delay('0.2')
    c+='  (Components|Activation|Deactivate :self (Variables|Default|GetRotation))\n'
    c+='  (Components|Activation|Deactivate :self (Variables|Default|GetTrainee))\n'
    c+=delay('0.8')
    for i in range(3): c+=off('feu%d'%i)
    c+='  (Actor|SetLifeSpan :InLifespan 1.5))\n'
    comps=[('Trainee','/Script/Niagara.NiagaraComponent'),('Rotation','/Script/Engine.RotatingMovementComponent')]
    props={'Trainee':{'Asset':sr(BR+'NS_B_Trail'),'RelativeLocation':{'x':150.0,'y':0.0,'z':110.0}},'Rotation':{'RotationRate':{'pitch':0.0,'yaw':-600.0,'roll':0.0}}}
    out['slash']=make('BP_VFXC_FireSlash',comps,V,c,{'Couleur':{'r':1.6,'g':0.5,'b':0.1,'a':1},'Echelle':1.0},props)
    # 4. Meteorite : chute en diagonale avec trainee, puis explosion
    c=HEAD
    c+='  (Niagara|SetNiagaraVariable(LinearColor) :self (Variables|Default|GetBoule) :InVariableName "User.Color" :InValue c)\n'
    c+='  (Niagara|SetNiagaraVariable(Float) :self (Variables|Default|GetBoule) :InVariableName "User.Scale" :InValue (* ech 1.6))\n'
    c+='  (Niagara|SetNiagaraVariable(LinearColor) :self (Variables|Default|GetTrainee) :InVariableName "User.Color" :InValue c)\n'
    c+='  (Niagara|SetNiagaraVariable(Float) :self (Variables|Default|GetTrainee) :InVariableName "User.Width" :InValue (* ech 70.0))\n'
    c+=delay('(Variables|Default|GetDureeChute)')
    c+='  (Components|Movement|StopMovementImmediately :self (Variables|Default|GetMouvement))\n'
    c+='  (Components|Activation|Deactivate :self (Variables|Default|GetBoule))\n'
    c+='  (Rendering|SetVisibility :self (Variables|Default|GetBoule) :bNewVisibility false)\n'
    c+='  (Components|Activation|Deactivate :self (Variables|Default|GetTrainee))\n'
    c+='  (bind sol (Transformation|GetActorLocation))\n'
    c+=sp('flash',BR+'NS_B_Flash','sol','1.6')+fl('flash','User.LightIntensity','250.0')
    c+=sp('expl',FX+'NS_T_Explosion_Flux','sol','1.4')
    c+=sp('onde',FX+'NS_T_Shockwave_Flux','sol','1.5')
    c+=sp('deb',BR+'NS_B_Debris_Mesh','sol','1.2',None)+fl('deb','User.Force','650.0')
    c+=sp('etin',FX+'NS_T_Sparks_Flux_v2','sol','1.3')
    c+=sp('marque',BR+'NS_B_GroundMark_v2','sol','1.4',None)
    c+=delay('0.4')
    c+=sp('fumee',BR+'NS_T_Mist_v2_SansPrechauffage','sol','0.9','(Variables|Default|GetCouleurFumee)')+fl('fumee','User.Radius','260.0')+fl('fumee','User.Density','0.8')+fl('fumee','User.LifeTime','3.5')
    c+=delay('2.0')
    c+=off('fumee')
    c+='  (Actor|SetLifeSpan :InLifespan 4.0))\n'
    comps=[('Boule','/Script/Niagara.NiagaraComponent'),('Trainee','/Script/Niagara.NiagaraComponent'),('Mouvement','/Script/Engine.ProjectileMovementComponent')]
    props={'Boule':{'Asset':sr(FX+'NS_T_Projectile_Flux')},'Trainee':{'Asset':sr(BR+'NS_B_Trail')},
           'Mouvement':{'InitialSpeed':1300.0,'MaxSpeed':1300.0,'ProjectileGravityScale':0.0,'Velocity':{'x':0.7071,'y':0.0,'z':-0.7071}}}
    out['meteor']=make('BP_VFXC_Meteor',comps,V+[('DureeChute','float'),('CouleurFumee','LinearColor')],c,{'Couleur':{'r':1.6,'g':0.55,'b':0.12,'a':1},'CouleurFumee':{'r':0.25,'g':0.2,'b':0.17,'a':0.25},'DureeChute':0.75,'Echelle':1.0},props)
    return out
