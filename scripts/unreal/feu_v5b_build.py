# Script execute_tool_script : feu v5B = une seule flamme, pointe entiere (scripts/feu_fluide_v5.py, essai 7).
# Copie de NS_T_Fire_v4B (laissee intacte) : Flamme1 et Flamme2 retirees ; Flamme0 rejoue T_Fire_v5B_8x8
# (atlas 8 x 8 de cellules 128 x 256, donc sprite 1:2), centree ; braises et fumee de la v4B gardees.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
S='NiagaraToolsets.NiagaraToolset_System.'
TX='editor_toolset.toolsets.texture.TextureTools.'
MI='editor_toolset.toolsets.material_instance.MaterialInstanceTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
X='/Script/NiagaraEditor.NiagaraExt_StackInputData_'
T='/Game/VFXCreator/Templates/Pack/NS_T_Fire_v5B'
SRC='/Game/VFXCreator/Templates/Pack/NS_T_Fire_v4B'
TEX='/Game/VFXCreator/Textures/Nuit/T_Fire_v5B_8x8'
MAT='/Game/VFXCreator/Materials/Nuit/MI_Fire_v5B_Additif'
PNG='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/textures/nuit/T_Fire_v5B_8x8.png'
SP,UP='ParticleSpawnScript','ParticleUpdateScript'
W='130.0'   # largeur du sprite (cm) ; hauteur = 2 x W
def call(n, k):
    r=execute_tool(n, json.dumps(k))
    r=json.loads(json.dumps(r, default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ref(e,sc='',m='',st=None,ri=-1): return {'system':sr(T),'emitterName':e,'scriptName':sc,'moduleName':m,'rendererIndex':ri,'inputNameStack':st or []}
def ems(): return [x['emitterName'] for x in call(S+'GetSystemSummary', {'system':sr(T)})['emitters']]
def mods(e):
    t=call(S+'GetEmitterTopology', {'emitterRef':ref(e)})
    return {k:[m['moduleName'] for m in v.get('modules',[])] for k,v in t.items() if isinstance(v,dict) and 'modules' in v}
def hl(e,sc,m,i,x): call(S+'SetStackInputData', {'stackInputRef':ref(e,sc,m,[i]),'inputData':{'struct':{'refPath':X+'HlslExpression'},'value':{'hlslExpression':x}}})
def comp():
    for i in range(10):
        cs=call(S+'GetSystemCompileState', {'system':sr(T)})
        if not cs['bIsCompiling'] and not cs['bIsStale']: break
    return {'err':cs['bHasErrors'],'msg':[x['errorSummary'][:400] for x in cs['scripts'] if x['errorSummary']][:3]}
def run():
    out={}
    if not call(A+'exists', {'path':TEX}):
        call(TX+'import_file', {'folder_path':'/Game/VFXCreator/Textures/Nuit','asset_name':'T_Fire_v5B_8x8','source_file':PNG})
    call(O+'set_properties', {'instance':sr(TEX),'values':json.dumps({'SRGB':False,'NeverStream':True,'LODGroup':'TEXTUREGROUP_Effects','AddressX':'TA_Clamp','AddressY':'TA_Clamp'})})
    if not call(A+'exists', {'path':MAT}):
        call(MI+'create', {'folder_path':'/Game/VFXCreator/Materials/Nuit','asset_name':'MI_Fire_v5B_Additif','parent':sr('/Game/VFXCreator/Materials/M_VFXC_FlipbookAdditif')})
    call(MI+'set_texture_parameter', {'instance':sr(MAT),'name':'Texture','value':sr(TEX)})
    call(A+'save_assets', {'asset_paths':[TEX,MAT]})
    if not call(A+'exists', {'path':T}): call(A+'duplicate', {'path':SRC,'new_path':T})
    for e in ('Flamme1','Flamme2'):
        if e in ems(): call(S+'RemoveEmitter', {'emitterToRemove':ref(e)})
    e='Flamme0'
    out['mods']=mods(e)
    hl(e,SP,'InitializeParticle','Uniform Sprite Size Min','%s * User.Scale'%W)
    hl(e,SP,'InitializeParticle','Uniform Sprite Size Max','%s * User.Scale'%W)
    hl(e,SP,'InitializeParticle','Color','float4(1.8, 1.8, 1.8, 1.0)')
    hl(e,UP,'ScaleSpriteSize','Scale Factor','float2(1.0, 2.0)')
    call(S+'SetRendererData', {'renderer':ref(e,ri=0),'rendererData':{'propertyValues':json.dumps({'Material':sr(MAT),'SubImageSize':{'x':8,'y':8},'PivotInUVSpace':{'x':0.5,'y':0.96}})}})
    out['c']=comp()
    out['ems']=ems()
    return out
