# Eau procédurale — piste A (membrane calculée) et piste B (simulation cuite en flipbook)

Date : 3 décembre 2026. Projet : VFX_Lab (Unreal 5.8). Brief : deux pistes, deux exemples chacune (petite éclaboussure, gros plouf).

**État : pistes A et B terminées, comparées au même cadrage. Verdict en fin de rapport.**

## Piste A — membrane calculée, temps réel

### Principe

Pas de couronne. Le geste est continu :

1. Une nappe d'eau monte à l'impact. Ce sont 2 anneaux de rubans de 24 points + 1 point de fermeture. Leur trajectoire est balistique exacte (vitesse radiale `User.SplashVr`, vitesse verticale `User.SplashVz`).
2. À `User.TearTime`, la nappe se déchire en 48 gouttelettes. Elles naissent à la position et à la vitesse calculées de la nappe à cet instant, étirées dans le sens de la vitesse.
3. Chaque goutte laisse une ride là où elle touche le sol. Le point et l'instant d'impact sont calculés à la naissance, sans collision ni événement.
4. Une flaque s'étale puis s'efface (2,8 s).
5. La bruine et les ondes de v3 sont gardées. La bruine est retardée et plus discrète, pour ne pas masquer la nappe.

### Assets

| Asset | Rôle | Réglages |
|---|---|---|
| `/Game/VFXCreator/Templates/Flux/NS_T_Water_v4` | gabarit | Scale 1, SplashVr 260, SplashVz 430, TearTime 0,3 |
| `/Game/VFXCreator/Generated/Water/NS_Water_A1_Petite` | A1 petite éclaboussure | Scale 0,5, SplashVr 230, SplashVz 380, TearTime 0,2 |
| `/Game/VFXCreator/Generated/Water/NS_Water_A2_Plouf` | A2 gros plouf | Scale 1,5, SplashVr 300, SplashVz 560, TearTime 0,42 |

- Script de construction : `scripts/unreal/eau_v4_build.py`. Il contient maintenant les retouches faites après coup : couleur de la membrane, position et durée de la flaque, bruine.
- NS_T_Water_v3 est conservé tel quel.

### Aperçus

- `previews/final/Water_A_membrane.gif` : A1 et A2, côté et 3/4, côte à côte (GIF léger, 4 Mo).
- `previews/final/Water_A1_petite_cote.gif` / `_34.gif`, `Water_A2_plouf_cote.gif` / `_34.gif`, avec leurs planches `.png` (GIF pleine taille, 16 à 19 Mo).

### Coût (piste A)

| | A1 petite | A2 plouf |
|---|---|---|
| Emitters | 9 | 9 |
| Simulation | CPU (les 9) | CPU (les 9) |
| Particules au pic | ≤ 135 | ≤ 135 |
| Texture propre | aucune (matériaux existants) | aucune |
| Vue sous plusieurs angles | oui (vraie 3D) | oui (vraie 3D) |

- **Compté, pas mesuré** : 135 est la somme des salves (bruine 9, onde 1, onde2 1, reflet 1, membrane 25 + 25, gouttelettes 48, rides 24, flaque 1). Chaque emitter fait une seule salve. Le pic réel est donc au plus 135, sous le budget de 250.
- Les outils MCP n'exposent pas le compteur de particules en jeu : je n'ai pas pu mesurer le pic en direct.
- Le coût CPU en millisecondes n'a pas été mesuré.

### Limites constatées (piste A)

- La nappe vit peu de temps. Elle se voit surtout sur 3 ou 4 images, et mieux sur A2 que sur A1, où elle est petite.
- Les grandes ondes de v3 restent larges par rapport à la petite éclaboussure.
- Les icônes de l'éditeur (acteur, flèche) apparaissent dans les captures.
- La flaque est un disque clair. Elle ne réagit pas au décor.

## Piste B — simulation lourde dans l'éditeur, cuite en flipbook, rejouée par un NS léger

### Niagara Fluids : ce qui a marché, ce qui a bloqué

