import json, re
# Bibliotheque Meshes3D (04/12), LECTURE SEULE : triangles, bornes et slots des static meshes des packs (hors decors de demo).
A='editor_toolset.toolsets.asset.AssetTools.'
SM='editor_toolset.toolsets.static_mesh.StaticMeshTools.'
EXCL=['DemoRoom','EpicContent','LevelPrototyping','MeleeWeaponAura','SwordTrailVFX','/Vefects/Easy_Shockwaves_VFX/Demo','/VFXCreator/',
      'Template_Floor','ReferenceMan','ThrowingAxe','SM_Rifle','SM_Sniper','SM_RocketLauncher','sA_PickupSet_1','/Developers/']
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def run():
    m=call(A+'find_assets',{'folder_path':'/Game','name':'','asset_type':{'refPath':'/Script/Engine.StaticMesh'},'recursive':True})
    m=[x for x in m if x.startswith('/Game/') and not any(e in x for e in EXCL)]
    out=[]
    for p in sorted(m):
        r={'refPath':p+'.'+p.split('/')[-1]}
        try:
            t=call(SM+'get_triangle_count',{'mesh':r}); b=call(SM+'get_bounds',{'mesh':r}); s=call(SM+'get_material_slots',{'mesh':r})
            sz=[round(b['max'][k]-b['min'][k],1) for k in 'xyz']; c=[round((b['max'][k]+b['min'][k])/2,1) for k in 'xyz']
            out.append('%s|%d|%s|%s|%d'%(p,t,sz,c,len(s)))
        except Exception as ex:
            out.append('%s|ERR %s'%(p,str(ex)[:60]))
    return {'n':len(out),'rows':'\n'.join(out)}
