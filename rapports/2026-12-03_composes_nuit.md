# Briques manquantes et composés de la nuit (2026-12-03)

Visuels :
- `previews/final/Composes_nuit.png` (planche) ;
- `previews/final/Composes_nuit.gif` (1,3 Mo) ;
- `previews/final/Briques_nuit.png` (les 3 nouvelles briques).

Construction :
- briques : `scripts/unreal/briques_nuit_build.py`, avec les textures de `scripts/textures_briques_nuit.py` ;
- composés : `scripts/unreal/composes_nuit.py` (itération 3 ; itérations 1 et 2 dans `travail/`) ;
- captures : `scripts/unreal/capture_compose.py`.

## 1. Les 3 briques manquantes (`/Game/VFXCreator/Bricks/`)

Elles viennent de la liste du bilan des cas complexes.

| Brique | Réglages propres | Ce qu'elle fait | Note /5 |
|---|---|---|---|
| `NS_B_RingGrow` | `User.Radius` (+ Color, Scale, LifeTime) | anneau couché qui s'ouvre (courbe en ease-out) et s'efface, suivi d'un anneau d'écho plus fin ; le rayon est relu à chaque image | 3,8 |
| `NS_B_LightColumn` | `User.Height`, `User.Width` | colonne cylindrique (toujours verticale, tournée vers la caméra) : halo large + cœur, dégradé vertical, stries qui montent ; s'ouvre en 0,15 s et s'éteint sur les 40 derniers % | 3,6 |
| `NS_B_DarkSmoke` | `User.Density` (1 = 14 bouffées/s) | fumée sombre qui monte, en boucle ; copie de la fumée de `NS_T_Fire_v2` (matériau du pack sA, lecture seule) recolorée | 3,0 |

Itérations :
- **Anneau** : bon dès le premier essai.
- **Colonne** :
  1. trop blanche, avec un point parasite en haut (la texture boucle sur le bas, qui est brillant) ;
  2. intensité divisée par 2, texture en `Clamp` (réglage de la texture, pas du projet).
- **Fumée** :
  1. petite et grise : le module `InitializeParticle001` du pack écrasait la couleur ;
  2. sprites 3,5 fois plus grands, couleur forcée dans les deux modules d'initialisation ;
  3. vitesse de montée plus forte.
- **Limite de la fumée** : elle reste peu opaque. Sur le fond brun du banc, elle se lit à peine seule ; elle se voit bien au-dessus d'un feu.

## 2. Test « effet créé correctement » dans les Blueprints

Chaque apparition (`SpawnSystemAtLocation`) est maintenant suivie d'un **IsValid** :
- **effet créé** : on règle ses paramètres (Color, Scale, LifeTime et les réglages propres) ;
- **effet non créé** (culling hors champ, asset manquant) : le Blueprint affiche et journalise `VFXC : effet non cree : <nom du système>` pendant 5 s, puis continue.

Chaque désactivation est protégée de la même façon. Il n'y a donc plus d'erreur « Accessed None » quand un effet est supprimé à l'apparition.

Comment c'est construit : dans le langage de graphe, une branche termine le flux. Chaque test est donc placé dans un nœud **Sequence**, avec le test et les réglages sur `then_0` et la suite du déroulé sur `then_1`. Le script plie automatiquement le déroulé en Sequences imbriquées.

Contrôle :
- les 5 Blueprints compilent sans erreur ni avertissement (`warnings_as_errors`) ;
- dans le journal des captures, aucun message « effet non cree » ni « Accessed None ».

Je n'ai pas encore repris les anciens composés (boule de feu, soin, portail…) avec ce test.

## 3. Les 5 composés (`/Game/VFXCreator/Composed/`)

Réglages communs : `Couleur` et `Echelle`. S'y ajoutent selon le composé `CouleurBrume`, `CouleurFumee`, `CouleurEau`, `CouleurAnneau` et `Cible1` à `Cible3`.

