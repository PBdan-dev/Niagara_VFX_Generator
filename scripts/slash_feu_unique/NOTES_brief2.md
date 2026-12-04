# Slash de feu unique : brief 2/3, les 3 murs de flammes (04/12)

Ordre suivi :
1. Matériau `M_VFXC_SlashFlame` (nœud B).
2. Instances `MI_SlashFlame_Back`, `_Crest` et `_Front`.
3. Émetteurs `FlameWall_Crest` (avec un contrôle 3/4 à t = 0,20), puis `FlameWall_Back`, puis `FlameWall_Front`, construits par `scripts/unreal/slash_unique_build.py` (`WALL = …`).
4. Captures avec `scripts/unreal/capture_slash_brief2.py`, préfixes `slb2` et `slb2s7`, puis la planche avec `planche_brief2.py full slb2`.

## Corrections du brief 1, gardées
- V des UV inversé (OneMinus) avant l'entrée UV.
- Émissif = pow(rgb, ColorGamma 2,2) × EmissiveBoost 1,5.
- Échelle Niagara avec Y = −1.
- Paramètre dynamique branché comme pour ArcBody : T sur la sortie par défaut, RunSh et RunOff par RGBA puis un masque g ou b.

## Vérification de h
- Le mur OBJ a vt = 1 − h.
- L'import inverse V, donc UV.y = h, et le OneMinus redonne 1 − h.
- Le HLSL calcule h = 1 − UV.y, soit h : la base est bien à h = 0.
- Aucun changement du code du nœud B n'a été nécessaire.

## Écart technique
Après l'ajout de Crest, plus rien ne s'affichait, ArcBody compris, sans aucune erreur de compilation. La réécriture d'expression (`touch`) ne suffisait pas. Couper puis rétablir `SpawnBurst_Instantaneous` sur chaque émetteur, avec une attente de compilation à chaque fois, a réglé le problème. C'est maintenant `refresh()` dans le script de construction.

## Seed 7
Pour le seed 7, j'ai changé la valeur par défaut de `User.Seed` avec `AddUserVariables` le temps des captures, puis je l'ai remise à 0. La remise à 0 est vérifiée et l'asset est enregistré.

## Limites
- La boîte filaire orange (bornes de l'acteur dans l'éditeur) reste visible.
- `controle_crest_t020.png` est vide : c'est la capture de la version périmée, faite avant `refresh()`. Je la garde comme trace.

# Brief 2b : murs plus présents (04/12)

- **Matériau.** Avant modification, j'ai copié la version du brief 2 dans `M_VFXC_SlashFlame_b2`. Le nœud B reçoit trois entrées et paramètres de plus : Thr 0,26, VScale 0,6 et Spread 2,0. Le code suit le brief, et le fichier `.hlsl` est à jour.
- **Instances.** Valeurs du brief : Back (Di −0,24, Thr 0,26, Spread 2), Crest (Di 0, Thr 0,24, Spread 2,5), Front (Di +0,08, Thr 0,28, Spread 1,5). Dans Niagara, le hm de Crest passe à 1,7 (asset et `WALLS` du script de construction).
- **Essai 1** (VScale 0,7 / 0,55 / 0,5, valeurs du brief). Hauteur mesurée de profil à t = 0,20 : médiane 93 cm, p90 209 cm. Il y a des pâtés détachés qui flottent au-dessus de l'arc.
- **Essai 2, retenu** (VScale Back 0,8, Crest 0,7, Front 0,6). Médiane 74 cm, p90 209 cm. Les langues sont plus courtes, mais il reste des bulles détachées en hauteur.
  - Cet essai va à l'inverse de la piste prévue par le brief (baisser Thr ou VScale) : les flammes étaient déjà trop hautes, pas trop rares.
- **Mesure.** `mesure_hauteur.py` prend comme échelle la largeur de l'arc (600 cm), soit 0,94 px/cm à t = 0,40. La boîte filaire est retirée grâce à un masque pris sur une image vide. La mesure couvre les trois couches ensemble et reste approximative, à cause de la perspective.
- **Volute de t = 0,07–0,10.** Elle vient d'un mur, pas d'ArcBody : le mesh de l'arc est plat (z = 0), donc rien de vertical ne peut en sortir.
  - Cause probable : le profil du mur suit `urel = u / rv`. Dès que la tête apparaît, le mur prend toute sa hauteur sur un segment très court.
  - Le test qui coupait les murs n'est pas fiable : avec les SpawnBurst des murs coupés, c'est l'arc qui disparaissait (runtime périmé). Je ne m'en sers donc pas.

# Brief 2c : langues pointues (04/12)

