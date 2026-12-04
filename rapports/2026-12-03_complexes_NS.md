# Complexes en un seul NS : pilote NS_C_Explosion (2026-12-03)

Demande de PB (11 h 33) : le livrable d'un effet complexe est un seul NS qui assemble plusieurs émetteurs de briques et de templates, avec leur timing interne. Convention : `Templates/3_Complexes/NS_C_<Nom>`, sans suffixe de méthode.

État : **pilote terminé**. `NS_C_Explosion` est enregistré, compile sans erreur ni avertissement, et se joue en Simulate sans erreur.

Aperçus :
- `previews/composes/Explosion_NS_C.png` : planche titrée sur 11 instants, de 0 à 2,9 s.
- `previews/composes/Explosion_NS_C.gif` : les trois effets côte à côte.
- La première version (avant la retouche des étincelles et de la couleur) est gardée dans `travail/explosion/Explosion_NS_C_v1.png/.gif`.

## Le résultat

`/Game/VFXCreator/Templates/3_Complexes/NS_C_Explosion` : 11 émetteurs copiés des briques et templates retenus.

| Émetteur | Source (objet interne) | Facteur de durée | Fenêtre à LifeTime = 1,2 s |
|---|---|---|---|
| Flash | `NS_B_Flash_Proc` (`Lueur_0`) | 0,125 | 0 à 0,15 s |
| FlashLight | `NS_B_Flash_Proc` (`Lumiere_0`) | 0,15 | 0 à 0,18 s |
| Shockwave | `NS_T_Shockwave_Flux` (`Shockwave_0`) | 0,25 | 0 à 0,3 s |
| Ring | `NS_B_RingGrow_Proc` (`Anneau_0`) | 0,25 | 0 à 0,3 s |
| Fireball | `NS_T_Explosion_Flux` (`Puffs_0`) | 0,5 | 0 à 0,6 s |
| Glow | `NS_T_Explosion_Flux` (`Glow_0`) | 0,5 | 0 à 0,15 s |
| Distortion | `NS_B_Distortion_Proc` (`Chaleur_0`) | 0,5 | 0 à 0,7 s |
| Sparks | `NS_T_Explosion_Flux` (`Sparks_0`) | 1,2 | 0 à 0,8 s |
| Debris | `NS_B_Debris_Mesh_Proc` (`Debris_0`) | 1,33 | 0 à 1,6 s |
| SmokeLight | `NS_T_Smoke_Flux` (`Puffs_0`) | 1,5 | salve à 0,3 s, puis environ 1,8 s |
| SmokeDark | `NS_B_DarkSmoke_Pack` (`NE_Smoke_Basic`) | 1,0 | 0,36 à 1,2 s, puis environ 2,9 s |

Remarques sur les couches :
- **Sparks** : 32 étincelles ont été doublées en 64 après la première comparaison, qui les trouvait trop discrètes.
- **SmokeDark** : la boucle infinie est remplacée par une salve finie. Le réglage passe en `Loop Duration Mode` Fixed, avec `Loop Duration` = 0,7 × LifeTime et `Loop Delay` = 0,3 × LifeTime. Le taux passe de 14 à 24 × Density. Sans cela, le système ne se terminait jamais.

Réglages communs :
- **User Parameters** :
  - `User.Color` (1 ; 0,55 ; 0,2), `User.Scale` 1 et `User.LifeTime` 1,2 pilotent toutes les couches.
  - Chaque couche lit `(User.LifeTime × facteur)` : toutes ses expressions qui contenaient `User.LifeTime` ont été réécrites, soit 32 entrées.
  - Exceptions à la couleur :
    - la fumée claire mélange un gris chaud (30 % de couleur) ;
    - la fumée sombre reste à 6 % de la couleur ;
    - la distorsion n'a pas de couleur ;
    - la boule de feu reçoit `pow(Color, 1,5) × 1,1`, pour un orange plus saturé.
  - Les paramètres propres aux briques sont gardés avec leurs valeurs par défaut : Count, Density, Force, Intensity, LightIntensity, LightRadius, Radius, Rate, Size, Additive, Emissiveness Overall.
- **Bounds fixes** au niveau du système : ±700 en X et Y, de -150 à 1 500 en Z. Elles ne suivent pas `User.Scale` : pour une échelle supérieure à environ 1,3, il faut les agrandir.
- **Léger** :
  - effet CPU, sans simulation de fluide ni précalcul ;
  - durée totale d'environ 3 s ;
  - les débris gardent le module Collision de leur brique d'origine.

## Comparaison et notes (honnêtes, sur 5)

