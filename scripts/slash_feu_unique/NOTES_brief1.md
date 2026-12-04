# Slash de feu unique : brief 1/3 (04/12)

Ordre suivi : `slash_unique_assets.py` (sim 1, 2, 3 puis pack), puis import, banc sombre, matériau, système (`scripts/unreal/slash_unique_build.py`), puis captures (`planche_brief1.py full slu3`).

## Écarts par rapport au brief (tous notés)

1. **Banc sombre** : `/Game/VFXCreator/Maps/L_VFXPreview_Dark` n'a pas été créé. Le MCP n'a pas d'outil pour créer un niveau. Ouvrir un autre niveau pendant que le niveau temporaire `/Temp/Untitled_1` est modifié ferait apparaître la boîte « Enregistrer ? ». Le banc est donc monté dans le niveau temporaire, sans l'enregistrer :
   - une boîte fermée `BenchDark_Box` (cube moteur ×80×80×32) avec `M_VFXC_BenchDark` (non éclairé, deux faces, #22232A) ;
   - un `BenchDark_PP` non borné : Bloom 0,8 et exposition manuelle sans exposition physique (biais 0), soit un facteur d'exposition de 1.
   - Le centre du banc est (0, −60000, 7905).
2. **Matériau `M_VFXC_SlashArc`** : le code HLSL du nœud A est recopié tel quel et compile avec la struct. J'ai ajouté deux corrections, toutes deux hors du HLSL :
   - **UV.y retourné** (OneMinus sur V avant l'entrée UV). L'import inverse le V du fichier OBJ ; sans cette correction, la couronne et le liseré sortaient sur le bord intérieur.
   - **Rampe sRGB vers linéaire** : Emissive = pow(rgb, `ColorGamma`) × `EmissiveBoost`, avec ColorGamma = 2,2 par défaut. Sans elle, les couleurs du proto (valeurs sRGB) sortaient délavées, presque crème. Mettre ColorGamma à 1 redonne le brief brut.
   - Paramètre dynamique : les sorties nommées (T, RunSh, RunOff) refusent la connexion par MCP. T passe par la sortie par défaut ; RunSh et RunOff passent par RGBA puis un masque G ou B.
3. **Mesh** : l'import OBJ fait un miroir en Y. C'est compensé dans Niagara par `Particles.Scale = (1, −1, 1) × …` : l'amplitude reste uniforme et le sens de balayage redevient celui du fichier.

## Essais conservés
- `Test/Slash_Unique/captures_brief1/essai1_avant_corrections/` : couleurs brutes (délavées), miroir non corrigé.
- `…/essai2_uv_inverse/` : couleurs corrigées, couronne sur le bord intérieur.
- `…/` (racine) : version retenue.
