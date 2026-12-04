# Matériau maître 12 (chantier B, 04/12) : M_VFXM_Water = surface d'eau stylisée avec vagues en World Position Offset.
# 2 houles sinusoïdales (amplitude, longueur, vitesse, direction) en WPO sur un mesh subdivisé ; couleur profonde -> claire selon la crête,
# écume cel (2 bruits qui défilent, coupe nette) sur les crêtes et au contact du décor (profondeur), Fresnel clair. Translucide.
NOISE='/Game/Hack_And_Slash_FX/Textures/Noise/T_VFX_Noise_1'
WPO = """
float2 d1=normalize(D1.xy+0.0001); float2 d2=normalize(D2.xy+0.0001);
float h=A1*sin(dot(WP.xy,d1)*6.2832/max(L1,1.0)+Temps*S1)+A2*sin(dot(WP.xy,d2)*6.2832/max(L2,1.0)+Temps*S2);
return float3(0,0,h);
"""
PIX = """
float2 d1=normalize(D1.xy+0.0001); float2 d2=normalize(D2.xy+0.0001);
float h=A1*sin(dot(WP.xy,d1)*6.2832/max(L1,1.0)+Temps*S1)+A2*sin(dot(WP.xy,d2)*6.2832/max(L2,1.0)+Temps*S2);
float cr=saturate(h/max(A1+A2,0.01)*0.5+0.5);
float2 uv=WP.xy*0.001*Til;
float n1=T.Sample(TSampler,uv+float2(0.03,0.02)*Temps*Vit).r;
float n2=T.Sample(TSampler,uv*1.7-float2(0.02,0.035)*Temps*Vit).r;
float inter=1.0-saturate((SD-PD)/max(IL,0.1));
float foam=(n1*n2*2.0+cr*EC+inter*EI) > SE ? 1.0 : 0.0;
float ndv=abs(dot(normalize(N),normalize(V)));
float fres=pow(1.0-ndv,3.0)*FF;
float3 col=lerp(CP.rgb,CC.rgb,saturate(cr*0.8+fres));
col=lerp(col,CE.rgb,foam)*PC.rgb*Em;
return float4(col,saturate(Opac+foam*0.5+fres*0.3)*PC.a);
"""
def run():
    m=Mat('M_VFXM_Water',{'blendMode':'BLEND_Translucent','shadingModel':'MSM_Unlit','twoSided':True,'bUsedWithNiagaraMeshParticles':True})
    shared=[('A1','Amplitude_1',12.0),('L1','Longueur_1',300.0),('S1','Vitesse_1',1.6),('A2','Amplitude_2',6.0),('L2','Longueur_2',140.0),('S2','Vitesse_2',2.3)]
    nodes={}
    y=-1200
    for k,nm,v in shared:
        y+=70; nodes[k]=m.add('ScalarParameter',-2000,y,{'parameterName':nm,'defaultValue':v,'group':'Vagues'})
    nodes['D1']=m.vp('Direction_1',(1.0,0.2,0.0),-700,'Vagues'); nodes['D2']=m.vp('Direction_2',(-0.3,1.0,0.0),-650,'Vagues')
    nodes['Temps']=m.add('Time',-2000,-600); nodes['WP']=m.add('WorldPosition',-2000,-550)
    cw=m.custom(WPO,['WP','Temps','A1','L1','S1','A2','L2','S2','D1','D2'],out='CMOT_Float3',desc='Vagues WPO')
    for k in ['WP','Temps','A1','L1','S1','A2','L2','S2','D1','D2']: m.link(nodes[k],'',cw,k)
    m.out(cw,'','MP_WorldPositionOffset')
    cp=m.custom(PIX,['WP','Temps','A1','L1','S1','A2','L2','S2','D1','D2','T','Til','Vit','SD','PD','IL','EC','EI','SE','N','V','FF','CP','CC','CE','Opac','Em','PC'],desc='Eau pixel')
    for k in ['WP','Temps','A1','L1','S1','A2','L2','S2','D1','D2']: m.link(nodes[k],'',cp,k)
    extra={'T':m.add('TextureObjectParameter',-1800,0,{'parameterName':'Texture_Ecume','texture':ref(NOISE),'group':'Ecume'}),
           'Til':m.sp('Ecume_Tuilage',3.0,50,'Ecume'),'Vit':m.sp('Ecume_Vitesse',1.0,100,'Ecume'),'SD':m.add('SceneDepth',-1800,150),'PD':m.add('PixelDepth',-1800,200),
           'IL':m.sp('Contact_Largeur',30.0,250,'Ecume'),'EC':m.sp('Ecume_Cretes',0.8,300,'Ecume'),'EI':m.sp('Ecume_Contact',1.2,350,'Ecume'),'SE':m.sp('Ecume_Seuil',1.25,400,'Ecume'),
           'N':m.add('VertexNormalWS',-1800,450),'V':m.add('CameraVectorWS',-1800,500),'FF':m.sp('Fresnel_Force',0.6,550,'Couleurs'),
           'CP':m.vp('Couleur_Profonde',(0.01,0.12,0.3),600),'CC':m.vp('Couleur_Claire',(0.1,0.55,0.75),650),'CE':m.vp('Couleur_Ecume',(0.9,0.97,1.0),700),
           'Opac':m.sp('Opacite',0.8,750),'Em':m.sp('Emissive',1.0,800)}
    for k,e in extra.items(): m.link(e,'',cp,k)
    pc=m.add('ParticleColor',-1800,850); m.link(pc,'RGBA',cp,'PC')
    rgb=m.add('ComponentMask',-400,0,{'r':True,'g':True,'b':True,'a':False}); al=m.add('ComponentMask',-400,150,{'r':False,'g':False,'b':False,'a':True})
    m.link(cp,'',rgb,''); m.link(cp,'',al,'')
    m.out(rgb,'','MP_EmissiveColor'); m.out(al,'','MP_Opacity')
    r=m.finir()
    return {'compile':r,'inst':[instance('MI_VFXM_Water_Test',m.P)]}
