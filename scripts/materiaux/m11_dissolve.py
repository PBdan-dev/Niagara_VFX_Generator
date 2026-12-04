# Matériau maître 11 (chantier B, 04/12) : M_VFXM_Dissolve = dissolution de mesh (apparition / disparition avec bord lumineux).
# Masqué, unlit, éclairage simulé 2 tons (comme SolidCel, simplifié) ; bruit projeté en coordonnées monde sur 3 axes (pas de couture d'UV) ;
# seuil = Dissolution + (1 - Particle Color A) ; bande de bord émissive (largeur, couleur, force). Texture_Base optionnelle (UV0).
NOISE='/Game/Hack_And_Slash_FX/Textures/Noise/T_VFX_Noise_1'
WHITE='/Engine/EngineResources/WhiteSquareTexture'
HLSL = """
float3 n=normalize(N);
float3 w=abs(n); w/= (w.x+w.y+w.z);
float3 p=WP*Echelle*0.001;
float nz=T.Sample(TSampler,p.xy).r*w.z+T.Sample(TSampler,p.xz).r*w.y+T.Sample(TSampler,p.yz).r*w.x;
float thr=saturate(Dissolution+(1.0-PC.a))*1.02;
float d=nz-thr;
float ndl=dot(n,normalize(L.xyz))*0.5+0.5;
float k=saturate((ndl-Seuil)/0.03+0.5);
float3 base=B.Sample(BSampler,UV.xy).rgb*C.rgb;
float3 col=lerp(base*Ombre,base,k)*PC.rgb;
float edge=1.0-saturate(d/max(BL,0.001));
col=lerp(col,CE.rgb*BF,edge*(thr>0.001?1.0:0.0));
return float4(col*Em, d+0.3334);
"""
def run():
    m,r=maitre('M_VFXM_Dissolve',{'blendMode':'BLEND_Masked','shadingModel':'MSM_Unlit','twoSided':True,
        'bUsedWithNiagaraMeshParticles':True,'bUsedWithNiagaraSprites':False},HLSL,[
        ('UV','n',('TextureCoordinate',),''),('N','n',('VertexNormalWS',),''),('WP','n',('WorldPosition',),''),
        ('T','t',('Texture_Bruit',NOISE),'Dissolution'),('Echelle','s',('Bruit_Echelle',6.0),'Dissolution'),
        ('Dissolution','s',('Dissolution',0.0),'Dissolution'),('BL','s',('Bord_Largeur',0.08),'Dissolution'),
        ('CE','v',('Couleur_Bord',(1.0,0.45,0.08)),'Dissolution'),('BF','s',('Bord_Force',6.0),'Dissolution'),
        ('B','t',('Texture_Base',WHITE),'Surface'),('C','v',('Couleur',(0.55,0.5,0.45)),'Surface'),('Ombre','s',('Ombre_Force',0.45),'Surface'),
        ('L','v',('Lumiere_Direction',(-0.25,-0.8,0.55)),'Surface'),('Seuil','s',('Seuil_Ombre',0.5),'Surface'),
        ('Em','s',('Emissive',1.0),'Reglages'),('PC','pc',None,'')],desc='Dissolution')
    i1=instance('MI_VFXM_Dissolve_Test',m.P,scal={'Dissolution':0.45})
    return {'compile':r,'inst':[i1]}