| Composé | Déroulé | Systèmes | Note /5 |
|---|---|---|---|
| `BP_VFXC_ChainLightning` | éclair du ciel v4B sur l'acteur, flash, anneau, étincelles ; puis toutes les 0,12 s un arc v4A vers la cible suivante, avec flash, anneau et étincelles à chaque cible ; brume légère | 17 | 3,6 |
| `BP_VFXC_Campfire` (en boucle) | feu v4B (avec ses braises), halo au sol qui palpite, fumée sombre au-dessus des flammes | 3 | 4,0 |
| `BP_VFXC_Summon` | cercle magique, halo, anneau qui s'ouvre, braises ; à 0,45 s un deuxième anneau ; à 0,9 s colonne de lumière, éclat, grand anneau, bouffée de fumée sombre | 9 | 3,7 |
| `BP_VFXC_WaterImpact` | flash bleu, anneau, onde, plouf cuit (eau B2) ; à 0,15 s un deuxième anneau, bruine | 6 | 3,9 |
| `BP_VFXC_FireExplosion` | flash, boule Flux, anneau orange, débris 3D, étincelles ; à 0,2 s trois petits feux v4B et une marque au sol ; à 0,4 s fumée sombre dense ; les feux s'éteignent vers 2,8 s | 10 | 3,8 |

Itérations des composés :
1. Premier jet.
   - Explosion : la boule Flux masquait tout et l'anneau était brûlé.
   - Feu de camp : le halo formait un grand nuage orange et les braises « montantes » de grosses billes blanches.
   - Invocation : colonne trop fine.
   - Eau : anneaux surexposés.
2. Corrections :
   - boule Flux à 0,9 et petits feux 0,5 à 0,75 ;
   - `CouleurAnneau` séparée (eau, explosion) ;
   - halo du feu de camp réduit (rayon 140, intensité 0,5) ;
   - colonne de 320 cm ;
   - fumées plus denses ;
   - arcs plus épais.
3. Corrections :
   - feu de camp sans `NS_B_Rising` (les braises du feu v4B suffisent) ;
   - chaîne : éclair à 1,3, arcs qui durent 0,4 s, flashs plus forts.

Ce qui reste faible :
- **Chaîne** : les arcs v4A restent fins à 10 m. L'éclair du ciel est la même forme à chaque fois (une seule cuisson v4B).
- **Invocation** : le cercle et le halo restent environ 1 s après leur désactivation (leurs particules finissent leur vie). La bouffée de fumée sombre se voit peu.
- **Explosion** : la boule Flux, très « cartoon », jure un peu avec les flammes v4B réalistes.
- **Eau** : le plouf cuit reste un panneau plat ; il casse si la caméra monte (voir le rapport eau).

## 4. Méthode de capture des composés

Un Blueprint ne joue son déroulé qu'en jeu (BeginPlay). Méthode :
1. poser le Blueprint sur le banc ;
2. lancer Simulate depuis un script (l'outil `StartPIE` n'est pas appelable directement par le MCP ; il l'est depuis `execute_tool_script`) ;
3. enchaîner 14 à 20 captures.

Le temps de jeu avance pendant chaque capture, car `maxUndilatedFrameTime` est limité à 0,03 ou 0,06 sur le niveau temporaire (non enregistré). Les instants ne sont donc pas exacts : les planches donnent des **numéros de capture**, environ 0,1 à 0,25 s de jeu chacune.

Piège trouvé : le filtre par nom de `find_actors` ne trouve pas les Blueprints posés. Lors du premier essai, une explosion de test est restée sur le banc et s'est superposée aux captures suivantes. Corrigé (tri sur le chemin de l'acteur) ; ces captures sont refaites (préfixes `k1*`).

## Coûts (au pic, estimés)

| Composé | Systèmes | Particules au pic | Lumières |
|---|---|---|---|
| Chaîne d'éclairs | 17 | ≈ 250 | 4 brèves |
| Feu de camp | 3 | ≈ 70 en continu | 0 |
| Invocation | 9 | ≈ 200 | 1 brève |
| Impact d'eau | 6 | ≈ 150 + texture 8×8 | 1 brève |
| Explosion de feu | 10 | ≈ 300 | 1 brève |

Aucun ne simule en jeu : tout est procédural léger ou rejoue des simulations précalculées.
