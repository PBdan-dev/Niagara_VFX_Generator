# NS_C_SandTornado_v2 : ce qui a été fait (03/12), à partir d'une copie de NS_C_SandTornado (v1 intacte)

Ordre des opérations, chacune passée par execute_tool_script (compiler, toucher les scripts, enregistrer après chaque émetteur) :

1. Texture `scripts/sable_grain_texture.py` → `textures/sable/T_SandGrain.png`, importée dans `/Game/VFXCreator/Textures/Sable/T_SandGrain` (sRGB off).
   R = grain fin, G = stries courtes cassées, B = bruit large.
2. `M_VFXC_SandFunnel_v2` : comme M_VFXC_SandFunnel, mais avec 2 échantillons de T_SandGrain (UV×(3;1,5) et ×(5;2,4), défilements différents)
   et 1 bruit du pack. Le code « Sable v2 » est un mélange corps / stries / grain, avec la base plus sombre. Il a aussi un WPO (Custom, entrées UV, VertexNormalWS, Time) :
   pulsation radiale `sin(T*2,2 - v*7)` × v × 40 cm, et balancement `(sin(0,9T), 0,8 cos(0,73T), 0)` × v² × 150 cm.
   Matériau appliqué à ColonneCoeur et ColonneVoile ; AnneauPlat garde M_VFXC_SandFunnel (sinon il balancerait).
3. `M_VFXC_SoftShadow` (translucide, noir, alpha = (1-r)^1,8) sur un émetteur **Ombre** : SM_FrostDisc ×6,5, z 1,5, alpha 0,8.
4. `M_VFXC_DustSoft` (sprite translucide doux, 2 bruits du pack) sur un émetteur **BaseMasse** : 16 bouffées, rayon 60-240, z 20-170,
   taille 280-460, couleur ocre sombre (0,15 ; 0,095 ; 0,045), alpha 0,95. MI_FireToon_SmokeB avait été essayé d'abord : il donnait des cailloux orange (rampe feu).
5. Eclats : taille × saturate(H / 0,05), pour qu'aucun éclat n'apparaisse au pied à H ≈ 0.
6. AnneauSol plus sombre (0,18 ; 0,12 ; 0,07).
