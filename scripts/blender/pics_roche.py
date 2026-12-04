# Pics de roche stylises (exercice 03) - Blender 5.1 en ligne de commande :
#   blender.exe -b -P pics_roche.py -- <dossier_sortie>
# Produit SM_VFX_Spike_Rock_Angular_A/B/C.fbx (+ _A_Frag.fbx) et des rendus de controle.
# Unites : 1 unite Blender = 1 m (export FBX -> 100 cm dans Unreal). Pivot a la base (z=0).
import bpy, bmesh, math, random, sys, os
from mathutils import Vector, Matrix

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = argv[0] if argv else os.path.join(os.path.dirname(__file__), 'out')
os.makedirs(OUT, exist_ok=True)

VARIANTES = {
    # nom: (graine, cotes, hauteur m, rayon base m, coude m, torsion deg, nb cassures)
    'A': (11, 6, 2.0, 0.32, 0.18, 14, 3),
    'B': (23, 5, 1.8, 0.36, 0.12, -10, 2),
    'C': (41, 7, 2.3, 0.28, 0.26, 20, 2),
}
NIVEAUX = [0.0, 0.10, 0.32, 0.55, 0.76, 0.90]   # etages (fraction de hauteur)
ENFOUI = 0.12                          # la base descend sous le sol (cache la jonction)


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def axe(t, H, coude, rng_dir):
    # centre de l'etage : coude progressif (courbe en t^1.6), dans une direction fixe
    d = coude * (t ** 1.6)
    return Vector((rng_dir.x * d, rng_dir.y * d, t * H))


def construire_pic(nom, graine, cotes, H, R, coude, torsion, cassures, biseau=True):
    rng = random.Random(graine)
    a0 = rng.uniform(0, 2 * math.pi)
    rdir = Vector((math.cos(a0), math.sin(a0), 0))
    bm = bmesh.new()
    # angles irreguliers partages par tous les etages (faces qui restent des plans)
    angles = sorted(2 * math.pi * (i + rng.uniform(-0.28, 0.28)) / cotes for i in range(cotes))
    rayons = [rng.uniform(0.80, 1.15) for _ in range(cotes)]
    anneaux = []
    for k, t in enumerate(NIVEAUX):
        c = axe(t, H, coude, rdir)
        z = c.z if k else -ENFOUI
        r = R * (1 - t) ** 0.95 * (1.22 if k == 0 else 1.0)
        tw = math.radians(torsion) * t
        ring = []
        for i, a in enumerate(angles):
            rr = r * rayons[i] * rng.uniform(0.84, 1.14)
            aa = a + tw + rng.uniform(-0.05, 0.05)
            ring.append(bm.verts.new((c.x + rr * math.cos(aa), c.y + rr * math.sin(aa), z)))
        anneaux.append(ring)
    # pointe decentree
    pc = axe(1.0, H, coude, rdir) + Vector((rng.uniform(-0.04, 0.04), rng.uniform(-0.04, 0.04), 0))
    pointe = bm.verts.new(pc)
    n = cotes
    for k in range(len(anneaux) - 1):
        a, b = anneaux[k], anneaux[k + 1]
        for i in range(n):
            bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    top = anneaux[-1]
    for i in range(n):
        bm.faces.new((top[i], top[(i + 1) % n], pointe))
    bm.faces.new(list(reversed(anneaux[0])))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    # quads non plans -> triangles, pour des facettes franches
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) == 4])
    # cassures : eclats taillés sur le flanc (plan presque vertical qui rase un cote), la pointe reste
    for _ in range(cassures):
        t0 = rng.uniform(0.35, 0.8)
        p = axe(t0, H, coude, rdir)
        ang = rng.uniform(0, 2 * math.pi)
        tilt = math.radians(rng.uniform(62, 78))
        nrm = Vector((math.cos(ang) * math.sin(tilt), math.sin(ang) * math.sin(tilt), math.cos(tilt)))
        r_loc = R * (1 - t0) ** 0.95
        co = p + Vector((math.cos(ang), math.sin(ang), 0)) * (r_loc * rng.uniform(0.55, 0.75))
        geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
        res = bmesh.ops.bisect_plane(bm, geom=geom, plane_co=co, plane_no=nrm, clear_outer=True)
        cut = [e for e in res['geom_cut'] if isinstance(e, bmesh.types.BMEdge)]
        if cut:
            bmesh.ops.holes_fill(bm, edges=cut, sides=0)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(nom)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(nom, me)
    bpy.context.scene.collection.objects.link(ob)
    if biseau:
        mod = ob.modifiers.new('Biseau', 'BEVEL')
        mod.limit_method = 'ANGLE'
        mod.angle_limit = math.radians(20)
        mod.width = 0.022
        mod.segments = 1
        mod.harden_normals = False
        bpy.context.view_layer.objects.active = ob
        ob.select_set(True)
        bpy.ops.object.modifier_apply(modifier='Biseau')
        ob.select_set(False)
    finir(ob, H)
    return ob


