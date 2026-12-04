# Matériau maître 8 (chantier B, 04/12) : M_VFXM_Shield = bouclier / dôme Fresnel (meshes Dome, Sphere de 0_Meshes3D).
# Bord Fresnel (puissance, force), motif qui défile (hexagones ou bruit) surtout visible au bord, lueur d'intersection avec le décor
# (profondeur), pulsation, apparition/disparition par érosion du motif via Particle Color A. Additif par défaut (AlphaComposite).
NOISE='/Game/Hack_And_Slash_FX/Textures/Noise/T_VFX_Noise_1'
HLSL = """
float ndv=abs(dot(normalize(N),normalize(V)));
float fres=pow(1.0-ndv,FP)*FF;
float m=T.Sample(TSampler,UV.xy*float2(TilU,TilV)+float2(VitU,VitV)*Temps).r;
float inter=1.0-saturate((SD-PD)/max(IL,0.1));
float pulse=1.0+Pulse*sin(Temps*PulseFreq);
float e=1.0-PC.a;
float rev=saturate((m+0.02-e)/max(Douceur,0.001));
float op=saturate(Base + fres*(1.0+m*MF) + inter*IF)*pulse*rev*Opac;
float3 col=lerp(CB.rgb,CR.rgb,saturate(fres+inter*IF))*PC.rgb*Em;
return float4(col*op, op*(1.0-Additif));
"""
def run():
    m,r=maitre('M_VFXM_Shield',{'blendMode':'BLEND_AlphaComposite','shadingModel':'MSM_Unlit','twoSided':True,
        'bUsedWithNiagaraMeshParticles':True,'bUsedWithNiagaraSprites':False},HLSL,[
        ('UV','n',('TextureCoordinate',),''),('Temps','n',('Time',),''),('N','n',('VertexNormalWS',),''),('V','n',('CameraVectorWS',),''),
        ('SD','n',('SceneDepth',),''),('PD','n',('PixelDepth',),''),
        ('T','t',('Texture_Motif',NOISE),'Motif'),('TilU','s',('Tuilage_U',4.0),'Motif'),('TilV','s',('Tuilage_V',4.0),'Motif'),
        ('VitU','s',('Vitesse_U',0.05),'Motif'),('VitV','s',('Vitesse_V',0.15),'Motif'),('MF','s',('Motif_Force',1.0),'Motif'),
        ('FP','s',('Fresnel_Puissance',3.0),'Bord'),('FF','s',('Fresnel_Force',1.2),'Bord'),('Base','s',('Opacite_Base',0.05),'Bord'),
        ('IL','s',('Intersection_Largeur',25.0),'Bord'),('IF','s',('Intersection_Force',1.0),'Bord'),
        ('Pulse','s',('Pulsation',0.15),'Bord'),('PulseFreq','s',('Pulsation_Vitesse',4.0),'Bord'),('Douceur','s',('Douceur_Apparition',0.15),'Bord'),
        ('CB','v',('Couleur_Base',(0.05,0.3,0.9)),'Couleurs'),('CR','v',('Couleur_Bord',(0.6,0.9,1.0)),'Couleurs'),
        ('Additif','s',('Additif',1.0),'Reglages'),('Opac','s',('Opacite',1.0),'Reglages'),('Em','s',('Emissive',2.0),'Reglages'),
        ('PC','pc',None,'')],desc='Bouclier')
    return {'compile':r,'inst':[instance('MI_VFXM_Shield_Test',m.P)]}
