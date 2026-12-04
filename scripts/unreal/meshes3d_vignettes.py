import json
# Bibliotheque Meshes3D (04/12), LECTURE SEULE : vignette (thumbnail) de chaque static mesh de pack -> VFX_Lab/Saved/m3d/<chemin>.txt
# Remplacer PREFIXES par le lot voulu (dossiers de pack).
A='editor_toolset.toolsets.asset.AssetTools.'
PREFIXES=['/Game/AdvancedMagicFX1']
EXCL=['DemoRoom','EpicContent','LevelPrototyping','MeleeWeaponAura','SwordTrailVFX','/Vefects/Easy_Shockwaves_VFX/Demo','/VFXCreator/',
      'Template_Floor','ReferenceMan','ThrowingAxe','SM_Rifle','SM_Sniper','SM_RocketLauncher','sA_PickupSet_1','/Developers/']
OUT='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/m3d/'
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def run():
    m=call(A+'find_assets',{'folder_path':'/Game','name':'','asset_type':{'refPath':'/Script/Engine.StaticMesh'},'recursive':True})
    m=[x for x in m if any(x.startswith(p) for p in PREFIXES) and not any(e in x for e in EXCL)]
    ok=0; err=[]
    for p in m:
        try:
            im=call('EditorToolset.EditorAppToolset.CaptureAssetImage',{'assetPath':p})
            call(A+'write_file',{'file_path':OUT+p[6:].replace('/','__')+'.txt','content':im['data']}); ok+=1
        except Exception as ex: err.append(p+' '+str(ex)[:80])
    return {'ok':ok,'err':err}
