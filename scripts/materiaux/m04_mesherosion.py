# Matériau maître 4 (chantier B, 04/12) : M_VFXM_MeshErosion = mesh translucide à érosion (slash, tornade, onde, dôme).
# Motif qui défile (Texture_Motif, vitesse U/V), bruit d'érosion qui défile autrement (Texture_Bruit), masque fixe en UV0 (Texture_Masque),
# érosion = Erosion + (1 - Particle Color A) -> se pilote depuis Niagara par l'alpha de couleur ; fondu des bords selon l'angle de vue
# (Angle_Seuil / Angle_Douceur), fondu des bords en V (Bord_V) et en U (Bord_U) ; 2 tons bord / coeur, douceur réglable (0 = coupe cel).
# Base reprise de M_VFXC_Panner (défilement + Fresnel) et M_VFXC_Erosion (seuil), sans les modifier.
NOISE='/Game/Hack_And_Slash_FX/Textures/Noise/T_VFX_Noise_1'
WHITE='/Engine/EngineResources/WhiteSquareTexture'
HLSL = """
float2 uv=UV.xy;
float t=Temps;
float m1=TM.SampleLevel(TMSampler, uv*float2(TilU,TilV)+float2(PanU,PanV)*t, 0).r;
float m2=TB.Sample(TBSampler, uv*float2(TilU,TilV)*BTil+float2(BPanU,BPanV)*t).r;
float mk=TK.Sample(TKSampler, uv).r;
float f=lerp(1.0,m1,MotifForce)*mk;
f=f*(1.0-BruitForce)+m2*BruitForce*mk;
float er=saturate(Erosion+(1.0-PC.a));
float w=max(Douceur,0.0005);
float op=saturate((f-er)/w);
float ndv=abs(dot(normalize(N),normalize(V)));
op*=lerp(1.0,saturate((ndv-AngSeuil)/max(AngDouceur,0.001)),AngForce);
op*=saturate(min(uv.y,1.0-uv.y)/max(BordV,0.0001));
op*=saturate(min(uv.x,1.0-uv.x)/max(BordU,0.0001));
float k=saturate((f-er-SCoeur)/w+0.5);
float3 col=lerp(CB.rgb,CC.rgb,k)*PC.rgb*Em;
return float4(col,op*Opac);
"""
def run():
    m=Mat('M_VFXM_MeshErosion',{'blendMode':'BLEND_Translucent','shadingModel':'MSM_Unlit','twoSided':True,
          'bUsedWithNiagaraMeshParticles':True,'bUsedWithNiagaraSprites':True,'bUsedWithNiagaraRibbons':True})
    names=['UV','Temps','TM','TB','TK','N','V','TilU','TilV','PanU','PanV','BTil','BPanU','BPanV','MotifForce','BruitForce','Erosion','Douceur',
           'AngSeuil','AngDouceur','AngForce','BordV','BordU','SCoeur','CB','CC','Opac','Em','PC']
    cu=m.custom(HLSL,names,desc='Mesh erosion')
    tc=m.add('TextureCoordinate',-2200,-1200); m.link(tc,'',cu,'UV')
    tm=m.add('Time',-2200,-1100); m.link(tm,'',cu,'Temps')
    for nm,tex,inp,y in (('Texture_Motif',NOISE,'TM',-1000),('Texture_Bruit',NOISE,'TB',-900),('Texture_Masque',WHITE,'TK',-800)):
        e=m.add('TextureObjectParameter',-1800,y,{'parameterName':nm,'texture':ref(tex),'group':'Textures'}); m.link(e,'',cu,inp)
    nrm=m.add('VertexNormalWS',-1800,-700); m.link(nrm,'',cu,'N')
    cam=m.add('CameraVectorWS',-1800,-650); m.link(cam,'',cu,'V')
    src={'TilU':m.sp('Tuilage_U',1.0,-600,'Motif'),'TilV':m.sp('Tuilage_V',1.0,-550,'Motif'),'PanU':m.sp('Vitesse_U',-0.6,-500,'Motif'),'PanV':m.sp('Vitesse_V',0.0,-450,'Motif'),
         'MotifForce':m.sp('Motif_Force',0.6,-400,'Motif'),'BTil':m.sp('Bruit_Tuilage',1.7,-350,'Erosion'),'BPanU':m.sp('Bruit_Vitesse_U',-0.25,-300,'Erosion'),
         'BPanV':m.sp('Bruit_Vitesse_V',0.12,-250,'Erosion'),'BruitForce':m.sp('Bruit_Force',0.5,-200,'Erosion'),'Erosion':m.sp('Erosion',0.0,-150,'Erosion'),
         'Douceur':m.sp('Douceur',0.08,-100,'Erosion'),'AngSeuil':m.sp('Angle_Seuil',0.1,-50,'Bords'),'AngDouceur':m.sp('Angle_Douceur',0.35,0,'Bords'),
         'AngForce':m.sp('Angle_Force',1.0,50,'Bords'),'BordV':m.sp('Bord_V',0.15,100,'Bords'),'BordU':m.sp('Bord_U',0.05,150,'Bords'),
         'SCoeur':m.sp('Seuil_Coeur',0.2,200),'CB':m.vp('Couleur_Bord',(1.0,0.35,0.05),250),'CC':m.vp('Couleur_Coeur',(1.0,0.9,0.6),300),
         'Opac':m.sp('Opacite',1.0,350),'Em':m.sp('Emissive',2.0,400)}
    for k,e in src.items(): m.link(e,'',cu,k)
    pc=m.add('ParticleColor',-1800,600); m.link(pc,'RGBA',cu,'PC')
    rgb=m.add('ComponentMask',-400,0,{'r':True,'g':True,'b':True,'a':False}); al=m.add('ComponentMask',-400,150,{'r':False,'g':False,'b':False,'a':True})
    m.link(cu,'',rgb,''); m.link(cu,'',al,'')
    m.out(rgb,'','MP_EmissiveColor'); m.out(al,'','MP_Opacity')
    r=m.finir()
    i1=instance('MI_VFXM_MeshErosion_Test',m.P)
    i2=instance('MI_VFXM_MeshErosion_Vent',m.P,scal={'Vitesse_U':-1.2,'Tuilage_U':2.0,'Bord_V':0.3,'Emissive':1.2,'Douceur':0.2},
                vec={'Couleur_Bord':(0.55,0.75,0.85),'Couleur_Coeur':(0.95,1.0,1.0)})
    return {'compile':r,'inst':[i1,i2]}