def finir(ob, H):
    """Ombrage plat, UV cylindriques (U autour, V base->pointe), couleur de sommet R=aretes G=occlusion simple."""
    me = ob.data
    for p in me.polygons:
        p.use_smooth = False
    bm = bmesh.new()
    bm.from_mesh(me)
    uv = bm.loops.layers.uv.new('UVMap')
    col = bm.loops.layers.float_color.new('Col')
    # axe vertical approche : centre des sommets par tranche de hauteur
    def centre(z):
        vs = [v.co for v in bm.verts if abs(v.co.z - z) < 0.15 * H]
        if not vs:
            return Vector((0, 0, z))
        s = sum((v for v in vs), Vector())
        return s / len(vs)
    cache = {}
    for f in bm.faces:
        nz = f.normal.z
        # faces de biseau : etroites -> on les repere par leur rapport aire/perimetre
        per = sum(e.calc_length() for e in f.edges)
        etroite = per > 0 and (f.calc_area() / (per * per)) < 0.012
        us = []
        for l in f.loops:
            z = l.vert.co.z
            key = round(z, 2)
            if key not in cache:
                cache[key] = centre(z)
            c = cache[key]
            d = l.vert.co - c
            u = (math.atan2(d.y, d.x) / (2 * math.pi)) % 1.0
            us.append(u)
        if max(us) - min(us) > 0.5:
            us = [u + 1.0 if u < 0.5 else u for u in us]
        for l, u in zip(f.loops, us):
            t = max(0.0, l.vert.co.z) / H
            if abs(nz) > 0.92:   # faces de coupe / dessous : projection planaire
                l[uv].uv = (0.5 + l.vert.co.x * 0.8, 0.5 + l.vert.co.y * 0.8)
            else:
                l[uv].uv = (u, t)
            occl = min(1.0, 0.25 + 0.75 * min(1.0, t / 0.35))
            l[col] = (1.0 if etroite else 0.0, occl, 0.0, 1.0)
    bm.to_mesh(me)
    bm.free()


def fragmenter(source, nb, graine):
    """Decoupe un pic en morceaux fermes par plans aleatoires ; chaque morceau a son pivot au centre."""
    rng = random.Random(graine)
    bm0 = bmesh.new()
    bm0.from_mesh(source.data)
    morceaux = [bm0]
    while len(morceaux) < nb:
        morceaux.sort(key=lambda b: -len(b.verts))
        b = morceaux.pop(0)
        cen = sum((v.co for v in b.verts), Vector()) / len(b.verts)
        ang = rng.uniform(0, 2 * math.pi)
        nrm = Vector((math.cos(ang), math.sin(ang), rng.uniform(-1.2, 1.2))).normalized()
        moities = []
        for garde in (True, False):
            c = b.copy()
            res = bmesh.ops.bisect_plane(c, geom=c.verts[:] + c.edges[:] + c.faces[:], plane_co=cen,
                                         plane_no=nrm, clear_outer=garde, clear_inner=not garde)
            cut = [e for e in res['geom_cut'] if isinstance(e, bmesh.types.BMEdge)]
            if cut:
                bmesh.ops.holes_fill(c, edges=cut, sides=0)
            bmesh.ops.recalc_face_normals(c, faces=c.faces)
            if len(c.verts) > 3:
                moities.append(c)
        b.free()
        morceaux.extend(moities)
    obs = []
    for i, b in enumerate(morceaux):
        cen = sum((v.co for v in b.verts), Vector()) / len(b.verts)
        bmesh.ops.translate(b, verts=b.verts, vec=-cen)
        me = bpy.data.meshes.new(f'{source.name}_Frag_{i:02d}')
        b.to_mesh(me)
        b.free()
        ob = bpy.data.objects.new(me.name, me)
        ob.location = cen
        bpy.context.scene.collection.objects.link(ob)
        for p in me.polygons:
            p.use_smooth = False
        obs.append(ob)
    return obs


