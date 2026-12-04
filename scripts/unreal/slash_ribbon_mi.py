# Script execute_tool_script (04/12, test « ruban continu ») : instances MI_SlashRibbon_Main / _Back de M_VFXC_SlashRibbon.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
MI='editor_toolset.toolsets.material_instance.MaterialInstanceTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
F='/Game/VFXCreator/Test/Slash_Unique'
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
SETS={'MI_SlashRibbon_Main':({'BodyOn':1,'Tile':0.6,'Thr':0.26,'Di':0,'TipTaper':0.05,'Spread':0.5,'VScale':1},(1,0,0)),
      'MI_SlashRibbon_Back':({'BodyOn':0,'Tile':0.45,'Thr':0.26,'Di':-0.35,'TipTaper':0.05,'Spread':0.5,'VScale':1},(0,1,0))}
def run():
    o={}
    for mi,(sc,sm) in SETS.items():
        p=F+'/'+mi
        if not call(A+'exists',{'path':p}): call(MI+'create',{'folder_path':F,'asset_name':mi,'parent':sr(F+'/M_VFXC_SlashRibbon')})
        for n,v in sc.items(): call(MI+'set_scalar_parameter',{'instance':sr(p),'name':n,'value':float(v)})
        call(MI+'set_vector_parameter',{'instance':sr(p),'name':'SimMask','value':{'r':float(sm[0]),'g':float(sm[1]),'b':float(sm[2]),'a':0.0}})
        o[mi]=call(O+'get_properties',{'instance':sr(p),'properties':['Parent','ScalarParameterValues','VectorParameterValues']})
    o['save']=call(A+'save_assets',{'asset_paths':[F+'/'+m for m in SETS]})
    return o
