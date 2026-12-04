# Matériau maître 5 (chantier B, 04/12) : M_VFXM_SolidCel = mesh solide cel (roche, glace, cristal).
# Opaque masqué, unlit, éclairage simulé : N·L vers une direction réglable -> 3 paliers (ombre / milieu / lumière) aux bords réglables,
# détail de bruit qui casse les paliers, arêtes claires (contour Fresnel en palier, plus marqué côté lumière), couleur de sommets optionnelle,
# couleur de particule (teinte ; > 1 = flash d'impact ; pas de DynParam : ses défauts valent 1 hors Niagara), alpha de particule = effritement (masque de bruit).
NOISE='/Game/Hack_And_Slash_FX/Textures/Noise/T_VFX_Noise_1'
HLSL = """
float3 n=normalize(N); float3 l=normalize(L.xyz);
float ndl=dot(n,l)*0.5+0.5;
ndl+= (D-0.5)*DetailForce;
float w=max(Douceur,0.001);
float a=saturate((ndl-Seuil1)/w+0.5);
float b=saturate((ndl-Seuil2)/w+0.5);
float3 col=lerp(C0.rgb,C1.rgb,a); col=lerp(col,C2.rgb,b);
float rim=pow(1.0-saturate(abs(dot(n,normalize(V)))),AretePow);
float rimb=saturate((rim-0.5)/w+0.5)*AreteForce*(0.35+0.65*a);
col=lerp(col,CA.rgb,saturate(rimb+saturate(n.z)*Dessus*b));
col*=lerp(float3(1,1,1),VC.rgb,UseVC);
col*=PC.rgb;
float m=D*0.98+0.34-(1.0-PC.a)*1.02;
return float4(col*Em,m);
"""
def run():
    m=Mat('M_VFXM_SolidCel',{'blendMode':'BLEND_Masked','shadingModel':'MSM_Unlit','twoSided':False,
                              'bUsedWithNiagaraMeshParticles':True,'bUsedWithNiagaraSprites':False})
    names=['N','V','L','C0','C1','C2','CA','Seuil1','Seuil2','Douceur','DetailForce','AretePow','AreteForce','Dessus','UseVC','D','VC','PC','Em']
    cu=m.custom(HLSL,names,desc='Solide cel')
    nrm=m.add('VertexNormalWS',-1800,-900); m.link(nrm,'',cu,'N')
    cam=m.add('CameraVectorWS',-1800,-800); m.link(cam,'',cu,'V')
    src={'L':m.vp('Lumiere_Direction',(-0.25,-0.8,0.55),-700,'Lumiere'),
         'C0':m.vp('Couleur_Ombre',(0.035,0.028,0.026),-600),
         'C1':m.vp('Couleur_Milieu',(0.16,0.12,0.09),-500),
         'C2':m.vp('Couleur_Lumiere',(0.34,0.26,0.19),-400),
         'CA':m.vp('Couleur_Arete',(0.62,0.5,0.36),-300),
         'Seuil1':m.sp('Seuil_Ombre',0.42,-200),'Seuil2':m.sp('Seuil_Lumiere',0.68,-100),'Douceur':m.sp('Douceur_Paliers',0.03,0),
         'DetailForce':m.sp('Detail_Force',0.22,100),'AretePow':m.sp('Arete_Largeur',3.0,200),'AreteForce':m.sp('Arete_Force',0.8,300),
         'Dessus':m.sp('Dessus_Clair',0.15,400),'UseVC':m.sp('Utiliser_CouleurSommets',0.0,500),'Em':m.sp('Emissive',1.0,600)}
    for k,e in src.items():
        m.link(e,'',cu,k)
    tc=m.add('TextureCoordinate',-2200,800); til=m.sp('Detail_Tuilage',2.0,800)
    mul=m.add('Multiply',-2000,800); m.link(tc,'',mul,'A'); m.link(til,'',mul,'B')
    tx=m.add('TextureSampleParameter2D',-1800,900,{'parameterName':'Detail','texture':ref(NOISE),'samplerType':'SAMPLERTYPE_LinearColor','group':'Textures'})
    m.link(mul,'',tx,'UVs'); m.link(tx,'R',cu,'D')
    vc=m.add('VertexColor',-1800,1000); m.link(vc,'',cu,'VC')
    pc=m.add('ParticleColor',-1800,1100); m.link(pc,'RGBA',cu,'PC')
    rgb=m.add('ComponentMask',-400,0,{'r':True,'g':True,'b':True,'a':False}); al=m.add('ComponentMask',-400,150,{'r':False,'g':False,'b':False,'a':True})
    m.link(cu,'',rgb,''); m.link(cu,'',al,'')
    m.out(rgb,'','MP_EmissiveColor'); m.out(al,'','MP_OpacityMask')
    return {'compile':m.finir()}