def exporter(objs, chemin):
    # Constate le 04/12 : l'import FBX d'Unreal (FbxFactory) donne des pics 100 fois trop petits
    # avec l'export par defaut ; on multiplie les sommets par 100 le temps de l'export (controle par get_bounds).
    bpy.ops.object.select_all(action='DESELECT')
    S = Matrix.Scale(100.0, 4)
    for o in objs:
        o.data.transform(S)
        o.location = o.location * 100.0
        o.select_set(True)
    bpy.ops.export_scene.fbx(filepath=chemin, use_selection=True, apply_unit_scale=True,
                             global_scale=1.0, apply_scale_options='FBX_SCALE_UNITS', mesh_smooth_type='FACE',
                             colors_type='LINEAR', add_leaf_bones=False, bake_anim=False,
                             axis_forward='-Y', axis_up='Z')
    Si = Matrix.Scale(0.01, 4)
    for o in objs:
        o.data.transform(Si)
        o.location = o.location * 0.01


def exporter_glb(objs, chemin):
    # glTF : metres, convertis en cm par Unreal ; garde UV et couleurs de sommet
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=chemin, use_selection=True, export_format='GLB',
                              export_vertex_color='ACTIVE', export_all_vertex_colors=True,
                              export_normals=True, export_materials='NONE', export_yup=True)


def tris(o):
    return sum(len(p.vertices) - 2 for p in o.data.polygons)


def rendu(objs, chemin):
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_WORKBENCH'
    sc.display.shading.light = 'STUDIO'
    sc.display.shading.color_type = 'SINGLE'
    sc.display.shading.single_color = (0.42, 0.36, 0.31)
    sc.display.shading.show_cavity = True
    sc.display.shading.cavity_type = 'BOTH'
    sc.render.resolution_x, sc.render.resolution_y = 1600, 700
    sc.render.film_transparent = False
    sc.world = bpy.data.worlds.new('W') if not sc.world else sc.world
    cam = bpy.data.cameras.new('Cam')
    cam.type = 'ORTHO'
    cam.ortho_scale = 2.6 * len(objs) * 0.75
    co = bpy.data.objects.new('Cam', cam)
    sc.collection.objects.link(co)
    xs = [o.location.x for o in objs]
    cx = (min(xs) + max(xs)) / 2
    co.location = (cx, -8, 2.4)
    co.rotation_euler = (math.radians(80), 0, 0)
    sc.camera = co
    sc.render.filepath = chemin
    bpy.ops.render.render(write_still=True)


def main():
    reset()
    bpy.context.scene.unit_settings.scale_length = 1.0
    rapport = []
    pics = []
    for k, (g, n, H, R, cd, tw, cs) in VARIANTES.items():
        ob = construire_pic(f'SM_VFX_Spike_Rock_Angular_{k}', g, n, H, R, cd, tw, cs)
        exporter([ob], os.path.join(OUT, ob.name + '.fbx'))
        exporter_glb([ob], os.path.join(OUT, ob.name + '.glb'))
        dims = tuple(round(d * 100) for d in ob.dimensions)
        rapport.append(f'{ob.name}: {tris(ob)} tris, {dims[0]}x{dims[1]}x{dims[2]} cm')
        pics.append(ob)
    # version fragmentee de A (sans biseau, pour garder des morceaux legers)
    brut = construire_pic('SM_VFX_Spike_Rock_Angular_A_Src', *VARIANTES['A'], biseau=False)
    frags = fragmenter(brut, 7, 101)
    for f in frags:
        finir(f, VARIANTES['A'][2])
    exporter(frags, os.path.join(OUT, 'SM_VFX_Spike_Rock_Angular_A_Frag.fbx'))
    rapport.append(f'A_Frag: {len(frags)} morceaux, ' + ', '.join(str(tris(f)) for f in frags) + ' tris')
    bpy.data.objects.remove(brut)
    # rendus de controle : pics cote a cote, puis morceaux eclates
    for f in frags:
        f.hide_render = True
    for i, o in enumerate(pics):
        o.location.x = i * 1.3
    rendu(pics, os.path.join(OUT, 'controle_pics.png'))
    for o in pics:
        o.hide_render = True
    for f in frags:
        f.hide_render = False
        f.location = f.location * 1.35 + Vector((0, 0, 0))
    rendu(frags, os.path.join(OUT, 'controle_frag.png'))
    with open(os.path.join(OUT, 'rapport.txt'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(rapport))
    print('\n'.join(rapport))


main()
