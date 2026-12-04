# Chemins standard de /Game/VFXCreator apres le rangement du 2026-12-03 (a copier en tete des scripts Unreal).
# REGLE PERMANENTE (PB, 03/12) : toute nouvelle brique, template ou effet compose se cree directement dans
# Templates/, dans le bon sous-dossier (1_Briques, 2_Base, 3_Complexes). Tout test qui produit un resultat a partir
# des templates va dans Test/.
# Nom : NS_<B|T>_<Type>[_<Variante>]_<Methode>, methode = Pack | Flux | Baked | Proc ; pas de numero de version
# dans Templates/ ; BP_VFXC_<Nom> sans suffixe. Detail : rapports/arborescence_VFXCreator.md.
# Les scripts plus anciens de ce dossier utilisent les anciens chemins (Bricks/, Templates/Flux/, Templates/Pack/,
# Composed/, Generated/, Bake/, Tests/) : traces historiques, a ne pas relancer tels quels.
V = '/Game/VFXCreator/'
BRIQUES = V + 'Templates/1_Briques/'
BASE = V + 'Templates/2_Base/'
COMPLEXES = V + 'Templates/3_Complexes/'
TEST = V + 'Test/'
SOURCES_CUISSON = V + 'Sources_Cuisson/'   # simulations lourdes : seulement pour cuire, interdites en jeu
A_SUPPRIMER = V + 'A_Supprimer/'           # non retenu ; on y deplace, on ne supprime jamais
MATERIALS = V + 'Materials/'
TEXTURES = V + 'Textures/'
EFFECT_TYPES = V + 'EffectTypes/'
MAPS = V + 'Maps/'
