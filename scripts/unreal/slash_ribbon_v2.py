# Script execute_tool_script (04/12, ruban v2) :
# 1. Custom_0 de M_VFXC_SlashRibbon <- slash_ribbon_nodeC.txt (G.ss(0.10, 0.30, urel)).
# 3. Custom_0 de M_VFXC_SlashRibbonGlow <- slash_ribbon_glow.txt (glow limité au corps s < VB) ; GlowIntensity 0,25.
# 2. MI_SlashRibbon_Main VScale 0,75 Thr 0,24 ; MI_SlashRibbon_Back VScale 0,8 Thr 0,24.
# Compilation et enregistrement de chaque asset.
import json
A='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
MT='editor_toolset.toolsets.material.MaterialTools.'
MI='editor_toolset.toolsets.material_instance.MaterialInstanceTools.'
F='/Game/VFXCreator/Test/Slash_Unique/'
SV='C:/Users/pbdan/Claude_Files/Claude_Projects/Niagara VFX Creator/VFX_Lab/Saved/'
MIV={'MI_SlashRibbon_Main':{'VScale':0.75,'Thr':0.24},'MI_SlashRibbon_Back':{'VScale':0.8,'Thr':0.24}}
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str)); return r.get('returnValue') if isinstance(r,dict) else r
def sr(p): return {'refPath':p+'.'+p.split('/')[-1]}
def ex(m,n): return {'refPath':F+m+'.'+m+':MaterialExpression'+n}
def code(f):
    c=call(A+'read_file',{'file_path':SV+f})
    return (c.get('content') or c.get('text')) if isinstance(c,dict) else c
def run():
    o={}
    for m,f,chk in (('M_VFXC_SlashRibbon','slash_ribbon_nodeC.txt','G.ss(0.10, 0.30, urel)'),('M_VFXC_SlashRibbonGlow','slash_ribbon_glow.txt','s < VB')):
        c=code(f); assert chk in c
        call(O+'set_properties',{'instance':ex(m,'Custom_0'),'values':json.dumps({'code':c})})
        if m=='M_VFXC_SlashRibbonGlow':
            ins=json.loads(call(O+'get_properties',{'instance':ex(m,'Custom_0'),'properties':['inputs']}))['inputs']
            o['glow_inputs']=[i['inputName'] for i in ins]
            for k in range(40):
                try:
                    p=json.loads(call(O+'get_properties',{'instance':ex(m,'ScalarParameter_%d'%k),'properties':['ParameterName','DefaultValue']}))
                except Exception: continue
                if p.get('ParameterName')=='GlowIntensity':
                    call(O+'set_properties',{'instance':ex(m,'ScalarParameter_%d'%k),'values':json.dumps({'DefaultValue':0.25})}); o['gi']='ScalarParameter_%d'%k
        try:
            call(MT+'recompile',{'material_or_function':sr(F+m)}); o[m]='ok'
            call(A+'save_assets',{'asset_paths':[F+m]})
        except Exception as x: o[m]=str(x)[:1200]
    for mi,v in MIV.items():
        for n,x in v.items(): call(MI+'set_scalar_parameter',{'instance':sr(F+mi),'name':n,'value':x})
        call(A+'save_assets',{'asset_paths':[F+mi]})
    return o
