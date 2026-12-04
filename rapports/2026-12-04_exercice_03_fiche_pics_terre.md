# Exercice 03 : sort de pics de terre (fiche de process, avant construction)

4 décembre 2026. Rien n'est construit : cette fiche attend la validation de PB.
Livrable prévu : un seul système `NS_C_EarthSpikes` dans `/Game/VFXCreator/Test/Exercice_03/`.

## 1. Décomposition idéale

| # | Phase | Élément | Rôle |
|---|---|---|---|
| 1 | Anticipation (0 à 0,5 s) | Fissures au sol qui s'ouvrent en étoile | dire « ça va sortir d'ici » |
| 2 | | Lueur dans les fissures, qui monte | tension, couleur du sort |
| 3 | | Cailloux qui sautillent, poussière fine au ras du sol | tremblement visible |
| 4 | | Secousse de caméra | ressenti (hors Niagara) |
| 5 | Jaillissement (0,5 à 0,7 s) | Cercle de 8 à 12 pics en vrais meshes, inclinés de 15 à 30° vers l'extérieur, sortis en décalé, avec un léger dépassement de taille | l'instant fort |
| 6 | | Petits pics et éclats secondaires entre les grands | casser la régularité du cercle |
| 7 | | Débris de roche projetés, avec rebond au sol | poids |
| 8 | | Bouffée de poussière à la base de chaque pic, plus un anneau de poussière qui s'étale | impact |
| 9 | Tenue (0,7 à 1,6 s) | Pics immobiles, poussière qui retombe, lueur qui s'éteint | lecture de la forme |
| 10 | Fin (1,6 à 2,2 s) | Pics qui rentrent dans le sol (ou qui s'effritent) avec un peu de poussière | sortie propre |
| 11 | Trace | Marque de sol fissurée qui s'efface après la fin | persistance |
| 12 | Son | grondement à l'anticipation, craquement sec au jaillissement, éboulis à la fin | hors Niagara |

## 2. Ce que font les packs (lecture seule)

- **FX RPG Effects, `NS_Warrior_EarthCrack`** : la référence la plus proche. Fissure = sprite couché (`M_Earth_Crack`, révélée par paramètre dynamique). Pics = mesh `SM_EarthSpike` en 3 émetteurs de tailles (petit, moyen, gros), placés en `CylinderLocation`, orientation initiale, puis **montée par la vitesse** (AddVelocity + ScaleVelocity qui freine) : les pics sortent du sol par translation, pas par agrandissement. Plus 3 émetteurs d'étincelles étirées.
- **FX RPG Effects, `NS_Warrior_EarthSlam`** : un seul mesh de dalles (`SM_EarthSlam`) qui grandit (ScaleMeshSize) et se dissout par paramètre dynamique.
- **sA Megapack, `NS_Thorns_1` / `NS_Thorn_2`** : un mesh de bouquet d'épines qui grandit, une fumée en flipbook 8×8, une lueur, et des blocs en sprites avec gravité et collision.
- Conclusion : la méthode à reprendre est celle d'EarthCrack (vrais meshes, montée par translation, plusieurs tailles). Aucun pack ne fait l'anticipation, l'inclinaison vers l'extérieur ni la rentrée.
- Fiches de méthode relues (livrées le 04/12, après la première version de cette fiche) : `methodes_vfx/08_roche_terre.md`, `07_glace.md` (pics qui surgissent), `16_decals_sol.md`, `00_principes_communs.md`. Ce qu'elles changent est intégré ci-dessous et résumé en 3 bis.

## 3. Meilleur outil par élément

| Élément | Outil retenu | Réglages prévus |
|---|---|---|
| Fissures (1, 11) | quad couché `0_Meshes3D/Plan/SM_VFX_Plane_Generic_Quad` + masque de fissures Python (voir 5 bis) | révélation du centre vers le bord (paramètre dynamique), lueur orange dans les fissures, reste après les pics puis s'efface ; sert aussi de marque au sol. Le mesh `SM_VFX_Ground_Crack_Round` est l'option de secours (il porte sa propre texture de pack, moins contrôlable) |
| Lueur (2) | `NS_B_GroundGlow_Flux` (halo couché, 3,0) | Radius = User.Radius, Intensity montante 0 à 0,5 s, puis extinction ; plus la lueur dans le matériau des fissures (canal émissif) |
| Tremblement (3) | `NS_B_Debris_Mesh_Proc` (3,3) avec `SM_VFX_Rock_Debris_Pebble` | Count 15, Force faible (petits sauts), LifeTime 0,5 |
| Pics (5) | **3 meshes de pics faits dans Blender (bpy)** `SM_VFX_Spike_Rock_Angular_A/B/C` (voir 5 bis) ; secours : `SM_VFX_Spike_Rock_Pillar` | 10 pics en cercle de 3 m, inclinaison 20° ± 8° vers l'extérieur, taille 0,8 à 1,3, rotation propre aléatoire, mouvement violent décrit en 4 bis, départs décalés d'1 à 2 frames (0,02 à 0,04 s) |
| Petits pics (6) | mêmes 3 meshes, 2ᵉ émetteur | 8 pics à 0,35 à 0,5 d'échelle, entre et devant les grands |
| Éclats anguleux au sol (6) | `SM_VFX_Spike_Shard_Thin` et `SM_VFX_Rock_Debris_Mass` (10 tris) | une vingtaine d'éclats posés ou à peine projetés au pied des pics, au pic de l'effet |
| Débris (7) | `NS_B_Debris_Mesh_Proc` (collision active) avec `SM_VFX_Rock_Debris_Chunk`, `_Slab`, `_Mass` | Count 30, vers le haut et l'extérieur, **accélération vers le bas ajoutée** (la gravité seule fait flotter), rebond, **taille vers 0 en fin de vie**, LifeTime 0,8 à 1,4 |
| Poussière (8) | `NS_T_Dust_Flux` (3,6) à la base des pics, plus `NS_T_Smoke_Flux` (4,2) pour la bouffée | **posée au sol**, couleur terre plus sombre que le sol, Drag fort, durées variées de 1 à 2 s (elle dure plus que le reste), translucide (pas d'additif, règle du banc désert) |
| Onde de choc (8) | **mesh à bord déchiqueté** `0_Meshes3D/Anneau/SM_VFX_Ring_Splash_Jagged`, à la place de l'anneau rond `NS_B_RingGrow_Proc` | très courte (0,15 s), couleur poussière ; la fiche roche demande des formes anguleuses, pas les anneaux ronds de l'impact |
| Rentrée (10) | émetteur des pics lui-même | les pics **redescendent par translation**, sans rétrécir (rétrécir fait mou, fiche glace) ; petite bouffée `NS_T_Dust_Flux` et quelques éclats à la base |
| Matière des pics | **à créer** : `M_VFXC_RockCel` | roche stylisée en **2 à 3 paliers d'ombre plats**, **arêtes claires**, base assombrie, paramètre dynamique pour le fondu et la future dissolution |
| Lueur des fissures (2) | dans le matériau des fissures | émissif tiré du masque de fissure contrasté, intensité pilotée par l'alpha (paramètre dynamique) |

Matériaux et meshes : uniquement des copies de `Templates/0_Meshes3D/`, jamais les assets des packs.

## 3 bis. Ce que la bibliothèque de méthodes a changé

- Pics : squash & stretch à la sortie, en plus de la translation (fiche glace).
- Débris : accélération ajoutée et taille vers 0 en fin de vie (piège « débris qui flottent »).
- Poussière : au sol, couleur terre, Drag fort, plus longue que le reste (piège « poussière qui ressemble à de la fumée »).
- Nouvel élément : éclats anguleux au pied des pics.
- Onde de choc : anneau déchiqueté au lieu de l'anneau rond.
- Fin : redescente sans rétrécissement ; l'effondrement (pics qui basculent et cassent en débris) devient une 3ᵉ option possible sans brique de dissolution.
- Marque au sol : la fiche décals confirme qu'un mesh couché n'est pas un décal. Je garde un plan couché avec masque de fissures pour cet exercice (sol plat du banc), le vrai décal reste un chantier à part.

## 4 bis. Mouvement des pics (demande de PB : de la violence, pas une simple translation)

Le mouvement n'est pas fait par une vitesse : la hauteur de chaque pic est une courbe écrite dans le script de mise à jour (âge du pic → décalage en Z, plus échelle en Z). Courbe par pic, décalée de 0,02 à 0,04 s d'un pic à l'autre :

| Temps (après le départ du pic) | Ce qui se passe | Forme de la courbe |
|---|---|---|
| 0 à 0,03 s | frémissement sous le sol : le bout pointe à peine, petite vibration | quasi immobile, bruit de 2 à 3 cm |
| 0,03 à 0,11 s | **sortie explosive** : accélération croissante, le pic s'étire en Z (×1,25) | accélération forte (courbe en puissance 3), vitesse maximale à la fin |
| 0,11 à 0,14 s | **dépassement** de 8 à 12 % au-dessus de la hauteur finale | décélération très courte |
| 0,14 s | **blocage net** : le pic redescend d'un coup à sa hauteur, se tasse (×0,85 en Z, ×1,1 en largeur) | coupure sèche, pas d'amorti mou |
| 0,14 à 0,22 s | secousse résiduelle : 2 ou 3 oscillations de 3 cm, qui s'éteignent ; échelle qui revient à 1 | oscillation amortie |
| tenue | immobile, très léger tremblement à la fin de la tenue (annonce du retour) | plat |
| retour, 0 à 0,08 s | **décollement** : le pic remonte de 3 à 5 cm (anticipation) | lent |
| retour, 0,08 à 0,35 s | **aspiré dans le sol** : départ lent puis accélération jusqu'à disparaître, petite vibration, poussière et éclats à la base | accélération (puissance 2 à 3) |

L'impact du blocage déclenche au même instant la bouffée de poussière, les éclats et les débris de ce pic (pas un départ global unique) : c'est ce qui donne le poids.

## 4. Écart entre l'idéal et le faisable

- **Secousse de caméra** : impossible dans un NS. Elle se fait côté jeu (Camera Shake déclenché avec le sort). Je ne la fais pas ; je compense par les cailloux qui sautillent.
- **Effritement des pics** : la brique de dissolution de mesh n'existe pas (audit du 04/12). Je propose par défaut la **rentrée dans le sol**, faisable avec ce qui existe. L'effritement demande de créer cette brique d'abord (plus long, plus risqué).
- **Matière de roche** : aucune en Templates. Il faut créer `M_VFXC_RockCel`.
- **Marque au sol** : `NS_B_GroundMark_Flux` est un sprite couché noté 2,8, pas un décal. Je le remplace par un plan couché avec un masque de fissures Python, qui reste et s'efface. Il est net sur un sol plat ; sur une pente il flotterait ou s'enfoncerait (un vrai décal reste à faire, hors exercice).
- **Pics du pack** : `SM_VFX_Spike_Rock_Pillar` (42 tris, pivot à 52 cm du bas) est trop sommaire pour le style anime semi-réaliste ; je fais 3 pics sculptés dans Blender (en ligne de commande) avec pivot à la base, et le garde en secours.
- **Son** : hors Niagara. Je peux donner les repères de temps pour le son, pas le son lui-même.

## 5. Fiche technique

- **Nom** : `NS_C_EarthSpikes`, dans `Test/Exercice_03/`.
- **Type** : effet ponctuel, joué une fois, durée environ 2,2 s, plus 0,8 s d'effacement de la marque au sol.
- **Style** : stylisé, couleurs plus sombres et saturées que le sol, matières translucides ou opaques (pas d'additif).
- **Émetteurs (10)** : Fissures, Lueur, Cailloux, Pics, PetitsPics, Éclats, Débris, Poussière, Bouffée, Onde.
- **Paramètres User** :
  - `User.Radius` (300 cm), rayon du cercle ;
  - `User.SpikeCount` (10) ;
  - `User.SpikeHeight` (1,0), échelle des pics ;
  - `User.Tilt` (20°), inclinaison vers l'extérieur ;
  - `User.HoldTime` (0,9 s), tenue ;
  - `User.RockColor` (brun gris) et `User.Color` (lueur des fissures) ;
  - `User.Scale`, `User.LifeTime`.
- **Coût** : environ 20 meshes de pics (150 à 300 tris), 45 débris légers, une centaine de sprites de poussière. Pas de simulation, pas de GPU nécessaire.
- **Lisible sous tous les angles** : pics et débris en vrais meshes ; captures de contrôle de face, de profil, de dessus et en 3/4 sur le banc. La fissure est plate : de profil, ce sont la lueur et la poussière qui portent l'anticipation.
- **Pièges connus appliqués** : passe de recompilation forcée après chaque émetteur ajouté (coupure puis remise de SpawnBurst), `bRequiresPersistentIDs` pour le placement en cercle par UniqueID, paramètre dynamique écrit explicitement, OBJ éventuels importés en miroir.

## 5 bis. Production des assets (meshes, textures, matériaux)

Règles suivies : Blender 5.1 en ligne de commande (autorisé par PB le 04/12) pour les meshes, Python procédural pour ce qui doit être contrôlé ou animé, Flux seulement pour une image fixe, réutilisation de la bibliothèque avant toute création, aucune modification des packs. Tout ce qui est créé va dans `/Game/VFXCreator/` (meshes dans `Templates/0_Meshes3D/`, textures et matériaux dans `Textures/` et `Materials/`), avec le fichier source dans le dossier du projet.

### Style visé
Anime semi-réaliste : grands plans taillés et arêtes nettes (pas de rocher arrondi de dessin animé, pas de scan photo), ombrage en 3 paliers plats avec une transition courte (pas un aplat cartoon), une texture peinte discrète qui casse les aplats, arêtes éclaircies, creux et base sombres. Brun gris légèrement chaud, plus sombre que le sol du banc ; lueur orange seulement dans les fissures et au pied des pics pendant la sortie.

### Meshes 3D
| Asset | Origine | Fabrication | Taille | Matériau |
|---|---|---|---|---|
| `SM_VFX_Spike_Rock_Angular_A/B/C` (nouveaux) | **Blender 5.1 en ligne de commande** (`blender.exe -b -P scripts/blender/pics_roche.py`), export FBX | prisme irrégulier de 5 à 7 faces effilé vers une pointe décentrée, 3 ou 4 étages avec légère torsion et coude ; 1 ou 2 plans de cassure en biais près de la pointe (bisect) ; **biseau** (modificateur Bevel limité à l'angle, 1 segment) pour des arêtes qui attrapent la lumière ; normales dures. **UV propres** : dépliage par coutures sur une arête verticale, U autour du pic, V de la base (0) à la pointe (1). **Couleur de sommet** : R = arêtes (masque de biseau), G = creux (occlusion cuite), pour éclaircir les arêtes et assombrir les creux dans le matériau. Pivot à la base. FBX : pas de miroir Y ni de V inversé comme avec l'OBJ (à vérifier au premier import) | 200 à 400 tris chacun, environ 60 × 60 × 200 cm | `M_VFXC_RockCel` |
| `SM_VFX_Spike_Rock_Angular_A_Frag` (option, pour un futur effondrement) | Blender, même script | le pic A découpé en 5 à 8 morceaux par plans aléatoires (fracture simple par bisect, fermée), chaque morceau exporté avec son pivot | 50 à 100 tris par morceau | `MI_VFXC_RockCel_Debris` |
| `SM_VFX_Spike_Rock_Pillar` | 0_Meshes3D (copie FX RPG) | aucune ; secours si les meshes Python ne passent pas | 42 tris | `M_VFXC_RockCel` |
| Débris : `SM_VFX_Rock_Debris_Chunk`, `_Slab`, `_Mass`, `_Pebble` | 0_Meshes3D (copies sA, FX RPG, SoftTofu) | aucune ; matériau surchargé | 10 à 176 tris | `MI_VFXC_RockCel_Debris` |
| Éclats : `SM_VFX_Spike_Shard_Thin` | 0_Meshes3D (copie SoftTofu) | aucune | 223 tris | `MI_VFXC_RockCel_Debris` |
| Onde : `SM_VFX_Ring_Splash_Jagged` | 0_Meshes3D (copie Advanced Magic FX 13) | aucune | 320 tris | `M_VFXC_DustRing` |
| Sol : `SM_VFX_Plane_Generic_Quad` | 0_Meshes3D | aucune | 2 tris | `M_VFXC_GroundCrack` |

Les 3 pics Python rejoignent la bibliothèque `0_Meshes3D/Pointe/` et l'inventaire `inventaire/meshes3d.md`.

### Textures et images
| Asset | Origine | Fabrication | Résolution | Utilisé par |
|---|---|---|---|---|
| `T_RockPaint_A` (nouvelle) | **Flux** (ComfyUI), car image fixe | « roche peinte à la main, grands plans, style anime, vue de face, sans ombre portée », puis Python : passage en niveaux de gris, rendu raccordable (tileable) par décalage et fondu des bords, contraste réduit. Une **normal map** `T_RockPaint_A_N` dérivée en Python de cette image, très douce | 512 × 512 (couleur et normale) | `M_VFXC_RockCel` |
| `T_GroundCrack_A` (nouvelle) | **Python** (Voronoi radial) | R = fissures (traits fins qui partent du centre, plus larges au centre), G = distance au centre (sert à la révélation du centre vers le bord), B = intérieur des fissures (lueur). 3 variantes générées, la meilleure retenue | 1024 × 1024 | `M_VFXC_GroundCrack` |
| `T_Dust_A_6x6` | bibliothèque de textures, lot 1 (noté 4,75), **pas encore importé** dans Unreal : je l'importe | aucune | 1024 × 1024, 36 images | poussière au sol (instance de `MI_Dust_Flux` ou nouvelle instance) |
| Fumée de la bouffée | `MI_Smoke_Flux` (du template `NS_T_Smoke_Flux`, 4,2) | aucune, teinte terre par la couleur de particule | existante | bouffée |
| Lueur | texture du halo de `NS_B_GroundGlow_Flux` | aucune | existante | halo orange |

Pas de texture de pack utilisée directement. Les textures de roche des packs (`T_Stone`, `T_Stone_N` de FX RPG, `T_Rock2x2` de SoftTofu) sont regardées en lecture seule, uniquement comme comparaison.

### Matériaux
| Matériau | Type | Ce qu'il fait |
|---|---|---|
| `M_VFXC_RockCel` (nouveau) | opaque masqué, non éclairé, deux faces non | éclairage simulé : normale du mesh (et normale peinte) · direction de lumière fixe → 3 paliers à transition courte ; arêtes éclaircies (facettes de biseau plus claires) ; base assombrie par le V ; lueur orange au pied pendant la sortie ; `T_RockPaint_A` en détail. Paramètre dynamique : x = lueur du pied, y = fondu, z = réservé à une future dissolution. Couleur par `User.RockColor` |
| `MI_VFXC_RockCel_Debris` | instance du précédent | même rendu, sans dégradé de base ni couleur de sommet (les débris des packs n'en ont pas) |
| `M_VFXC_GroundCrack` (nouveau) | translucide, non éclairé | fissures sombres + lueur orange (B) ; révélation par x, intensité de lueur par y, fondu final par z |
| `M_VFXC_DustRing` (nouveau, simple) | translucide, non éclairé | couleur poussière, fondu par l'âge, sans texture (dégradé calculé) |

Paramètre dynamique écrit explicitement dans chaque émetteur (piège connu).

## 6. Décisions de PB et risque

Réponses de PB (04/12) : les pics rentrent dans le sol, avec un mouvement violent (section 4 bis) ; roche brun gris, lueur orange, style anime semi-réaliste ; cercle de 3 m de rayon.

**Risque : moyen.** Les points nouveaux sont les 3 meshes Blender (premier usage dans le projet), la texture Flux de roche, le matériau `M_VFXC_RockCel` et la courbe de mouvement. Chacun a une solution de secours (mesh du pack, pas de texture peinte, translation simple).

Ordre de fabrication prévu : assets d'abord (meshes, textures, matériaux, avec une planche de contrôle à valider), puis le système.
