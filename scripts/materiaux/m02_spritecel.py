# Matériau maître 2 (chantier B, 04/12) : M_VFXM_SpriteCel = sprite / plan / décal en paliers cel.
# Translucide unlit, sprites + meshes + rubans. Champ f = Texture.R x Texture.A (texture N&B ou atlas de la bibliothèque, R = niveaux, A = alpha),
# érodé par l'alpha de particule (Particle Color A : 1 = plein, 0 = disparu). 3 paliers (bord / milieu / cœur) + contour (bande au bord
# de la forme, couleur à part), tramage écran optionnel (points de trame à la frontière bord/milieu), douceur de bord réglable
# (0 = coupe nette cel ; plus haut = lueur douce). Couleur de particule = teinte ; Emissive > 1 pour le bloom.
TEX='/Game/VFXCreator/Textures/Nuit/T_Ring_Soft'
HLSL = """
float f=T.r*T.a;
f-= (1.0-PC.a)*1.02;
float w=max(Douceur,0.0005);
float op=saturate((f-SContour)/w)*Opacite;
float d=length(frac(SP*TrameEchelle)-0.5)*1.4142;
float tm=saturate((f-SMilieu)/max(TrameLargeur,0.001)+0.5);
float mil= TrameForce>0.5 ? (tm>d?1.0:0.0) : (f>SMilieu?1.0:0.0);
float coe= f>SCoeur?1.0:0.0;
float3 col=lerp(CB.rgb,CM.rgb,mil); col=lerp(col,CC.rgb,coe);
float ctr= (f<SContour+ContourLargeur)?1.0:0.0;
col=lerp(col,CO.rgb,ctr*ContourForce);
return float4(col*PC.rgb*Em,op);
"""
def run():
    m=Mat('M_VFXM_SpriteCel',{'blendMode':'BLEND_Translucent','shadingModel':'MSM_Unlit','twoSided':True,
          'bUsedWithNiagaraSprites':True,'bUsedWithNiagaraMeshParticles':True,'bUsedWithNiagaraRibbons':True})
    names=['T','SP','CB','CM','CC','CO','SContour','SMilieu','SCoeur','ContourLargeur','ContourForce','Douceur','Opacite','TrameForce','TrameEchelle','TrameLargeur','PC','Em']
    cu=m.custom(HLSL,names,desc='Sprite cel')
    tc=m.add('TextureCoordinate',-2200,-900)
    tx=m.add('TextureSampleParameter2D',-1800,-900,{'parameterName':'Texture','texture':ref(TEX),'samplerType':'SAMPLERTYPE_LinearColor','group':'Textures'})
    m.link(tc,'',tx,'UVs'); m.link(tx,'RGBA',cu,'T')
    sp=m.add('ScreenPosition',-1800,-800); m.link(sp,'',cu,'SP')
    src={'CB':m.vp('Couleur_Bord',(0.6,0.08,0.01),-700),'CM':m.vp('Couleur_Milieu',(1.0,0.38,0.04),-600),
         'CC':m.vp('Couleur_Coeur',(1.0,0.85,0.45),-500),'CO':m.vp('Couleur_Contour',(0.05,0.01,0.0),-400),
         'SContour':m.sp('Seuil_Contour',0.08,-300),'SMilieu':m.sp('Seuil_Milieu',0.35,-200),'SCoeur':m.sp('Seuil_Coeur',0.7,-100),
         'ContourLargeur':m.sp('Contour_Largeur',0.05,0),'ContourForce':m.sp('Contour_Force',0.0,100),'Douceur':m.sp('Douceur_Bord',0.01,200),
         'Opacite':m.sp('Opacite',1.0,300),'TrameForce':m.sp('Trame_Active',0.0,400,'Trame'),'TrameEchelle':m.sp('Trame_Echelle',90.0,500,'Trame'),
         'TrameLargeur':m.sp('Trame_Largeur',0.25,600,'Trame'),'Em':m.sp('Emissive',1.0,700)}
    for k,e in src.items(): m.link(e,'',cu,k)
    pc=m.add('ParticleColor',-1800,900); m.link(pc,'RGBA',cu,'PC')
    rgb=m.add('ComponentMask',-400,0,{'r':True,'g':True,'b':True,'a':False}); al=m.add('ComponentMask',-400,150,{'r':False,'g':False,'b':False,'a':True})
    m.link(cu,'',rgb,''); m.link(cu,'',al,'')
    m.out(rgb,'','MP_EmissiveColor'); m.out(al,'','MP_Opacity')
    r=m.finir()
    M=m.P
    i1=instance('MI_VFXM_SpriteCel_Lueur_Test',M,scal={'Douceur_Bord':0.6,'Seuil_Contour':0.02,'Seuil_Milieu':0.3,'Seuil_Coeur':0.65,'Emissive':2.0},tex={'Texture':'/Game/Hack_And_Slash_FX/Textures/Glow/T_VFX_Glow_1'})
    i2=instance('MI_VFXM_SpriteCel_Fissure',M,scal={'Contour_Force':1.0,'Contour_Largeur':0.08,'Seuil_Contour':0.1,'Seuil_Milieu':0.3,'Seuil_Coeur':0.6,'Emissive':3.0},
                tex={'Texture':'/Game/VFXCreator/Textures/Terre/T_VFX_GroundCrack_Radial'})
    i3=instance('MI_VFXM_SpriteCel_Trame',M,scal={'Trame_Active':1.0,'Contour_Force':1.0,'Emissive':1.5},
                vec={'Couleur_Bord':(0.05,0.15,0.5),'Couleur_Milieu':(0.2,0.6,1.0),'Couleur_Coeur':(0.85,0.97,1.0),'Couleur_Contour':(0.0,0.02,0.08)})
    return {'compile':r,'inst':[i1,i2,i3]}
