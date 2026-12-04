# Matériau maître 3 (chantier B, 04/12) : M_VFXM_Flipbook = flipbook (atlas Colonnes x Lignes) avec fondu entre images,
# translucide OU additif dans le même maître (blend AlphaComposite : Additif 0 = translucide, 1 = additif, entre les deux possible).
# Lecture indépendante du renderer (sprites ET meshes) : Mode_Temps 0 = âge de la particule (une lecture par vie), 1 = temps du monde x Images_Par_Seconde.
# Couleur : Mode_NB 0 = couleurs de l'atlas x teinte ; 1 = atlas N&B (R) recoloré par Couleur_Bas/Haut. Alpha : canal A (ou R si Alpha_Depuis_R = 1).
# Fin de vie : Erosion_Active 0 = alpha x Particle Color A ; 1 = érosion par seuil.
HLSL = """
float nb=max(Col*Lig,1.0);
float fr = Mode>0.5 ? Temps*Fps : RelT*(nb-0.001);
fr+=Debut;
fr = Boucle>0.5 ? fmod(max(fr,0.0),nb) : clamp(fr,0.0,nb-1.0);
float f0=floor(fr); float f1= Boucle>0.5 ? fmod(f0+1.0,nb) : min(f0+1.0,nb-1.0);
float2 cell=float2(1.0/Col,1.0/Lig);
float2 o0=float2(fmod(f0,Col),floor(f0/Col))*cell;
float2 o1=float2(fmod(f1,Col),floor(f1/Col))*cell;
float4 a=T.Sample(TSampler,o0+UV.xy*cell);
float4 b=T.Sample(TSampler,o1+UV.xy*cell);
float4 t=lerp(a,b, Fondu>0.5 ? frac(fr) : 0.0);
float al=lerp(t.a,t.r,AlphaR);
float3 col=lerp(t.rgb,lerp(C1.rgb,C2.rgb,t.r),ModeNB)*PC.rgb*Em;
float e=saturate(Erosion+(1.0-PC.a));
float op=lerp(al*PC.a, saturate((al-e)/max(Douceur,0.001)), ErosionOn)*Opac;
return float4(col*op, op*(1.0-Additif));
"""
def run():
    m,r=maitre('M_VFXM_Flipbook',{'blendMode':'BLEND_AlphaComposite','shadingModel':'MSM_Unlit','twoSided':True,
        'bUsedWithNiagaraSprites':True,'bUsedWithNiagaraMeshParticles':True,'bUsedWithNiagaraRibbons':True},HLSL,[
        ('UV','n',('TextureCoordinate',),''),('Temps','n',('Time',),''),('RelT','n',('ParticleRelativeTime',),''),
        ('T','t',('Atlas','/Game/VFXCreator/Textures/Bibliotheque/Fire/T_FireStylized_A_8x8'),'Atlas'),
        ('Col','s',('Colonnes',8.0),'Atlas'),('Lig','s',('Lignes',8.0),'Atlas'),('Mode','s',('Mode_Temps',0.0),'Atlas'),
        ('Fps','s',('Images_Par_Seconde',24.0),'Atlas'),('Debut','s',('Image_Debut',0.0),'Atlas'),('Boucle','s',('Boucle',0.0),'Atlas'),
        ('Fondu','s',('Fondu_Images',1.0),'Atlas'),('AlphaR','s',('Alpha_Depuis_R',0.0),'Atlas'),
        ('ModeNB','s',('Mode_NB',0.0),'Couleurs'),('C1','v',('Couleur_Bas',(0.6,0.08,0.01)),'Couleurs'),('C2','v',('Couleur_Haut',(1.0,0.85,0.4)),'Couleurs'),
        ('Erosion','s',('Erosion',0.0),'Fin'),('Douceur','s',('Douceur',0.1),'Fin'),('ErosionOn','s',('Erosion_Active',0.0),'Fin'),
        ('Additif','s',('Additif',0.0),'Reglages'),('Opac','s',('Opacite',1.0),'Reglages'),('Em','s',('Emissive',1.0),'Reglages'),
        ('PC','pc',None,'')],desc='Flipbook')
    i1=instance('MI_VFXM_Flipbook_Test',m.P,scal={'Mode_Temps':1.0,'Boucle':1.0,'Images_Par_Seconde':20.0,'Mode_NB':1.0,'Emissive':2.0})
    i2=instance('MI_VFXM_Flipbook_Additif',m.P,scal={'Mode_Temps':1.0,'Boucle':1.0,'Images_Par_Seconde':20.0,'Additif':1.0,'Mode_NB':1.0,'Emissive':2.0})
    return {'compile':r,'inst':[i1,i2]}