| Effet | Note | Avis |
|---|---|---|
| **NS_C_Explosion** | **3,6** | Lecture claire : flash et anneau d'abord, puis boule de feu orange et étincelles, puis la fumée claire et sombre prend le relais. C'est un seul fichier, qui se termine proprement. Points faibles : l'onde et l'anneau sont plus petits que dans le BP ; la fumée sombre est plus discrète ; la boule de feu disparaît un peu vite vers 0,6 à 0,9 s ; la fumée claire est très blanche. |
| Ancien `BP_VFXC_FireExplosion` | 3,8 | Plus spectaculaire : grosse onde, gerbe d'étincelles, feux au sol qui restent et colonne de fumée noire. Mais c'est un Blueprint qui orchestre 4 NS, donc pas le livrable voulu. Les feux au sol relèvent d'un autre VFX (« feu résiduel »). |
| Explosion Pack (`A_Supprimer/Templates/Pack/NS_T_Explosion`) | 2,5 | Silhouette correcte, mais tout est blanc, sans fumée ni débris, et la durée est courte. |

Pistes pour atteindre 4 et plus :
- agrandir l'onde et l'anneau, par exemple `User.Radius` ou un facteur d'échelle propre à ces couches ;
- allonger la boule de feu (facteur 0,6 à 0,7) ;
- rendre la fumée sombre plus dense ;
- teinter un peu la fumée claire.

## Méthode (pour les prochains NS_C)

1. Créer le NS vide dans `Templates/3_Complexes/`, à partir de DefaultSystem, puis retirer Fountain.
2. **Ajouter d'abord les User Parameters** de toutes les sources, puis les émetteurs. Sinon le HLSL personnalisé échoue avec l'erreur « Cannot use variable in custom expression, it hasn't been encountered yet: User.X ». Si une erreur de compilation reste malgré tout, retirer l'émetteur et le remettre corrige le problème.
3. **Copier un émetteur** : `NiagaraToolset_System.AddEmitter` avec `templateEmitter` = `/Game/.../NS_Source.NS_Source:<NomObjet>`.
   - Le nom d'objet vaut le plus souvent `<NomAffiché>_0`, parfois le nom affiché seul (`NE_Smoke_Basic`).
   - On le lit dans `GetEmitterTopology` (regex `:([A-Za-z0-9_]+)\.NiagaraScriptSource`) quand l'émetteur a un module SetVariables.
   - Sinon, faire au plus 2 essais : `<Nom>_0`, puis `<Nom>`. Ne jamais deviner en série.
4. **Héritage** : si l'émetteur source a `bIsInheritable = true`, la copie garde une référence à l'émetteur privé de la source, et l'enregistrement échoue avec l'erreur « Illegal reference to private object … VersionData », accompagnée d'une boîte de dialogue d'échec d'enregistrement.
   - Correctif : passer `bIsInheritable` à False sur l'objet émetteur source (`ObjectTools.set_properties`), faire AddEmitter, puis le remettre à True.
   - La source reste marquée « modifiée » en mémoire mais avec la même valeur. **Ne pas l'enregistrer.**
5. Timing : facteur par couche sur `User.LifeTime`, plus `Spawn Time` de la salve ou `Loop Delay` de l'EmitterState pour retarder une couche.
6. Bounds fixes, compilation, enregistrement après chaque étape, puis captures en Simulate (`scripts/unreal/capture_explosion_ns_c.py`) et planche recadrée (`scripts/planche_crop.py`).

Cause probable du blocage de 11 h 35 : la devinette de chemins en série, et peut-être une boîte de dialogue d'échec d'enregistrement liée à l'héritage, cause expliquée depuis.

## Ce qui est enregistré, et ce qui ne l'est pas

- **Enregistré** :
  - `NS_C_Explosion`, après chaque étape ;
  - le déplacement des 12 `BP_VFXC_*` vers `Test/Composes_BP/`.
- **Modifiés en mémoire, à NE PAS enregistrer** : `Templates/2_Base/NS_T_Shockwave_Flux` et `Templates/1_Briques/NS_B_DarkSmoke_Pack`. Leur `bIsInheritable` a été basculé puis remis à sa valeur. À la fermeture d'Unreal, répondre **Don't Save** pour ces deux-là.
- Toujours non enregistrés, comme avant : `Tests/NS_Test_DupV4B` et `Materials/MI_Water_Flux`.
- `Test/Essais_NS_C/NS_Essai_CopieEmetteur` n'existe plus : il n'avait jamais été enregistré et a été perdu à la fermeture de midi. Ce n'est pas grave, c'était un essai.
- Aucun réglage du projet n'a été modifié. Le WorldSettings du niveau temporaire `/Temp/Untitled_1` (`maxUndilatedFrameTime`) est passé à 0,03 pendant les captures, puis remis à 0,4.