- **Matériau.** Copie de sécurité `M_VFXC_SlashFlame_b2b`, puis :
  - entrée et paramètre `TipTaper` (0,25) ;
  - ligne `prof` multipliée par `saturate(rv*1.4)` ;
  - nouvelle fin de code (voisins en `frac()` dans la case, seuil qui monte avec la hauteur).
  - Le fichier `.hlsl` est à jour.
- **Front.** Di +0,14, Thr 0,26.
- **Essai 1** (TipTaper 0,25 du matériau, VScale du 2b : 0,8 / 0,7 / 0,6), hauteurs en cm :

  | t (s) | Médiane | p90 | Max |
  |---|---|---|---|
  | 0,10 | 33 | 235 | 262 |
  | 0,20 | 50 | 126 | 218 |
  | 0,30 | 47 | 120 | 183 |

- **Essai 2, retenu** : TipTaper 0,40 sur les 3 instances, VScale Back 0,75, Crest 0,65, Front 0,55. Hauteurs sur le jeu final, en cm :

  | t (s) | Médiane | p90 | Max |
  |---|---|---|---|
  | 0,10 | 29 | 131 | 183 |
  | 0,20 | 47 | 99 | 189 |
  | 0,30 | 45 | 123 | 194 |

- **Écart entre les essais.** Les deux rendus diffèrent peu : environ 1,5 % des pixels changent. Les morceaux détachés et la volute de t = 0,10 sont toujours là.

# Brief 2d : atlas de langues cel (04/12)

## Valeurs des MI avant 2d (état b2c, relues dans Unreal)

Paramètres communs aux trois instances : ColorGamma 2,2, EmissiveBoost 1,5. Flame = T_SlashFlameAtlas (TextureObject non paramétré).

| MI | SimMask | Tile | Di | Thr | Spread | VScale | TipTaper |
|---|---|---|---|---|---|---|---|
| Back | (0,1,0) | 0,55 | −0,24 | 0,26 | 2 | 0,75 | 0,40 |
| Crest | (1,0,0) | 0,60 | 0 | 0,24 | 2,5 | 0,65 | 0,40 |
| Front | (0,0,1) | 0,80 | +0,14 | 0,26 | 1,5 | 0,55 | 0,40 |

Niagara : hm de Crest = 1,7.

## Brief 2d : ce qui a été fait
1. **Atlas.** `slash_toon_flames.py` a été recopié du brief à l'identique (les entités HTML `&gt;` et `&amp;` du message sont décodées en `>` et `&`). Il produit `out/T_SlashFlameAtlas_Toon.png` en 6 s.
2. **Import.** `T_SlashFlameAtlas_Toon` est importé avec les mêmes réglages que l'atlas d'origine, relus dans Unreal. L'ancien atlas est conservé.
3. **Maître.**
   - Copie de sécurité dans `M_VFXC_SlashFlame_b2c`.
   - Seul changement dans le maître : ajout d'un TextureObjectParameter « Flame » (défaut : l'ancien atlas), branché sur l'entrée Flame. L'ancien TextureObject reste dans le graphe, débranché.
   - ArcBody n'est pas touché : il utilise `M_VFXC_SlashArc`.
4. **Instances.** Les 3 MI pointent vers Flame = Toon. Valeurs du brief :

   | MI | Di | Thr | Spread | VScale | TipTaper |
   |---|---|---|---|---|---|
   | Back | −0,24 | 0,26 | 0,5 | 1,0 | 0,05 |
   | Crest | 0 | 0,26 | 0,5 | 1,0 | 0,05 |
   | Front | +0,14 | 0,28 | 0,5 | 1,0 | 0,05 |

   Niagara : hm de Crest remis à 1,45 (asset et `WALLS`), puis refresh. Compilation sans erreur, enregistré.
5. **Contrôle.** Le premier essai remplit les critères : pas de mur plein, pas trop haut. Aucun réglage supplémentaire.
6. **Hauteurs mesurées sur la moitié côté tête** (profil, en cm) :

   | Version | t (s) | Médiane | p90 | Max |
   |---|---|---|---|---|
   | b2d | 0,20 | 94 | 138 | 149 |
   | b2d | 0,30 | 85 | 137 | 145 |
   | b2c, pour comparaison | 0,20 | 57 | 119 | 189 |

# Brief 3/3 : pétales, braises, fumée, brume et lumière (04/12)

Construction : `scripts/unreal/slash_unique_fx.py` (un émetteur par exécution : `FX = …`), réglage de la lumière : `scripts/unreal/slash_light_k.py`. Planche : `planche_brief3.py full slb3`. Sorties : `Test/Slash_Unique/captures_brief3/`.

