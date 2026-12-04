# Instances du maître 5 : roche (test, défauts), glace, cristal.
M='/Game/VFXCreator/Templates/0_Materiaux/M_VFXM_SolidCel'
def run():
    r=[instance('MI_VFXM_SolidCel_Roche_Test',M)]
    r.append(instance('MI_VFXM_SolidCel_Glace',M,
        scal={'Seuil_Ombre':0.35,'Seuil_Lumiere':0.62,'Arete_Force':1.0,'Arete_Largeur':2.2,'Dessus_Clair':0.5,'Detail_Force':0.12,'Emissive':1.4},
        vec={'Couleur_Ombre':(0.02,0.07,0.16),'Couleur_Milieu':(0.12,0.38,0.66),'Couleur_Lumiere':(0.45,0.78,0.95),'Couleur_Arete':(0.9,0.98,1.0)}))
    r.append(instance('MI_VFXM_SolidCel_Cristal',M,
        scal={'Seuil_Ombre':0.45,'Seuil_Lumiere':0.7,'Arete_Force':1.0,'Arete_Largeur':1.8,'Dessus_Clair':0.2,'Detail_Force':0.05,'Emissive':2.0},
        vec={'Couleur_Ombre':(0.12,0.02,0.2),'Couleur_Milieu':(0.45,0.1,0.75),'Couleur_Lumiere':(0.85,0.45,1.0),'Couleur_Arete':(1.0,0.85,1.0)}))
    return {'ok':r}
