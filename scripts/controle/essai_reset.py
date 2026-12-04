"""Essai : un seul acteur ; changer warmupTime de l'asset relance-t-il l'instance ?"""
import base64, io, json, time
from mcp_ue import Unreal
from PIL import Image, ImageChops, ImageStat
ue = Unreal()
S='editor_toolset.toolsets.scene.SceneTools.'
code = r'''
import json, time
P = %s
def call(n,k):
    r=execute_tool(n,json.dumps(k)); r=json.loads(json.dumps(r,default=str))
    return r.get('returnValue') if isinstance(r,dict) else r
def cap(v):
    return call('EditorToolset.EditorAppToolset.CaptureViewport',{'captureTransform':{'location':v[0],'rotation':v[1]},'annotations':{'gridSpacing':0,'gridExtent':0,'gridHeight':0,'maxLabelDistance':0,'classFilter':{'refPath':'/Script/Engine.Actor'},'maxLabels':0},'bShowUI':False})['image']['data']
def run():
    ns={'refPath':P['ns']+'.'+P['ns'].split('/')[-1]}
    a=call('editor_toolset.toolsets.scene.SceneTools.add_to_scene_from_asset',{'asset_path':P['ns'],'name':'VFXC_Controle_NS','xform':{'location':{'x':0,'y':20000,'z':3000}}})
    c=[x for x in call('editor_toolset.toolsets.actor.ActorTools.get_components',{'actor':a}) if 'Niagara' in x['refPath'].split('.')[-1]][0]
    out=[]; t0=time.time()
    for t in P['times']:
        call('editor_toolset.toolsets.object.ObjectTools.set_properties',{'instance':ns,'values':json.dumps({'warmupTime':t,'warmupTickDelta':1/60.})})
        call('NiagaraToolsets.NiagaraToolset_Component.SetSystem',{'niagaraComponent':c,'system':ns,'bResetExistingOverrideParameters':False})
        out.append(cap(P['v']))
    call('editor_toolset.toolsets.scene.SceneTools.remove_from_scene',{'actor':a})
    return {'img':out,'dt':time.time()-t0}
'''
V=[{"x": -2500, "y": 20000, "z": 3400}, {"pitch": -5, "yaw": 0, "roll": 0}]
P={'ns':"/Game/VFXCreator/Test/Exercice_02/NS_C_IceSpell_v2",'times':[0.6,1.0,1.6,1.0],'v':V}
r=ue.script(code % json.dumps(P))
print('duree',r['dt'])
ims=[Image.open(io.BytesIO(base64.b64decode(d))).convert('RGB') for d in r['img']]
W=ims[0].size[0]//2
pl=Image.new('RGB',(W,ims[0].size[1]//2*4))
for i,im in enumerate(ims): pl.paste(im.resize((W,im.size[1]//2)),(0,i*im.size[1]//2))
pl.save('../../travail/controle/essai_reset.png')
print([round(sum(ImageStat.Stat(ImageChops.difference(ims[1],ims[3])).mean)/3,2)])