## Pas fait (en attente du retour de PB)

- Les autres conversions de BP en NS_C (consigne : attendre).

`arborescence_VFXCreator.md` et `versions_retenues.md` sont à jour : convention NS_C, `NS_C_Explosion`, BP rangés dans `Test/Composes_BP/`.

## Itération v2 (14 h, demande du coordinateur : viser 4/5)

Chaque réglage a été enregistré séparément ; la compilation est restée sans erreur à chaque fois.

| Réglage | Avant | Après |
|---|---|---|
| Onde (`Shockwave`, Mesh Scale) | 3,2 | 4,4 × User.Scale. Un essai à 6 était trop grand : à t=0, l'onde couvrait tout le cadre (`travail/explosion/Explosion_NS_C_v2_onde6.png`). |
| Anneau (`Ring`, SpriteSize) | × 1,0 | × 1,9 |
| Boule de feu (`Fireball`) | facteur 0,5, vie de 0,42 à 0,6 s | facteur 0,75 ; durées de vie étalées de 0,5 à 0,9 s, pour un déclin plus progressif |
| Fumée sombre (`SmokeDark`) | taux 24, départ 0,36 s, salve de 0,84 s | taux 40, départ 0,54 s (après le pic de la boule de feu), salve de 0,96 s |
| Bounds fixes du système | ±700, de -150 à 1 500 | ±1 800, de -300 à 3 000 : elles couvrent Scale = 2 |

Sur les bounds : des bounds fixes ne peuvent pas suivre `User.Scale`. Les faire suivre demanderait des bounds dynamiques, calculées chaque image, qui coûtent plus cher. J'ai choisi des bounds fixes larges : le coût est nul, et l'effet est seulement un peu moins vite éliminé hors champ.

Aperçus :
- `previews/composes/Explosion_NS_C_v2.png` (planche) et `.gif` (côte à côte avec le BP et le Pack) ;
- la v1 reste dans `previews/composes/Explosion_NS_C.png/.gif`.

**Note v2 : 3,9/5** (BP 3,8, Pack 2,5).
- Mieux : l'onde et l'anneau sont au niveau du BP ; la boule de feu est grosse et orange jusqu'à 0,9 s ; la fumée sombre est bien visible de 0,6 à 2,4 s et ne masque pas le feu.
- Reste à faire pour un vrai 4 :
  - la boule de feu se défait en bouffées éparses vers 0,9 s au lieu de s'assombrir en fumée (il faudrait un assombrissement de couleur en fin de vie) ;
  - la colonne de fumée sombre est moins haute que celle du BP ;
  - le débris central est visible comme un caillou au centre pendant les premières images.

## Itération v3 (14 h 15)

Chaque réglage a été enregistré séparément ; la compilation est restée sans erreur.

| Réglage | Après |
|---|---|
| Boule de feu, `ScaleColor` > Scale RGB | `lerp(1, (0,3 ; 0,26 ; 0,24), saturate((NormalizedAge - 0,4) / 0,45))` : l'orange glisse vers un brun-gris en fin de vie et se fond dans la fumée |
| Fumée sombre, vitesse de départ en Z | 160 à 240 (avant : 70 à 110) |
| Fumée sombre, poussée vers le haut | 170 × Scale par seconde (avant : 90) |
| Débris, `ScaleMeshSize` | taille nulle pendant les premiers 5 % de vie, puis montée rapide : il n'y a plus de caillou visible au centre au départ |

À noter : `Particles.Age` n'est pas lisible dans l'expression du `ScaleMeshSize` des débris. La compilation échoue alors sans message, d'où l'utilisation de `Particles.NormalizedAge`.

Aperçus :
- `previews/composes/Explosion_NS_C_v3.png` (planche) et `.gif` (côte à côte : v3, v2, BP).

**Note v3 : 4,0/5** (v2 3,9, BP 3,8).
- Gains par rapport à v2 :
  - la transition feu → fumée est continue : la boule devient brune vers 0,9 s au lieu de partir en bouffées orange éparses ;
  - la colonne sombre monte jusqu'en haut du cadre, comme celle du BP ;
  - plus de caillou au centre au départ.
- Reste perfectible :
  - la fumée claire reste très blanche et domine la fumée sombre entre 1,3 et 1,8 s (la teinter en gris plus foncé) ;
  - la fumée sombre est un peu moins opaque que celle du BP.
