# Matériau maître 1 (chantier B, 04/12) : M_VFXM_SpriteSoft = sprite translucide à bords doux (fumée, brume, lueur, poussière).
# Champ f = Texture.R x Texture.A ; couleur = 2 tons (Couleur_Bas -> Couleur_Haut selon f) ou rampe (texture lue en U selon f) ;
# érosion douce = Erosion + (1 - Particle Color A) ; fondu en profondeur (particules douces) et près de la caméra.
NOISE='/Engine/EngineResources/WhiteSquareTexture'
HLSL = """
float4 t=T.Sample(TSampler,UV.xy);
float f=t.r*t.a;
float e=saturate(Erosion+(1.0-PC.a));
float a=saturate((f-e)/max(Douceur,0.001))*Opac;
float3 rp=R.Sample(RSampler,float2(saturate(f*RampeEchelle+RampeDecal),0.5)).rgb;
float3 col=lerp(lerp(C1.rgb,C2.rgb,saturate(f)),rp,UseRampe)*PC.rgb*Em;
a*=saturate((SD-PD)/max(FonduProf,0.01));
a*=saturate((PD-ProcheDebut)/max(ProcheLong,0.01));
return float4(col,a);
"""
def run():
    m,r=maitre('M_VFXM_SpriteSoft',{'blendMode':'BLEND_Translucent','shadingModel':'MSM_Unlit','twoSided':True,
        'bUsedWithNiagaraSprites':True,'bUsedWithNiagaraMeshParticles':True,'bUsedWithNiagaraRibbons':True},HLSL,[
        ('UV','n',('TextureCoordinate',),''),
        ('T','t',('Texture','/Game/VFXCreator/Textures/Bibliotheque/Smoke/T_SmokeSoft_A_8x8'),'Textures'),
        ('R','t',('Rampe','/Game/FX_RPGEffects/Textures/T_FireGradient'),'Textures'),
        ('Erosion','s',('Erosion',0.0),'Erosion'),('Douceur','s',('Douceur',0.25),'Erosion'),('Opac','s',('Opacite',1.0),'Reglages'),
        ('C1','v',('Couleur_Bas',(0.25,0.25,0.3)),'Couleurs'),('C2','v',('Couleur_Haut',(0.9,0.9,0.95)),'Couleurs'),
        ('UseRampe','s',('Utiliser_Rampe',0.0),'Couleurs'),('RampeEchelle','s',('Rampe_Echelle',1.0),'Couleurs'),('RampeDecal','s',('Rampe_Decalage',0.0),'Couleurs'),
        ('Em','s',('Emissive',1.0),'Reglages'),('FonduProf','s',('Fondu_Profondeur',30.0),'Fondus'),
        ('ProcheDebut','s',('Camera_Fondu_Debut',20.0),'Fondus'),('ProcheLong','s',('Camera_Fondu_Longueur',60.0),'Fondus'),
        ('SD','n',('SceneDepth',),''),('PD','n',('PixelDepth',),''),('PC','pc',None,'')],desc='Sprite doux')
    i1=instance('MI_VFXM_SpriteSoft_Test',m.P,tex={'Texture':'/Game/VFXCreator/Textures/Mist/T_Mist_Soft_Flux'})
    i2=instance('MI_VFXM_SpriteSoft_Rampe',m.P,scal={'Utiliser_Rampe':1.0,'Emissive':2.0,'Douceur':0.15},tex={'Texture':'/Game/Hack_And_Slash_FX/Textures/Glow/T_VFX_Glow_1'})
    return {'compile':r,'inst':[i1,i2]}
