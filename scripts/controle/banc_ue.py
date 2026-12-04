# Script execute DANS Unreal (execute_tool_script). Ne pas lancer avec python.
# Le pilote (controle.py) remplace la ligne « P = {} » par les parametres de l'appel.
# Modes :
#   prep   : fige le temps du monde (maxUndilatedFrameTime), monte le studio (6 plans
#            tagues VFXC_Banc) s'il manque, pose le fond ; renvoie les valeurs d'origine.
#   fond   : change seulement le materiau du studio (Dark / Light).
#   frames : pour chaque instant t, recree l'effet a l'age t (warmupTime de l'asset)
#            et capture chaque vue ; renvoie les images en base64 (aucun fichier).
#            Sans instant (times vide) : capture le fond seul.
#   fin    : retire l'effet, remet warmupTime/warmupTickDelta et maxUndilatedFrameTime.
import json
P = {}
SC = 'editor_toolset.toolsets.scene.SceneTools.'
O = 'editor_toolset.toolsets.object.ObjectTools.'
AT = 'editor_toolset.toolsets.actor.ActorTools.'
CAP = 'EditorToolset.EditorAppToolset.CaptureViewport'
TAG = 'VFXC_Banc'
NOM_NS = 'VFXC_Controle_NS'


def call(n, k):
    r = execute_tool(n, json.dumps(k))
    r = json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r, dict) else r


def props(obj, noms):
    v = call(O + 'get_properties', {'instance': obj, 'properties': noms})
    return json.loads(v) if isinstance(v, str) else v


def setp(obj, valeurs):
    call(O + 'set_properties', {'instance': obj, 'values': json.dumps(valeurs)})


def ws():
    lvl = call(SC + 'get_current_level', {})
    return {'refPath': lvl + '.' + lvl.split('/')[-1] + ':PersistentLevel.WorldSettings'}


def ns_ref():
    p = P['ns']
    return {'refPath': p + '.' + p.split('/')[-1]}


def retirer_ns():
    for a in call(SC + 'find_actors', {'name': NOM_NS, 'tag': '', 'collision_channels': []}) or []:
        call(SC + 'remove_from_scene', {'actor': a})


def plans_studio():
    return call(SC + 'find_actors', {'name': '', 'tag': TAG, 'collision_channels': []}) or []


def poser_fond(plans):
    mat = '/Game/VFXCreator/Test/Banc/MI_VFXC_BancFond_%s.MI_VFXC_BancFond_%s' % (P['fond'], P['fond'])
    for a in plans:
        for c in call(AT + 'get_components', {'actor': a}):
            if 'StaticMeshComponent' in c['refPath'].split('.')[-1]:
                setp(c, {'overrideMaterials': [mat], 'castShadow': False,
                         'bAffectDynamicIndirectLighting': False, 'bAffectDistanceFieldLighting': False})


def studio():
    # 6 plans (Plane du moteur, 100 uu) ; materiau a deux faces : le sens de la normale
    # ne compte pas. Sol 2 cm sous l'origine de l'effet.
    plans = plans_studio()
    if len(plans) == 6 and not P.get('reconstruire'):
        return plans
    for a in plans:
        call(SC + 'remove_from_scene', {'actor': a})
    C, L = P['C'], P['L']
    sol = C['z'] - 2
    poses = [((0, 0, sol), (0, 0, 0)), ((0, 0, sol + 2 * L), (0, 0, 0)),
             ((-L, 0, sol + L), (90, 0, 0)), ((L, 0, sol + L), (90, 0, 0)),
             ((0, -L, sol + L), (0, 0, 90)), ((0, L, sol + L), (0, 0, 90))]
    plans = []
    for i, (d, rot) in enumerate(poses):
        a = call(SC + 'add_to_scene_from_asset', {'asset_path': '/Engine/BasicShapes/Plane', 'name': 'VFXC_Banc_%d' % i, 'xform': {
            'location': {'x': C['x'] + d[0], 'y': C['y'] + d[1], 'z': d[2]},
            'rotation': {'pitch': rot[0], 'yaw': rot[1], 'roll': rot[2]},
            'scale': {'x': 2 * L / 100.0, 'y': 2 * L / 100.0, 'z': 1}}})
        call(AT + 'add_tag', {'actor': a, 'tag': TAG})
        plans.append(a)
    return plans


def capturer(v):
    return call(CAP, {'captureTransform': {'location': v[0], 'rotation': v[1]},
                      'annotations': {'gridSpacing': 0, 'gridExtent': 0, 'gridHeight': 0, 'maxLabelDistance': 0,
                                      'classFilter': {'refPath': '/Script/Engine.Actor'}, 'maxLabels': 0},
                      'bShowUI': False})


def run():
    m = P['mode']
    if m == 'prep':
        w = ws()
        avant = props(w, ['maxUndilatedFrameTime'])
        avant_ns = props(ns_ref(), ['warmupTime', 'warmupTickDelta'])
        retirer_ns()
        setp(w, {'maxUndilatedFrameTime': 0.0005})
        plans = studio()
        poser_fond(plans)
        return {'plans': len(plans), 'monde': avant, 'ns': avant_ns, 'niveau': call(SC + 'get_current_level', {})}
    if m == 'fond':
        poser_fond(plans_studio())
        return {'ok': True}
    if m == 'frames':
        out = []
        a = None
        for t in (P['times'] or [None]):
            if t is not None:
                if a:
                    call(SC + 'remove_from_scene', {'actor': a})
                setp(ns_ref(), {'warmupTime': t, 'warmupTickDelta': P.get('tick', 1.0 / 60.0)})
                a = call(SC + 'add_to_scene_from_asset', {'asset_path': P['ns'], 'name': NOM_NS, 'xform': {'location': P['C']}})
                # la fleche et l'icone de l'acteur apparaissent dans la capture : on les cache
                for c in call(AT + 'get_components', {'actor': a}):
                    if 'Niagara' not in c['refPath'].split('.')[-1]:
                        try:
                            setp(c, {'bVisible': False})
                        except Exception:
                            pass
            imgs = {}
            fov = None
            for nom, v in P['vues'].items():
                for _ in range(P.get('amorce', 0)):
                    capturer(v)
                c = capturer(v)
                imgs[nom] = c['image']['data']
                fov = c.get('cameraFOV')
            out.append({'t': t, 'img': imgs, 'fov': fov})
        if a:
            call(SC + 'remove_from_scene', {'actor': a})
        return {'frames': out}
    if m == 'fin':
        retirer_ns()
        setp(ns_ref(), P['ns_avant'])
        setp(ws(), P['monde_avant'])
        return {'ok': True}
    return {'erreur': 'mode inconnu'}
