# Matériau maître 13 (chantier B, 04/12) : M_VFXM_VAT = lecture de VAT (Vertex Animation Texture) de position, en World Position Offset.
# Convention : index du sommet dans UV1.x (switch Index_UV1 ; faux = UV0.x, cas des .obj), (i+0.5)/N ; texture position :
# 1 colonne par sommet, 1 ligne par image, RGB = décalage depuis le repos ramené dans [0,1] par Bornes_Min/Bornes_Max (cm, mêmes bornes
# sur les 3 axes), texture linéaire, filtre Nearest, sans mips, compression VectorDisplacementmap (ou HDR : Bornes 0/1 = valeurs brutes).
# Temps : Mode_Temps 0 = temps du monde x Images_Par_Seconde ; 1 = âge relatif de la particule Niagara (une lecture par vie).
# Ombrage cel calculé sur la forme déformée (normale de face par dérivées) -> lisible sans texture de normales.
TEX='/Game/VFXCreator/Test/Materiaux/T_VFXM_VATTest_Pos'
WPO = """
float N=max(Images,1.0);
float fr = Mode>0.5 ? RelT*(N-1.0) : Temps*Fps;
fr+=Debut;
fr = Boucle>0.5 ? fmod(max(fr,0.0),N) : clamp(fr,0.0,N-1.0);
float f0=floor(fr);
float f1= Boucle>0.5 ? fmod(f0+1.0,N) : min(f0+1.0,N-1.0);
float u=IDX.x;
float3 a=Tex.SampleLevel(TexSampler,float2(u,(f0+0.5)/N),0).rgb;
float3 b=Tex.SampleLevel(TexSampler,float2(u,(f1+0.5)/N),0).rgb;
float3 p=lerp(a,b, Interp>0.5 ? frac(fr) : 0.0);
float3 o=lerp(float3(BMin,BMin,BMin),float3(BMax,BMax,BMax),p)*Echelle;
if(SwapYZ>0.5) o=o.xzy;
return o;
"""
PIX = """
float3 n=normalize(cross(ddy(WP),ddx(WP)));
float ndl=abs(dot(n,normalize(L.xyz)));
float k=saturate((ndl-Seuil)/0.03+0.5);
float3 col=lerp(CO.rgb,C.rgb,lerp(1.0,k,Ombrage));
return float4(col*PC.rgb*Em, Opac*PC.a);
"""
def run():
    m=Mat('M_VFXM_VAT',{'blendMode':'BLEND_Translucent','shadingModel':'MSM_Unlit','twoSided':True,
          'bUsedWithNiagaraMeshParticles':True,'bUsedWithNiagaraSprites':False})
    cw=m.custom(WPO,['Tex','IDX','Images','Fps','Temps','RelT','Mode','Debut','Boucle','Interp','BMin','BMax','Echelle','SwapYZ'],out='CMOT_Float3',desc='VAT position')
    to=m.add('TextureObjectParameter',-1800,-1000,{'parameterName':'VAT_Position','texture':ref(TEX),'group':'VAT'}); m.link(to,'',cw,'Tex')
    uv0=m.add('TextureCoordinate',-2200,-900,{'coordinateIndex':0}); uv1=m.add('TextureCoordinate',-2200,-820,{'coordinateIndex':1})
    sw=m.add('StaticSwitchParameter',-2000,-880,{'parameterName':'Index_UV1','defaultValue':True,'group':'VAT'})
    m.link(uv1,'',sw,'True'); m.link(uv0,'',sw,'False'); m.link(sw,'',cw,'IDX')
    tm=m.add('Time',-1800,-700); m.link(tm,'',cw,'Temps')
    rt=m.add('ParticleRelativeTime',-1800,-650); m.link(rt,'',cw,'RelT')
    src={'Images':m.sp('Nombre_Images',32.0,-600,'VAT'),'Fps':m.sp('Images_Par_Seconde',24.0,-500,'VAT'),'Mode':m.sp('Mode_Temps',0.0,-400,'VAT'),
         'Debut':m.sp('Image_Debut',0.0,-300,'VAT'),'Boucle':m.sp('Boucle',1.0,-200,'VAT'),'Interp':m.sp('Interpoler',1.0,-100,'VAT'),
         'BMin':m.sp('Bornes_Min',-40.0,0,'VAT'),'BMax':m.sp('Bornes_Max',40.0,100,'VAT'),'Echelle':m.sp('Echelle_Offset',1.0,200,'VAT'),
         'SwapYZ':m.sp('Inverser_YZ',0.0,300,'VAT')}
    for k,e in src.items(): m.link(e,'',cw,k)
    tr=m.add('Transform',-300,-600,{'transformSourceType':'TRANSFORMSOURCE_Local','transformType':'TRANSFORM_World'})
    m.link(cw,'',tr,'')
    m.out(tr,'','MP_WorldPositionOffset')
    cp=m.custom(PIX,['WP','L','C','CO','Seuil','Ombrage','Opac','PC','Em'],desc='VAT pixel')
    wp=m.add('WorldPosition',-1800,500); m.link(wp,'',cp,'WP')
    s2={'L':m.vp('Lumiere_Direction',(-0.25,-0.8,0.55),600,'Ombrage'),'C':m.vp('Couleur',(0.4,0.75,1.0),700),'CO':m.vp('Couleur_Ombre',(0.05,0.15,0.35),800),
        'Seuil':m.sp('Seuil_Ombre',0.45,900,'Ombrage'),'Ombrage':m.sp('Ombrage',1.0,1000,'Ombrage'),'Opac':m.sp('Opacite',1.0,1100),'Em':m.sp('Emissive',1.0,1200)}
    for k,e in s2.items(): m.link(e,'',cp,k)
    pc=m.add('ParticleColor',-1800,1300); m.link(pc,'RGBA',cp,'PC')
    rgb=m.add('ComponentMask',-400,0,{'r':True,'g':True,'b':True,'a':False}); al=m.add('ComponentMask',-400,150,{'r':False,'g':False,'b':False,'a':True})
    m.link(cp,'',rgb,''); m.link(cp,'',al,'')
    m.out(rgb,'','MP_EmissiveColor'); m.out(al,'','MP_Opacity')
    r=m.finir()
    I=instance('MI_VFXM_VAT_Test',m.P)
    call(MI+'set_static_switch_parameter',{'instance':ref(I),'name':'Index_UV1','value':False})
    call(A+'save_assets',{'asset_paths':[I]})
    return {'compile':r,'inst':I}
