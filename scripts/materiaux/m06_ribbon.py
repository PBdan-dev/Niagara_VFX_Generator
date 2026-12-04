# Matériau maître 6 (chantier B, 04/12) : M_VFXM_Ribbon = ruban de traînée (Niagara Ribbon : U le long, V en travers).
# Motif qui défile le long du ruban, dégradé de couleur tête -> queue, fondus de tête / queue / bords en V, érosion plus forte
# vers la queue (Erosion_Queue) + (1 - Particle Color A). Translucide ou additif (AlphaComposite, Additif 0..1).
# Sens : par défaut U = 0 à la queue, 1 à la tête (sinon Inverser_U = 1).
NOISE='/Game/Hack_And_Slash_FX/Textures/Noise/T_VFX_Noise_1'
HLSL = """
float u=lerp(UV.x,1.0-UV.x,InvU); float v=UV.y;
float m=T.Sample(TSampler,float2(UV.x*TilU+Temps*VitU, v*TilV)).r;
float f=lerp(1.0,m,MotifForce);
float e=saturate(Erosion+(1.0-PC.a)+(1.0-u)*ErQ);
float op=saturate((f-e)/max(Douceur,0.001));
op*=saturate(u/max(FQ,0.001))*saturate((1.0-u)/max(FT,0.001));
op*=saturate(min(v,1.0-v)/max(BordV,0.0001));
op*=Opac;
float3 col=lerp(CQ.rgb,CT.rgb,u);
col=lerp(col,CC.rgb,saturate((f-e-SCoeur)/max(Douceur,0.001)))*PC.rgb*Em;
return float4(col*op, op*(1.0-Additif));
"""
def run():
    m,r=maitre('M_VFXM_Ribbon',{'blendMode':'BLEND_AlphaComposite','shadingModel':'MSM_Unlit','twoSided':True,
        'bUsedWithNiagaraRibbons':True,'bUsedWithNiagaraSprites':False,'bUsedWithNiagaraMeshParticles':True},HLSL,[
        ('UV','n',('TextureCoordinate',),''),('Temps','n',('Time',),''),
        ('T','t',('Texture_Motif',NOISE),'Motif'),('TilU','s',('Tuilage_U',2.0),'Motif'),('TilV','s',('Tuilage_V',1.0),'Motif'),
        ('VitU','s',('Vitesse_U',-1.5),'Motif'),('MotifForce','s',('Motif_Force',0.6),'Motif'),('InvU','s',('Inverser_U',0.0),'Motif'),
        ('Erosion','s',('Erosion',0.0),'Erosion'),('ErQ','s',('Erosion_Queue',0.6),'Erosion'),('Douceur','s',('Douceur',0.15),'Erosion'),
        ('FQ','s',('Fondu_Queue',0.3),'Fondus'),('FT','s',('Fondu_Tete',0.05),'Fondus'),('BordV','s',('Bord_V',0.3),'Fondus'),
        ('CT','v',('Couleur_Tete',(1.0,0.8,0.4)),'Couleurs'),('CQ','v',('Couleur_Queue',(0.8,0.15,0.02)),'Couleurs'),
        ('CC','v',('Couleur_Coeur',(1.0,0.95,0.8)),'Couleurs'),('SCoeur','s',('Seuil_Coeur',0.35),'Couleurs'),
        ('Additif','s',('Additif',0.0),'Reglages'),('Opac','s',('Opacite',1.0),'Reglages'),('Em','s',('Emissive',2.0),'Reglages'),
        ('PC','pc',None,'')],desc='Ruban')
    i1=instance('MI_VFXM_Ribbon_Test',m.P)
    return {'compile':r,'inst':[i1]}
