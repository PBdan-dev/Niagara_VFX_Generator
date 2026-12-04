# Matériau maître 7 (chantier B, 04/12) : M_VFXM_Beam = rayon (laser, éclair, jet) sur ruban ou mesh tube/plan (U le long, V en travers).
# Cœur fin + halo (largeurs réglables), bruit qui défile vite le long du rayon, ondulation du centre en V (éclair si forte),
# scintillement dans le temps, fondu aux extrémités. Additif par défaut (AlphaComposite, Additif 0..1).
NOISE='/Game/Hack_And_Slash_FX/Textures/Noise/T_VFX_Noise_1'
HLSL = """
float u=UV.x; float v=UV.y;
float n1=T.Sample(TSampler,float2(u*TilU+Temps*VitU,0.37)).r;
float n2=T.Sample(TSampler,float2(u*TilU*2.3-Temps*VitU*0.7,0.71)).r;
float vc=v+(n1-0.5)*Ond+(n2-0.5)*Ond*0.5;
float d=abs(vc*2.0-1.0);
float core=saturate(1.0-d/max(LC,0.001)); core=core>0.0? pow(core,0.5):0.0;
float halo=pow(saturate(1.0-d/max(LH,0.001)),2.0);
float flow=lerp(1.0,T.Sample(TSampler,float2(u*TilU*0.5+Temps*VitU*1.3,v)).r*1.6,FlowForce);
float fl=1.0-Scint*frac(sin(floor(Temps*ScintFreq)*12.9898)*43758.55);
float ends=saturate(u/max(FE,0.001))*saturate((1.0-u)/max(FE,0.001));
float op=saturate(core+halo*HaloForce*flow)*ends*fl*PC.a*Opac;
float3 col=lerp(CH.rgb,CC.rgb,core)*PC.rgb*Em;
return float4(col*op, op*(1.0-Additif));
"""
def run():
    m,r=maitre('M_VFXM_Beam',{'blendMode':'BLEND_AlphaComposite','shadingModel':'MSM_Unlit','twoSided':True,
        'bUsedWithNiagaraRibbons':True,'bUsedWithNiagaraSprites':True,'bUsedWithNiagaraMeshParticles':True},HLSL,[
        ('UV','n',('TextureCoordinate',),''),('Temps','n',('Time',),''),
        ('T','t',('Texture_Bruit',NOISE),'Bruit'),('TilU','s',('Tuilage_U',3.0),'Bruit'),('VitU','s',('Vitesse_U',-4.0),'Bruit'),
        ('Ond','s',('Ondulation',0.15),'Bruit'),('FlowForce','s',('Flux_Force',0.6),'Bruit'),
        ('LC','s',('Largeur_Coeur',0.12),'Forme'),('LH','s',('Largeur_Halo',0.9),'Forme'),('HaloForce','s',('Halo_Force',0.6),'Forme'),
        ('FE','s',('Fondu_Extremites',0.04),'Forme'),('Scint','s',('Scintillement',0.25),'Forme'),('ScintFreq','s',('Scintillement_Freq',24.0),'Forme'),
        ('CC','v',('Couleur_Coeur',(0.9,0.97,1.0)),'Couleurs'),('CH','v',('Couleur_Halo',(0.15,0.45,1.0)),'Couleurs'),
        ('Additif','s',('Additif',1.0),'Reglages'),('Opac','s',('Opacite',1.0),'Reglages'),('Em','s',('Emissive',3.0),'Reglages'),
        ('PC','pc',None,'')],desc='Rayon')
    i1=instance('MI_VFXM_Beam_Test',m.P)
    i2=instance('MI_VFXM_Beam_Eclair',m.P,scal={'Ondulation':0.6,'Tuilage_U':5.0,'Vitesse_U':-9.0,'Largeur_Coeur':0.08,'Scintillement':0.5},
                vec={'Couleur_Halo':(0.5,0.3,1.0)})
    return {'compile':r,'inst':[i1,i2]}