- **Réglage du projet modifié par PB** (pas par moi) : `VFX_Lab/Config/DefaultEngine.ini`, ligne 4, `r.GenerateMeshDistanceFields=True`, puis redémarrage. Les scripts GPU des fluides compilent depuis.
- Copies de test dans `/Game/VFXCreator/Tests/Fluids/` : `NS_Test_FlipHose`, `NS_Test_FlipPool`, `NS_Test_FlipSplashWH`, `NS_Test_FlipHoseDry`. Copies de travail : `/Game/VFXCreator/Generated/Water/Fluids/NS_Fluid_B1_Sim` (et `NS_Fluid2D_B_Sim`).
- Les modèles **Hose** (jet) et **Pool** (bassin, paramètre User « Water Height ») s'affichent et simulent.
- Le modèle **Grid3D_Flip_Splash ne rend rien**, même après la compilation.
- Les outils MCP ne lisent pas la pile de l'emitter FLIP (« Script not found in stack reference ») : impossible de façonner une éclaboussure (source, vitesse d'impact, collision) par script. Seuls les paramètres User exposés sont réglables, et ils ne suffisent pas.
- **Décision** : pour B, une simulation de particules dense à la place de FLIP (l'autre option du brief).

### Simulation dense utilisée

- `/Game/VFXCreator/Bake/NS_Bake_Water` (script `scripts/unreal/bake_eau_build.py`), copies `NS_Bake_Water_B1` (Scale 0,5) et `NS_Bake_Water_B2` (Scale 1,5).
- 3 emitters CPU, 3 700 particules, éditeur seulement :
  - Nappe : couronne de 2 400 gouttes, vitesse radiale presque constante, hauteur d'éjection étalée ;
  - Gerbe : 800 gouttes fines, rapides et plates ;
  - Jet central (Worthington) : 500 gouttes, parti un peu après l'impact.
- Gravité, rebond amorti sur un sol calculé (z = 0), pas de collision de scène.

### Cuisson (sans Niagara Baker, qui n'a pas d'outil MCP)

1. Banc sombre dans le niveau temporaire (`/Temp/Untitled_1`) : sol et murs sombres, brouillard masqué, exposition fixe.
2. Temps exact par image : avant chaque apparition, `warmupTime = t` et `warmupTickDelta = 1/60` sur l'asset système. Le seul réglage du pas de temps ne donnait pas des images régulières.
3. 64 captures de côté par exemple, puis `scripts/cuire_atlas.py` : masque = image moins fond, cadre commun, atlas 8×8 de 2048 px.
4. `scripts/atlas_rgba.py` : masque copié dans l'alpha et seuil de noir à 16 (supprime le bruit du fond).
5. Import dans `/Game/VFXCreator/Textures/Nuit/` : `T_Water_B1_Flipbook_8x8_v2`, `T_Water_B2_Flipbook_8x8_v2` (linéaire, groupe Effects, sans streaming).

Deux erreurs corrigées en route, à retenir :

- Le matériau `M_VFXC_Erosion` lit le masque dans l'**alpha** : un PNG gris importé donne un alpha plein, et le sprite apparaît comme un rectangle.
- Une texture fraîchement importée est **streamée** : les captures montrent une mip floue. D'où « Never Stream » sur les atlas.

Les premières versions des atlas (`_8x8`, `_8x8_RGBA`) sont conservées.

### NS légers (jeu)

| Asset | Contenu |
|---|---|
| `/Game/VFXCreator/Generated/Water/NS_Water_B1_Petite` | copie de A1, sans membrane, gouttelettes ni rides ; 1 sprite joue le flipbook (64 images, 1,6 s) |
| `/Game/VFXCreator/Generated/Water/NS_Water_B2_Plouf` | copie de A2, même principe (2,1 s) |

- Gardés de A : bruine, onde, onde2, reflet, flaque.
- Matériaux : `MI_Water_B1_Flipbook_8x8`, `MI_Water_B2_Flipbook_8x8`.
- Script : `scripts/unreal/eau_b_build.py` (sprite sans rotation, module SubUV classique « Number Of Frames » = 64).
- **Le flipbook ne vaut que pour un angle de vue.** Le sprite fait toujours face à la caméra, mais l'image cuite est une vue de côté. En vue 3/4 plongeante, la couronne devient un panneau plat qui flotte, avec un bord supérieur net.

## Comparaison A contre B

Même banc, même cadrage, même instant pour chaque colonne.

- Planche : `previews/final/Eau_comparaison_A_B.png` (lignes : petite, gros plouf ; colonnes : A, B ; 4 moments de côté plus une vue 3/4).
- GIF : `previews/final/Eau_AB_petite.gif` (2,7 Mo) et `previews/final/Eau_AB_plouf.gif` (2,9 Mo). Colonnes : A côté, B côté, A 3/4, B 3/4.

### Coûts

| | A1 | B1 | A2 | B2 |
|---|---|---|---|---|
| Emitters (tous CPU) | 9 | 6 | 9 | 6 |
| Particules au pic (compté) | ≤ 135 | 14 | ≤ 135 | 14 |
| Texture propre | aucune | atlas 2048², PNG 1,1 Mo | aucune | atlas 2048², PNG 0,5 Mo |
| .uasset de la texture | — | 0,7 Mo | — | 0,35 Mo |
| Mémoire GPU de la texture (estimée) | — | environ 5,3 Mo (BC3 + mips) | — | environ 5,3 Mo |
| Bon sous tous les angles | oui | non (côté seulement) | oui | non |

- B : 1 sprite flipbook, bruine 9, onde, onde2 et reflet 1 chacun, flaque 1, soit 14 particules et 6 emitters.
- La mémoire GPU est calculée (2048² en BC3 avec mips), pas mesurée.
- Piste d'économie non faite : atlas 1024² (÷ 4) ou compression « Alpha » seule (÷ 2).

### Verdict

- **Densité** : B gagne nettement. Des milliers de gouttes, une vraie couronne et, sur le gros plouf, un jet central bien lisible. A paraît clairsemé à côté.
- **Forme** : A garde un geste plus organique, une nappe qui se déchire. La couronne de B ressemble un peu à un panier régulier, et B1 n'a pas de jet visible.
- **Angle** : A tient sous tous les angles. B casse dès que la caméra monte (panneau plat, bord net).
- **Coût** : B est dix fois plus léger en particules, mais il porte une texture de plusieurs Mo en mémoire.
- **Recommandation** :
  - caméra fixe ou de côté (plateforme, vue latérale, cinématique) : B ;
  - caméra libre ou vue de dessus : A ;
  - à essayer ensuite : un hybride, avec le flipbook B pour la couronne côté caméra, plus les gouttelettes 3D et les rides de A pour la profondeur, ou plusieurs flipbooks croisés.
- Les deux NS sont prêts dans le projet. Aucun n'a remplacé `NS_T_Water_v3` ni v4.
