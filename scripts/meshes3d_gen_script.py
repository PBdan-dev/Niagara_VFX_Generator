"""Genere le script Unreal (execute_tool_script) de duplication des meshes de meshes3d_liste.py.
Usage : python meshes3d_gen_script.py <debut> <fin>  -> imprime le script a coller.
"""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from meshes3d_liste import SEL

a, b = int(sys.argv[1]), int(sys.argv[2])
items = [['/Game/VFXCreator/Templates/0_Meshes3D/%s/%s' % (t, n), '/Game/' + s] for t, n, s, u in SEL[a:b]]
print("""import json
# Duplication Meshes3D (04/12) : copie seule, l'original du pack n'est ni deplace ni modifie ni enregistre.
A='editor_toolset.toolsets.asset.AssetTools.'
SM='editor_toolset.toolsets.static_mesh.StaticMeshTools.'
ITEMS=%s
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def run():
    out=[]; new=[]
    for dst,src in ITEMS:
        rb=len(call(A+'get_referencers',{'asset_path':src}))
        if call(A+'exists',{'path':dst}): st='deja'
        else:
            st='ok' if call(A+'duplicate',{'path':src,'new_path':dst}) else 'ECHEC'
            new.append(dst)
        ra=len(call(A+'get_referencers',{'asset_path':src}))
        t=call(SM+'get_triangle_count',{'mesh':{'refPath':dst+'.'+dst.split('/')[-1]}}) if st!='ECHEC' else -1
        out.append('%%s|%%s|%%d|%%s|%%s'%%(dst.split('/')[-1],st,t,rb==ra,call(A+'is_dirty',{'asset_path':src})))
    sv=call(A+'save_assets',{'asset_paths':new}) if new else True
    return {'saved':sv,'rows':out}
""" % json.dumps(items))
