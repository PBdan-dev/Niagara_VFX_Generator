# Import des données de test VAT dans /Game/VFXCreator/Test/Materiaux/ et réglage de la texture (linéaire, Nearest, sans mips).
R='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/'
T='/Game/VFXCreator/Test/Materiaux'
def run():
    out={}
    call(A+'create_folder',{'path':T})
    if not call(A+'exists',{'path':T+'/T_VFXM_VATTest_Pos'}):
        call('editor_toolset.toolsets.texture.TextureTools.import_file',{'folder_path':T,'asset_name':'T_VFXM_VATTest_Pos','source_file':R+'textures/vat/T_VFXM_VATTest_Pos.png'})
    tx=ref(T+'/T_VFXM_VATTest_Pos')
    call(O+'set_properties',{'instance':tx,'values':json.dumps({'sRGB':False,'filter':'TF_Nearest','mipGenSettings':'TMGS_NoMipmaps','compressionSettings':'TC_VectorDisplacementmap','neverStream':True})})
    call(A+'save_assets',{'asset_paths':[T+'/T_VFXM_VATTest_Pos']})
    out['tex']=call(O+'get_properties',{'instance':tx,'properties':['sRGB','filter','mipGenSettings','compressionSettings']})
    if not call(A+'exists',{'path':T+'/SM_VFXM_VATTest_Grid'}):
        call('editor_toolset.toolsets.static_mesh.StaticMeshTools.import_file',{'folder_path':T,'asset_name':'SM_VFXM_VATTest_Grid','source_file':R+'meshes/SM_VFXM_VATTest_Grid.obj','import_materials':False,'import_textures':False,'combine_meshes':True})
    call(A+'save_assets',{'asset_paths':[T+'/SM_VFXM_VATTest_Grid']})
    out['verts']=call('editor_toolset.toolsets.static_mesh.StaticMeshTools.get_vertex_count',{'mesh':ref(T+'/SM_VFXM_VATTest_Grid'),'lod_index':0})
    return out
