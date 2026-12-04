# Test « ruban continu » — 04/12/2026

## Assets (/Game/VFXCreator/Test/Slash_Unique/)

- **NS_C_FireSlash_Ribbon** : copie de NS_C_FireSlash_Single, qui n'a pas été modifié.
  - ArcBody → SM_FireSlash_Ribbon_b + MI_SlashRibbon_Main.
  - FlameWall_Back → SM_FireSlash_Ribbon_b + MI_SlashRibbon_Back.
  - Crest et Front coupés : SpawnBurst désactivé et renderer bIsEnabled false. Aucun outil ne permet de désactiver un émetteur.
  - RibbonGlow : copie d'ArcBody, scale ×1,02, matériau M_VFXC_SlashRibbonGlow. Son renderer est coupé dans l'état livré.
- **SM_FireSlash_Ribbon** : essai 1, flanc 35°. Il n'est plus utilisé.
- **SM_FireSlash_Ribbon_b** : essai 2, flanc 45°. Créé en `_b` parce que l'import refuse d'écraser et qu'on ne supprime rien.
- **M_VFXC_SlashRibbon** : code du nœud C dans `slash_ribbon_nodeC.hlsl`, plus EdgeFade (Custom « EdgeMask » → DitherTemporalAA par appel de fonction).
- **M_VFXC_SlashRibbonGlow** : Additive, code dans `slash_ribbon_glow.hlsl`. GlowIntensity est passé de 0,6 à 0,2.

## Bilan

- **Glow** : il dessine toute la surface du mesh, flanc compris, comme une « assiette » rouge. Le plan devient lisible, donc le glow est retenu OFF.
- **Meilleure combinaison** : Ribbon + EdgeFade.
- **Hauteur des langues de profil** : environ 60 à 90 cm, mesurées sur la géométrie de la caméra PRO (cible 100 à 140 cm).
- **Flammes** : elles ne sortent que sur la moitié arrière ou droite de l'arc. La couronne vue de dessus est partielle.

## Scripts

- `scripts/unreal/capture_slash_ribbon.py`
- `planche_ribbon.py`
- `slash_ribbon_mesh.py` (ligne 25 : angle du flanc)

## Ruban v2 (04/12, après-midi)

### Changements

- **Nœud C** : `G.ss(0.32, 0.55, urel)` devient `G.ss(0.10, 0.30, urel)` (prof0 et prof). L'ancienne version est dans `_a_supprimer/slash_ribbon_nodeC_v1.hlsl`.
- **MI** :
  - Main : VScale 0,75, Thr 0,24 ;
  - Back : VScale 0,8, Thr 0,24.
- **Glow** : masque `s < VB ? sin(pi*s/VB) : 0`, GlowIntensity 0,25.
  - Essai v2g : une bande rouge à bords francs reste lisible à l'intérieur de l'anneau (partie interne de la bande du corps, que le cel masque).
  - Le Glow a donc été recoupé : renderer RibbonGlow off.

### Mesures

- **Profil** (`mesure_profil_loin.py`, caméra à 30 m, base mesurée à environ -10 cm) :

  | Version | Sommet max | p90 |
  |---|---|---|
  | v2 | 140 à 161 cm | 107 à 146 cm |
  | Single | 122 à 125 cm | 96 à 99 cm |

- **Arc enflammé vu de dessus** (`mesure_ribbon_v2.py`, secteurs de 5° avec flamme au-delà de 265 cm) :
  - v2 : 57 à 60 % ;
  - v1 et Single : environ 40 %.
  - Le premier tiers environ de l'arc (départ, côté pointe) reste sans flamme.

### Défaut nouveau

- Vu de 3/4 basse, le flanc proche fait face à la caméra.
- Il se lit comme un grand drap de flamme plein, percé de trous, devant le corps.
