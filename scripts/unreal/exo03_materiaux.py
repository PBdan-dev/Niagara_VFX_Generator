import json
# Exercice 03 : texture de fissures "cel" + instances des maitres (ne modifie pas les maitres).
A='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
TX='editor_toolset.toolsets.texture.TextureTools.'
MI='editor_toolset.toolsets.material_instance.MaterialInstanceTools.'
ROOT='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/'
F='/Game/VFXCreator/Test/Exercice_03'
SC='/Game/VFXCreator/Templates/0_Materiaux/M_VFXM_SpriteCel'
SO='/Game/VFXCreator/Templates/0_Materiaux/M_VFXM_SolidCel'
TEX='/Game/VFXCreator/Textures/Terre/T_VFX_GroundCrack_Radial_Cel'
ROCHE={'Detail_Tuilage':1.0,'Detail_Force':0.25,'Seuil_Ombre':0.40,'Seuil_Lumiere':0.72,'Douceur_Paliers':0.03,'Arete_Force':0.6,'Arete_Largeur':3.0,'Dessus_Clair':0.2}
INST=[
 ('MI_VFXM_SpriteCel_Fissure_Pics',SC,{'Seuil_Contour':0.08,'Seuil_Milieu':0.3,'Seuil_Coeur':0.62,'Contour_Force':0.0,'Douceur_Bord':0.02,'Opacite':0.92,'Emissive':1.0},
  {'Couleur_Bord':(0.05,0.035,0.025),'Couleur_Milieu':(0.03,0.02,0.014),'Couleur_Coeur':(0.02,0.012,0.008)},{'Texture':TEX}),
 ('MI_VFXM_SpriteCel_FissureLueur_Pics',SC,{'Seuil_Contour':0.55,'Seuil_Milieu':0.7,'Seuil_Coeur':0.85,'Contour_Force':0.0,'Douceur_Bord':0.03,'Opacite':1.0,'Emissive':4.0},
  {'Couleur_Bord':(0.9,0.22,0.02),'Couleur_Milieu':(1.0,0.45,0.06),'Couleur_Coeur':(1.0,0.8,0.35)},{'Texture':TEX}),
 ('MI_VFXM_SolidCel_Roche_Debris',SO,ROCHE,
  {'Couleur_Ombre':(0.022,0.019,0.017),'Couleur_Milieu':(0.095,0.08,0.066),'Couleur_Lumiere':(0.26,0.21,0.165),'Couleur_Arete':(0.45,0.38,0.30),'Lumiere_Direction':(0.62,-0.55,0.56)},
  {'Detail':'/Game/VFXCreator/Textures/Terre/T_VFX_RockPaint_A'}),
 ('MI_VFXM_SolidCel_Poussiere_Onde',SO,{'Detail_Force':0.35,'Seuil_Ombre':0.3,'Seuil_Lumiere':0.6,'Douceur_Paliers':0.05,'Arete_Force':0.0,'Dessus_Clair':0.0},
  {'Couleur_Ombre':(0.10,0.08,0.06),'Couleur_Milieu':(0.17,0.135,0.10),'Couleur_Lumiere':(0.24,0.19,0.14),'Couleur_Arete':(0.3,0.25,0.2)},
  {'Detail':'/Game/VFXCreator/Textures/Terre/T_VFX_RockPaint_A'}),
]
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def ref(p): return {'refPath':p+'.'+p.split('/')[-1]}
def run():
    o={}
    if not call(A+'exists',{'path':TEX}):
        call(TX+'import_file',{'folder_path':TEX.rsplit('/',1)[0],'asset_name':TEX.split('/')[-1],'source_file':ROOT+'textures/terre/T_VFX_GroundCrack_Radial_Cel.png'})
    call(O+'set_properties',{'instance':ref(TEX),'values':json.dumps({'SRGB':False,'AddressX':'TA_Clamp','AddressY':'TA_Clamp','LODGroup':'TEXTUREGROUP_Effects'})})
    call(A+'save_assets',{'asset_paths':[TEX]})
    for n,par,sc,vec,tex in INST:
        P=F+'/'+n
        try:
            if not call(A+'exists',{'path':P}): call(MI+'create',{'folder_path':F,'asset_name':n,'parent':ref(par)})
            I=ref(P)
            for k,v in sc.items(): call(MI+'set_scalar_parameter',{'instance':I,'name':k,'value':v})
            for k,v in vec.items(): call(MI+'set_vector_parameter',{'instance':I,'name':k,'value':{'r':v[0],'g':v[1],'b':v[2],'a':1.0}})
            for k,v in tex.items(): call(MI+'set_texture_parameter',{'instance':I,'name':k,'value':ref(v)})
            call(A+'save_assets',{'asset_paths':[P]}); o[n]='ok'
        except Exception as ex: o[n]='ERR '+str(ex)[:200]
    return {'o':json.dumps(o)}