- **Repère.** Le brief donnait P = 250·r·(cos θ, −sin θ). Vu de dessus, la queue d'ArcBody est en (+X, −Y) et le rendu suit les coordonnées du fichier OBJ : la bonne formule est **(cos θ, +sin θ)**. Tangente arrière = (−sin θ, cos θ).
- **Étape 0.** MI_SlashFlame_Back : Di −0,35, Tile 0,45.
- **Pétales (16).** `M_VFXC_SlashPetal` (masqué, deux faces, atlas 3×2, idx = DynParam.x). Pas de pow 2,2 : la texture est sRGB, l'échantillonnage la linéarise déjà.
- **Braises (18).** `M_VFXC_SlashEmber`, VelocityAligned 5×20 cm. Très petites et sorties du cadre à t = 0,30 (vérifié avec un test de taille ×10, retiré).
- **Fumée (5).** `T_SmokeSoft_A_8x8` importée depuis la bibliothèque (elle n'était pas encore dans Unreal) dans `/Game/VFXCreator/Textures/Bibliotheque/Smoke/`, `MI_SlashSmoke` (parent M_VFXC_FlipbookTranslucide).
- **Brume (1) + lumière.** `M_VFXC_SlashHaze` additif ; dégradé radial fait par un nœud Custom (pow(saturate(1−2|UV−0,5|), 2,5)) au lieu de RadialGradientExponential. Light Renderer sur le même émetteur : la lumière est à la position de la particule (Z 87), pas réglable à part.
- **Lumière.** Le banc est un cube **non éclairé** : aucune lueur possible dessus. Pour juger, j'ai ajouté dans le niveau temporaire (non enregistré) un plan éclairé `BenchDark_FloorLit` (matériau neuf `M_VFXC_BenchDarkLit`, gris 0,06) juste au-dessus du sol du cube, et activé l'ombre du cube.
  - Essais d'échelle K : 20 et 2000 → rien de visible ; 1e5 → lueur beige ; couleur (255,140,60) **linéarisée** (1 ; 0,267 ; 0,042) et K = 2e5 → lueur orange nette, pas blanche (sol ≈ (91,48,28) à t = 0,10). Retenu.
- **Contrôle d'ensemble** (0,10 / 0,30 / 0,47) : aucun élément n'écrase les autres, pas d'essai de baisse.
- **Bilan.** 8 émetteurs, 44 particules (1 + 3 + 16 + 18 + 5 + 1) + 1 lumière. Seed 0 et maxUndilatedFrameTime 0,4 relus, asset enregistré.

# Brief 4 : finition (04/12)

Scripts : `scripts/unreal/slash_finition.py` (réécrit les expressions des modules SetParameters existants, `STEP = 1/2/3`), `scripts/unreal/slash_arcfrac_mat.py` (nœuds A et B), `scripts/unreal/capture_slash_brief4.py`, planche `planche_final.py crop slbf`. Sorties : `Test/Slash_Unique/captures_final/`.

1. **Lisibilité** (une passe) : braises 8×30 cm, out 0,2–0,6, up 0–0,4, émissif ×3 (code du Custom de `M_VFXC_SlashEmber` : ×2 → ×6 ; copie `M_VFXC_SlashEmber_b3`) ; pétales ×1,4 ; fumée opacité 0,85, taille ×1,3. Les braises restent peu visibles.
2. **User.Mirror** (float, 1) : Scale.y des meshes × Mirror ; position, déplacement et tangente des sprites en Y × Mirror (la lumière suit la brume). Test de dessus, Mirror −1 retourné contre Mirror 1 : recouvrement 98 % (t 0,10) et 99,3 % (t 0,30). Le reste : textures des pétales et rotation des sprites non retournées.
3. **User.ArcAngle** (float, 285) : ArcFrac = clamp(ArcAngle/285 ; 0,05 ; 1) dans DynParam.w d'ArcBody et des murs (canal renommé ArcFrac) ; entrée ArcFrac + 2 lignes dans les nœuds A et B (copies `M_VFXC_SlashArc_b3`, `M_VFXC_SlashFlame_b3`) ; u des pétales, braises, fumée × ArcFrac, **et aussi la position de la brume** (sinon elle sortirait de l'arc à 90°). Le t0 des pétales garde le u non réduit (la tête arrive à la même date). Test 180° : arc tracé à 0,13 s, extinction identique.
4. **Traits orange** : ce n'était pas la boîte des bornes mais le fil de fer du volume de post-process BenchDark_PP. `ShowFlag.Bounds 0` ne suffisait pas ; `ShowFlag.Volumes 0` + `ShowFlag.Game 1` (tapés dans la console de l'éditeur) les retirent. Remis à 2 (défaut) après les captures.
5. **Jeu final** : planche, GIF TQ/TOP/PRO, seed 7, Mirror −1, ArcAngle 180, `frames_ref/f_00..f_17` (3/4 recadré, t = j/30). Défauts relus : Seed 0, Mirror 1, ArcAngle 285, maxUndilatedFrameTime 0,4.
