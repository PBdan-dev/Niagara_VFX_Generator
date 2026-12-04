# Templates finaux : notes et verdicts (2026-12-01)

Chaque template existe en version **Pack** et **Flux**, notées avec la même grille sur 5. Les notes sont **mon jugement** sur des captures fixes, au ralenti, sur fond sombre et à exposition verrouillée. Je n'ai vu aucun effet en jeu et je n'ai mesuré aucun temps CPU ou GPU.

Dernière mise à jour : les 8 templates sont livrés (Impact, Slash, Projectile, Onde de choc, Fumée, Explosion, Étincelles et Aura).

## Impact

**Verdict : version Flux.** Planche : `previews\final\Impact.png`.

| | Pack | Flux |
|---|---|---|
| Template | `/Game/VFXCreator/Templates/Pack/NS_T_Impact` | `/Game/VFXCreator/Templates/Flux/NS_T_Impact_Flux` |
| Base | Copie de `NS_Sword_Impact` | Même template, avec une nouvelle texture et un éclat moins intense |

Variante glace de la meilleure version : `/Game/VFXCreator/Generated/Flux/NS_Impact_Flux_Ice_01` (`User.Color` 0,15 / 0,55 / 1,6, `User.Scale` 1,2).

| Critère | Pack | Flux | Commentaire |
|---|---|---|---|
| Lisibilité de la forme | 4 | 5 | Flux : traits nets jusqu'à la dissipation. Pack : plus flou. |
| Style stylisé cohérent | 4 | 4 | Flux : plus graphique ; ses étincelles restent celles du pack. |
| Sprites entiers, pas de surexposition | 4 | 4 | Aucun sprite ne paraît coupé. Les étincelles ont encore un cœur blanc. |
| Timing | 4 | 4 | Apparition, pic et dissipation lisibles. Pas d'anticipation, l'impact est immédiat. |
| Couleur pilotée par `User.Color` | 4 | 5 | Flux : l'éclat garde mieux la teinte. Celle du Pack a été vue sur `NS_Impact_Ice_02`. |
| Perf (configuration) | 4 | 4 | 34 particules max, bounds fixes, `ET_Impact`. Voir les limites. |
| **Moyenne** | **4,0** | **4,3** | |

### Itérations

- **Pack** : couleurs, échelle et durée reliées à des paramètres, bounds agrandis et 5 emitters désactivés retirés. Le rendu par défaut reste celui de l'original, comme demandé. Je n'ai donc pas baissé son intensité.
- **Flux 1** : masque 3 brut, écarté. Il devenait un disque blanc uni.
- **Flux 2** : masque 3 au centre assombri et adouci. Les traits deviennent lisibles.
- **Flux 3** : intensité d'`Impact_Flare_Purple` baissée de 14 à 6, pour garder les détails et la teinte. Le cœur n'est plus brûlé.

### Texture Flux retenue

- **Masque 3, seed 120103**, version adoucie : `/Game/VFXCreator/Textures/Impact/T_Impact_Flux_03_Doux`, avec `/Game/VFXCreator/Materials/MI_Impact_Flux_03_Doux`.
- Seule la texture de l'éclat principal est remplacée. Le halo, la ligne, le reflet coloré et les étincelles gardent les textures du pack.
- Prompt, autres seeds et préparation : `2026-12-01_test_flux_impact.md`.

### Limites

- **GPU** : 4 emitters CPU et 2 GPU, avec 15 particules max par emitter GPU. C'est peu pour le GPU ; un passage sur CPU reste à tester.
- **`ET_Impact`** : son culling et la réduction du spawn ne sont pas testés en jeu.
- **Bounds** : prévus jusqu'à l'échelle 1,2 et pour la durée par défaut. Ils ne suivent pas les paramètres.
- **`User.LifeTime`** : testé seulement à 0,2 s.
- **Compilation** : 0 erreur, et 6 avertissements venant du pack pour chaque template et pour la variante glace.
- **Temps de la planche** : estimés à partir du log, pour la ligne Pack. Les lignes Flux et glace sont environ 6 et 13 ms plus tard. Les étincelles sont aléatoires et diffèrent d'une ligne à l'autre.

## Slash

**Verdict : version Flux.** Planche : `previews\final\Slash.png`.

| | Pack | Flux |
|---|---|---|
| Template | `/Game/VFXCreator/Templates/Pack/NS_T_Slash` | `/Game/VFXCreator/Templates/Flux/NS_T_Slash_Flux` |
| Base | Croissant de `NS_Wind_SlashEdge_White`, reconstruit à partir de `NS_Wind_Slash_2_Full` pour en garder les étincelles | Même template, avec un nouveau masque |

Variante glace de la meilleure version : `/Game/VFXCreator/Generated/Flux/NS_Slash_Flux_Ice_01` (`User.Color` 0,15 / 0,55 / 1,6, `User.Scale` 1,2).

### Candidats comparés (originaux non modifiés)

| | Effet | Emitters actifs | Renderers | Particules max (calculées) | User Parameters | Avis |
|---|---|---|---|---|---|---|
| A | `NS_Wind_Slash_2_Full` | 3 CPU + 1 GPU | 3 mesh + 1 sprite | ~18 | aucun | Trop chargé : anneaux multiples et jaune |
| **B** | `NS_Wind_SlashEdge_White` | 1 CPU | 1 mesh | 1 | aucun | **Le plus classique et le plus sobre** |
| C | `NS_Slash_Down` | 2 CPU | 2 mesh | 2 | aucun | Rouge et bleu, plutôt une griffe |
| D | `NS_SlashTrail_Basic` | 1 GPU | 1 ribbon | non calculé | 5 | **Non jugé** : invisible dans mon test, même en rotation |

Je n'ai trouvé aucun slash dans `sA_Megapack`. Je n'ai pas fait de planche des candidats, car PB ne veut plus voir les étapes intermédiaires.

### Notes

| Critère | Pack | Flux | Commentaire |
|---|---|---|---|
| Lisibilité de la forme | 4 | 5 | Flux : tête pleine et bord net. Pack : plus flou. |
| Style stylisé cohérent | 3 | 4 | Flux : stries de pinceau derrière la tête. |
| Pas de coupure ni de surexposition | 3 | 4 | Pack : tache pâle à l'intérieur du croissant. Flux : pas de tache visible. Le mesh est un peu anguleux dans les deux. |
| Timing | 4 | 4 | Balayage, pic et fondu lisibles. Le départ est immédiat. |
| Couleur pilotée par `User.Color` | 4 | 5 | Flux : jugée sur la variante glace. Pack : sur la variante de l'itération 1. |
| Perf (configuration) | 4 | 4 | 2 emitters CPU, environ 16 particules, bounds fixes, `ET_Slash`. |
| **Moyenne** | **3,7** | **4,3** | |

### Itérations

- **Pack 1** : croissant et étincelles, couleur reliée à `User.Color` avec une intensité réduite de 15 à 6, étincelles passées sur CPU. Le croissant disparaissait trop vite, et les étincelles étaient trop discrètes.
- **Pack 2** : les trois courbes de B (déplacement et apparition) sont copiées à l'identique, l'option `Param2WriteEnabled` est activée et les étincelles sont agrandies. Le balayage devient lisible, mais la fin est brutale.
- **Pack 3** : module `ScaleColor` ajouté, pour un fondu sur le dernier tiers de la vie.
- **Flux 1** : masques 04, 04 en miroir et 01 comparés. Le 04 en miroir met la tête à l'avant du mouvement. Un liseré dur restait à l'intérieur.
- **Flux 2** : fondu renforcé. Le liseré disparaît, mais le croissant devient fin et terne.
- **Flux 3** : haut du trait conservé plein, fondu plus tardif, stries éclaircies. C'est la version retenue.

### Texture Flux retenue

- **Image 4, seed 120204** (demande `20261201-173200-slash-trait`, 4 images, seeds 120201 à 120204, aucune erreur, 36,2 s).
- Texture `/Game/VFXCreator/Textures/Slash/T_Slash_Flux_04_Miroir_v3`, avec `/Game/VFXCreator/Materials/MI_Slash_Flux_04M_v3` (parent `MI_VFX_Holy_Slash_Edge`, seul `Mask_Texture` change).
- Préparation : `scripts\preparer_trait_slash.py`. Trait recadré, mis en miroir et étiré, puis fondu vers l'intérieur. Les quatre bords sont à zéro. 512 x 512, DXT1, sans sRGB, mode clamp. Le script contient les réglages de la v3 ; ceux des v1 et v2 sont en commentaire.
- Seul le masque principal est remplacé. `T_VFX_Gradient_Box_1`, le mesh et les étincelles viennent du pack.

Prompt :

> A single perfectly straight horizontal sword slash brush stroke, seen flat from the front and centered in a square frame. The stroke is a long thick band that tapers smoothly to a sharp point on the left side and to a sharp point on the right side. Its upper edge is one clean, crisp, very bright white line, and below that line the body is made of fine parallel horizontal streaks, like dry brush strokes in a stylized anime video game, which fade smoothly from white to dark gray toward the bottom. The image is strictly grayscale, pure white and gray only. The stroke is straight, not curved, and it leaves a wide empty margin on every side so that nothing touches the edges of the frame. The background is completely flat pure black, with no gradient, no glow, no smoke, no particles, no sparks, no sword, no text, no frame and no watermark.

### Limites et problèmes

- **Tache du Pack** : le masque du pack (`T_VFX_Mask_6`) n'est pas noir sur son bord bas (50/255 sur l'aperçu). La tache n'est pas visible avec les masques Flux à bords noirs. C'est cohérent avec cette cause, mais je ne l'ai pas prouvée. Elle reste faiblement visible dans la version Pack.
- **Rendu par défaut** : le template reprend la forme et les courbes de B, mais pas son rendu exact. Il dure 0,2 s au lieu de 0,1, son intensité est plus basse et il a des étincelles.
- **`User.LifeTime`** : testé seulement à 0,2 s. **Bounds** : ±500 cm pour le croissant et ±800 cm pour les étincelles, estimés jusqu'à l'échelle 1,2. Ils ne suivent pas les paramètres.
- **`ET_Slash`** : copie d'`ET_Impact`, donc mêmes réglages. Non testé en jeu.
- **Compilation** : 0 erreur et 1 avertissement venant du pack, pour les deux templates et la variante glace.
- **`AddEmitter`** refuse le chemin testé vers un emitter situé dans un système. Le nom interne était peut-être faux (les noms ont un suffixe, par exemple `Slash_Edge_3`). Les assets d'emitter autonomes sont la piste pour l'explosion.
- **Temps de la planche** : estimés à partir du log, pour la ligne Pack. Les lignes Flux et glace sont environ 10 et 19 ms plus tard, et les trois effets évoluent vite : les instants ne sont pas strictement identiques.
- Copies d'essai rangées dans `/Game/VFXCreator/Tests/`. Les masques et Material Instances écartés restent dans `/Game/VFXCreator/Textures/Slash/` et `/Game/VFXCreator/Materials/`.

## Projectile

**Verdict : version Flux.** Planche : `previews\final\Projectile.png`, projectiles filmés en déplacement à 1500 cm/s.

| | Pack | Flux |
|---|---|---|
| Template | `/Game/VFXCreator/Templates/Pack/NS_T_Projectile` | `/Game/VFXCreator/Templates/Flux/NS_T_Projectile_Flux` |
| Base | Copie modifiée de `NS_Mage_MagicBolt` (FX_RPGEffects) | Même template, avec 2 nouvelles textures |

Variante glace de la meilleure version : `/Game/VFXCreator/Generated/Flux/NS_Projectile_Flux_Ice_01` (`User.Color` 0,15 / 0,55 / 1,6, `User.Scale` 1,2).

**Utilisation :** l'avant est **+X**. Il faut attacher l'effet à un acteur en mouvement, par exemple avec un `ProjectileMovementComponent`. `User.LifeTime` est la **durée de vol** (2 s par défaut). `User.Color` est une teinte. `User.Scale` change la taille des sprites ; l'espacement de la traînée reste de 14 cm.

### Candidats comparés (originaux non modifiés, en mouvement)

Tous leurs emitters actifs sont sur CPU. Les particules max ne sont pas calculées : certaines dépendent de la vitesse ou d'événements.

| | Effet | Emitters actifs | Renderers | User Parameters | Avis |
|---|---|---|---|---|---|
| A | `NS_Projectile1_Small` | 6 | 3 mesh, 2 ribbons, 1 sprite | `Color01`, `Color02`, `Scale` | Très lumineux, avant vers -X |
| B | `NS_Projectile4_Small` | 6 | 3 mesh, 2 ribbons, 1 sprite | `Color01`, `Color02`, `Scale` | Choisi puis abandonné : avant vers -X, teintes écrites en dur, tête de 2 s, traînée fixe |
| **C** | `NS_Mage_MagicBolt` | 2 | 2 sprites | aucun | **Le plus sobre.** Vitesse propre, retirée dans la copie |
| D | `NS_Mage_MagicMissle` | 6 | 6 sprites | aucun | Étoiles et roue décoratives |

`Free_Spells` ne contient pas de projectile. Comme pour le slash, il n'y a pas de planche des candidats.

### Notes

| Critère | Pack | Flux | Commentaire |
|---|---|---|---|
| Lisibilité de la forme | 3 | 5 | Flux : pointe et direction lisibles tout de suite. Pack : trait lumineux doux. |
| Style stylisé cohérent | 3 | 4 | Flux : pointe d'énergie terminée en flammes. |
| Pas de coupure ni de surexposition | 4 | 4 | Le cœur blanc reste clair, mais la forme se lit. |
| Timing | 3 | 3 | Vol stable et traînée qui s'estompe. **Le départ et surtout la fin de vie n'ont pas été jugés.** |
| Couleur pilotée par `User.Color` | 4 | 5 | Pack : jugé sur une variante de l'itération 1, au cœur presque blanc. |
| Perf (configuration) | 4 | 4 | 2 emitters CPU, 3 renderers, environ 39 particules à 1500 cm/s, bounds fixes, `ET_Projectile`. |
| **Moyenne** | **3,5** | **4,2** | |

### Itérations

- **Pack 1** : tête en espace local qui suit l'acteur, traînée émise selon la distance parcourue au lieu d'un événement, second renderer pour le halo. `M_Sparks` met la couleur au carré, d'où l'emploi de `sqrt(User.Color)`. Tête et traînée trop fines.
- **Pack 2** : tête et traînée plus larges, intensité réduite.
- **Pack 3** : ordre des deux renderers fixé avec `SortOrderHint`. Ce n'était pas la cause du problème décrit plus bas.
- **Flux, choix des masques** : les 4 premières têtes sont écartées (boule et rubans). Un nouveau prompt donne une pointe d'un seul tenant.
- **Flux 1** : tête blanche unie, proche d'un pique de carte, et traînée avec des paquets visibles.
- **Flux 2** : volume ajouté au masque, forme affinée, intensité réduite, traînée plus légère et plus longue.
- **Flux 3** : ordre des renderers fixé, puis module `SubUVAnimation` désactivé.

### Problème corrigé : la pointe Flux disparaissait au hasard

- **Cause la plus probable** : `SubUVAnimation` choisit au hasard l'image 0 ou 1, car la texture de `M_Sparks` est utilisée en 2 images. Les textures Flux n'en ont qu'une. Avec l'image 1, la lecture sort de la texture, dont les bords sont noirs.
- **Fausses pistes** : l'ordre d'affichage, puis un état périmé en mémoire. Un test avec une copie fraîche a écarté la seconde.
- **Correction** : module désactivé sur les 2 emitters de la version Flux et de la glace. La pointe apparaît dans les 6 vues de contrôle (3 lancements x 2 effets), puis dans toutes les cases de la planche finale.
- **À retenir** : quand on remplace une texture en plusieurs images, il faut vérifier `SubImageSize` et tous les modules SubUV, puis faire plusieurs lancements.

### Textures Flux retenues

| Texture | Source | Préparation |
|---|---|---|
| `T_Projectile_Flux_Tete_v2` (512 x 512) | `20261201-175000-projectile-goutte_02.png`, **seed 120322** | `preparer_sprite.py` (gamma 1,2), puis `volume_masque.py` (rayon 44, bord 0,15, puissance 2, queue 0,55) |
| `T_Projectile_Flux_Trainee` (128 x 512) | `20261201-174501-projectile-trainee_03.png`, **seed 120313** | `preparer_sprite.py` (marge 0,08, flou 1,2) |

- Dossier des textures : `/Game/VFXCreator/Textures/Projectile/`. Material Instances : `MI_Projectile_Flux_Tete` et `MI_Projectile_Flux_Trainee` (parent `MI_VFX_Flare_10`). Textures en DXT1, sans sRGB, mode clamp. Le halo vient toujours du pack (`MI_VFX_Glow_2`).
- Demandes : tête écartée (`20261201-174500-projectile-tete`, seeds 120301 à 120304, 40,2 s), traînée (seeds 120311 à 120313, 30,1 s), tête retenue (seeds 120321 à 120324, 42,5 s). Aucune erreur. Le prompt écarté se trouve dans la demande archivée par ComfyUI.

Prompt de la tête retenue :

> A single upright flame shape turned upside down, so that it looks like one solid teardrop with a wide, smooth, round top and a body that narrows continuously into pointed flame tips at the bottom. It is one continuous shape with no neck, no ball and no separate parts. The top half is solid bright white, and toward the bottom the shape splits into three flowing flame tongues of different lengths that point down. Inside the lower half there are soft gray gradients that fade toward the tips, like hand-painted energy in a stylized anime video game. The edges have no outline. The image is strictly grayscale, pure white and gray only. The shape is vertical, centered in a square frame, and it has a wide empty margin on every side so that nothing touches the edges. The background is completely flat pure black, with no glow, no smoke, no particles, no flower, no face, no text, no frame and no watermark.

Prompt de la traînée :

> A single straight vertical energy streak, centered in a square frame, seen flat from the front. It is a narrow, elongated brush stroke that is bright white and widest near the top, and it tapers smoothly into one very long sharp point at the bottom, with two or three fine dry brush lines inside, in a simple clean anime video game style. The image is strictly grayscale, pure white and gray only. There is a wide empty margin on every side so that nothing touches the edges of the frame. The background is completely flat pure black, with no glow, no gradient, no smoke, no particles, no text, no frame and no watermark.

### Limites

- **Fin de vie** non vérifiée. Dans le Pack, l'alpha est ignoré par `M_Sparks` : l'éclat de la tête pourrait disparaître net à la fin du vol.
- **Vitesse** testée seulement à 1500 cm/s. Les particules de la traînée augmentent avec la vitesse. Les bounds (±300 cm pour la tête, ±900 cm pour la traînée) sont estimés pour cette vitesse et l'échelle 1,2.
- **Orientation de la traînée** : ses traits suivent l'axe +X de l'acteur. Une trajectoire courbe n'a pas été testée.
- **`ET_Projectile`** : copie d'`ET_Impact`, non testé en jeu. Son contrôle de distance se fait au lancement seulement (`SpawnOnly`). **Un projectile lancé à plus de 5000 cm peut ne pas apparaître, même s'il se rapproche ensuite** : réglage à revoir pour les tirs lointains.
- **Compilation** : 0 erreur et 0 avertissement pour les deux templates et la variante glace.
- **Temps de la planche** : estimés à partir du log, pour la ligne Pack. Flux et glace sont environ 23 et 46 ms plus tard, d'où leur position plus avancée.

## Onde de choc

**Verdict : version Flux.** Planche : `previews\final\Shockwave.png`, vue en plongée au-dessus du sol.

| | Pack | Flux |
|---|---|---|
| Template | `/Game/VFXCreator/Templates/Pack/NS_T_Shockwave` | `/Game/VFXCreator/Templates/Flux/NS_T_Shockwave_Flux` |
| Base | Copie modifiée de `VFX_Shockwave_01_White_1s` (Vefects) | Même template, avec une nouvelle texture de base, moins de distorsion et une intensité plus basse |

Variante glace de la meilleure version : `/Game/VFXCreator/Generated/Flux/NS_Shockwave_Flux_Ice_01` (`User.Color` 0,15 / 0,55 / 1,6, `User.Scale` 1,2).

**Paramètres** : `User.Color` (teinte), `User.Scale` et `User.LifeTime` (0,8 s par défaut). Le `User.Color` d'origine était une courbe de couleur : il a été retiré de la copie. Les 10 anciens paramètres d'échelle et de durée aussi. `User.Additive` choisit le renderer. `User.Emissiveness Overall` reste présent, mais je n'ai pas vérifié son effet. L'onde ne se joue plus qu'une fois.

### Candidats comparés (originaux non modifiés)

| | Effet | Emitters actifs | Renderers | User Parameters | Avis |
|---|---|---|---|---|---|
| **A** | `VFX_Shockwave_01_White_1s` (Vefects) | 1 CPU | 2 mesh, choisis par `User.Additive` | 13 (couleur, échelles, durées, intensité) | **Anneau sobre et lisible** |
| B | `VFX_Shockwave_02_White_1s` (Vefects) | non relevé | non relevé | non relevé | S'efface trop vite |
| C | `NS_ky_shotShockwave` | 7 CPU | 4 emitters à sprites (dont 1 avec lumière), 3 à mesh | aucun | **Non jugé** : invisible dans mon test |
| D | `NS_Free_Spells_Shockwave` | 6 CPU | 3 emitters à sprites, 3 à mesh | 21 | Runes et étincelles décoratives |

A émet 1 particule par boucle d'une seconde, pour une durée de vie de 1 s. Pour D, la somme des bursts est de 162 particules. Je n'ai pas calculé les autres maximums.

### Notes

| Critère | Pack | Flux | Commentaire |
|---|---|---|---|
| Lisibilité de la forme | 4 | 4 | Expansion lisible. Flux : formes plus larges. |
| Style stylisé cohérent | 3 | 4 | Pack : aspect liquide. Flux : plus proche du dessin animé. |
| Pas de coupure ni de surexposition | 3 | 3 | Pack : franges colorées. Flux : pic blanc encore clair vers 0,08 s, franges légères. |
| Timing | 4 | 4 | Apparition, pic et dissipation lisibles. La dernière partie est très discrète. |
| Couleur pilotée par `User.Color` | 3 | 5 | Flux : jugée sur la glace. **Pack : reliée, mais jamais vue dans une autre couleur.** |
| Perf (configuration) | 4 | 4 | 1 emitter CPU, 1 particule, 2 renderers mesh dont un seul choisi par `User.Additive`, `ET_Shockwave`. Bounds dynamiques, voir plus bas. |
| **Moyenne** | **3,5** | **4,0** | |

### Itérations

- **Pack 1** : paramètres remplacés, anneau agrandi, lecture unique. Pic surexposé et effet de bulle.
- **Pack 2** : intensité baissée de 4 à 1,6, anneau aplati.
- **Pack 3** : bounds dynamiques, intensité à 0,35.
- **Flux 1** : image 1, aux stries fines. Elle crée des franges arc-en-ciel et l'anneau se lit mal.
- **Flux 2** : image 2 recadrée, adoucie et raccordée. `Noise Distortion Intensity` passe de 0,2 à 0,03 et `Base Texture Power Overall` à 1,5 (valeur 3 relevée sur le MI normal), dans mes Material Instances.
- **Flux 3** : intensité de 0,35 à 0,2.

### Problème corrigé : onde invisible loin de l'origine

- **Constat** : avec des bounds fixes sur l'emitter, l'onde ne s'affichait qu'à y = 0, dans deux lancements, même après échange des positions.
- **Test** : sans Effect Type, l'onde reste invisible à y = -2500. Avec des bounds dynamiques, elle s'affiche à y = +2500. Les bounds fixes sont donc en cause, mais **je n'en connais pas la raison**.
- **Choix** : bounds dynamiques. Avec une seule particule CPU, leur coût devrait être très faible, mais je ne l'ai pas mesuré. **C'est une exception à la règle des bounds fixes.**
- **Autres templates** : Impact, Slash et Projectile s'affichaient loin de l'origine avec des bounds fixes dans leurs captures.

### Texture Flux retenue

- **Image 2, seed 120402** (demande `20261201-180500-onde-anneau`, 4 images, seeds 120401 à 120404, aucune erreur, 106,4 s).
- `/Game/VFXCreator/Textures/Shockwave/T_Shockwave_Flux_v2` (512 x 512, G8, sans sRGB, répétée), avec `MI_Shockwave_Flux` et `MI_Shockwave_Flux_Additive`. Les masques, bruits et mesh viennent du pack.
- Préparation : `rendre_raccordable.py` (gamma 3,0, hauteur gardée de 0,30 à 0,70), puis flou de 5 px répété sur les côtés. Ce flou a été fait par une commande ponctuelle, pas par un script enregistré. Après le flou, le minimum de la texture est de 4/255.

Prompt :

> A seamless horizontal texture strip that fills the whole image from the left edge to the right edge, made of many long, thin, flowing horizontal wind streaks in a simple, clean, hand-painted anime video game style. The streaks are bright white and dense in the middle of the image height, and they become thinner, sparser and darker gray toward the top and toward the bottom, where they break into a few pointed wisps. Every streak runs horizontally, with slight gentle waves and tapered ends. The image is strictly grayscale, pure white and gray only. The top and bottom edges of the image and the gaps between the streaks are completely flat pure black. There is no circle, no object, no landscape, no water, no text, no frame and no watermark.

### Limites

- **`ET_Shockwave`** : copie d'`ET_Impact`, non testé en jeu. En Low, le spawn est multiplié par 0,5 : il faut vérifier que l'unique particule apparaît encore.
- **`User.LifeTime`** : testé seulement à 0,8 s. L'orientation de l'onde change à chaque lancement, comme dans l'original.
- **Compilation** : 0 erreur et 0 avertissement pour les deux templates et la variante glace.
- **Temps de la planche** : estimés à partir du log, pour la ligne Pack. Flux et glace sont environ 23 et 46 ms plus tard.

## Fumée cartoon

**Verdict : version Flux retenue (4,2 / 5), contre 3,2 pour la version Pack.** Planche : `previews\final\Smoke.png`. Les notes sont mon jugement sur les captures.

| | Pack | Flux |
|---|---|---|
| Template | `/Game/VFXCreator/Templates/Pack/NS_T_Smoke` | `/Game/VFXCreator/Templates/Flux/NS_T_Smoke_Flux` |
| Material Instance | `MI_Smoke_Pack` | `MI_Smoke_Flux` |
| Texture | `T_ky_smoke1` (FX_VarietyPack, 2048 x 2048) | `T_Smoke_Flux` (512 x 512, DXT1, sans sRGB, clamp) |

Variante glace : `/Game/VFXCreator/Generated/Flux/NS_Smoke_Flux_Ice_01` (`User.Color` 0.15 / 0.55 / 1.6 / 1, `User.Scale` 1.2).

**Ce que « Pack » veut dire ici** : seule la texture vient d'un pack. L'emitter `Puffs` part d'`OmnidirectionalBurst` (moteur), et le matériau `M_VFXC_Erosion` est fait maison. Les emitters `NE_Smoke_*` des packs n'ont été ni inspectés ni filmés. La plupart des autres textures examinées sont des planches ou en sRGB. `T_VFX_Smoke_8` (BlinkAndDashVFX) reste une piste non testée dans l'effet.

### Érosion et ombrage

- `M_VFXC_Erosion` : Translucent, Unlit, deux faces. L'alpha de la particule sert de seuil : quand il baisse, les zones sombres du masque disparaissent en premier.
- L'ombrage à deux tons suit ce seuil. La fumée s'assombrit donc en se dissipant.

### Notes

| Critère | Pack | Flux | Commentaire |
|---|---|---|---|
| Lisibilité de la forme | 3 | 4 | Pack : bords hachés. Flux : lobes ronds. |
| Style stylisé cohérent | 3 | 4 | Flux : deux tons nets, proche du dessin animé. |
| Pas de coupure ni de surexposition | 2 | 4 | **Pack : coins droits visibles vers 0,68 s et après, comme des sprites coupés.** Zones claires presque blanches dans les deux. |
| Timing | 4 | 4 | Expansion rapide, pic, puis érosion. |
| Couleur pilotée par `User.Color` | 4 | 5 | Flux : vue sur la glace. **Pack : même liaison, mais jamais vue dans une autre couleur.** |
| Perf (configuration) | 3 | 4 | 14 particules CPU, 1 renderer, bounds fixes, `ET_Smoke`. Pack : texture de 2048. Sprites translucides superposés : surcoût possible, non mesuré. |
| **Moyenne** | **3,2** | **4,2** | |

### Itérations

- **Pack 1** : `NS_T_Smoke` invisible (voir plus bas), jugée sur sa copie témoin. Bords dentelés, tons trop proches.
- **Pack 2 (gardée)** : `Hardness` 4, `Shade_Threshold` 0,3, `Shade_Hardness` 5, `Shade_Dark` 0,25. Les bords restent hachés vers la fin et les coins coupés ne sont pas corrigés. Je n'en ai pas cherché la cause et je n'ai pas utilisé la 3e itération.
- **Flux 1** : réglages par défaut du matériau. Presque blanc uni.
- **Flux 2** : seuil 0,42, dureté 6, ton sombre 0,2. Bons deux tons, mais passage trop brusque au sombre.
- **Flux 3 (gardée)** : seuil 0,3, dureté 4, ton sombre 0,28. Le passage au sombre est plus progressif.

### Problème contourné : `NS_T_Smoke` invisible

- **Constat** : le premier `NS_T_Smoke` ne s'affichait pas, ni à y = -2000 ni à y = 0. Il compilait pourtant sans erreur. La Flux, sa copie avec un autre matériau, s'affichait à ces deux positions.
- **Test** : une copie neuve avec le même matériau Pack (`Tests/NS_Test_Smoke_Temoin`) s'affiche, comme la copie avec le matériau Flux. La position, la texture et le matériau ne suffisent donc pas à expliquer le problème. **La cause reste inconnue.**
- **Solution** : l'original est gardé dans `Tests/NS_T_Smoke_invisible_old`. `NS_T_Smoke` est maintenant une copie du témoin, visible à y = -2000 dans deux lancements. Je ne l'ai pas revérifiée après un redémarrage d'Unreal.
- **Essai sans valeur** : j'avais d'abord cru échanger les positions (essai m2), mais le script s'était arrêté avant de déplacer les acteurs. Les étiquettes de cette planche étaient fausses. L'échange a été refait et vérifié (essai m3).

### Texture Flux retenue

- **Image 2, seed 120502** (demande `20261201-183000-fumee-volute`, 4 images, seeds 120501 à 120504, aucune erreur, 166,6 s). Choisie sur miniatures ; je n'ai pas testé les trois autres dans l'effet.
- Préparation : `preparer_sprite.py`, 512 x 512, `garder_ratio`, marge 0,06, flou 1,2, gamma 1,15. Bords à 0.

Prompt :

> A grayscale height map of one single stylized cartoon smoke puff, seen straight from the front and centered in a square frame. The puff is a compact, rounded cloud made of about seven overlapping, smooth, round, bubble-like lobes of different sizes, in the simple style of an anime video game. Each lobe is bright white at its center and fades smoothly and continuously through gray to nearly black at its outer rim, so that the dark creases between the lobes are clearly visible. The lobes in the middle of the puff are the brightest, and the lobes at the outside are darker. The whole image is strictly grayscale, with soft smooth gradients, no outlines and no texture noise. There is a wide empty margin on every side so that nothing touches the edges of the frame. The background is completely flat pure black, with no ground, no sky, no glow, no particles, no flower, no face, no text, no frame and no watermark.

### Limites

- **Bounds fixes (±450)** : la Pack et la Flux s'affichent à y = -2000, la glace à y = 2000. Je n'ai pas vérifié qu'elles suffisent pour un `User.Scale` supérieur à 1,2.
- **`ET_Smoke`** : copie d'`ET_Impact`, non testé en jeu. **`User.LifeTime`** : filmé seulement à 1,2 s.
- **Compilation** : 0 erreur et 0 avertissement pour les deux templates et la variante glace. Le changement de matériau de Flux 3 a été fait après ce contrôle ; il ne touche que des paramètres scalaires.
- **Temps de la planche** : estimés à partir du log (76 images x 0,016 s pour 33 captures), pour la ligne Pack. Flux et glace sont environ 37 et 74 ms plus tard. Les formes changent à chaque lancement.

## Explosion composée

**Verdict : version Flux retenue (4,0 / 5), contre 3,3 pour la version Pack.** Planche : `previews\final\Explosion.png`. Les notes sont mon jugement sur les captures.

| | Pack | Flux |
|---|---|---|
| Template | `/Game/VFXCreator/Templates/Pack/NS_T_Explosion` | `/Game/VFXCreator/Templates/Flux/NS_T_Explosion_Flux` |
| Onde | matériaux Vefects, couleur x0,35 | `MI_Shockwave_Flux` et `_Additive`, couleur x0,2 |
| Flash | `MI_VFX_Flare_10` | `MI_Impact_Flux_03_Doux` |
| Fumée | `MI_Smoke_Pack` | `MI_Smoke_Flux` |
| Halo et étincelles | `MI_VFX_Glow_2` et `MI_VFX_Sparks_1` (pack) | les mêmes |

Variante glace : `/Game/VFXCreator/Generated/Flux/NS_Explosion_Flux_Ice_01` (`User.Color` 0.15 / 0.55 / 1.6 / 1, `User.Scale` 1.2).

### Assemblage

- **Base : l'onde de choc**, copiée depuis `NS_T_Shockwave_Flux`. Sa durée est réduite à `User.LifeTime * 0.5`. La version Pack est une copie de la version Flux, avec les matériaux et la couleur d'onde relus dans `NS_T_Shockwave`.
- **Autres couches reconstruites**, car `AddEmitter` refuse les emitters internes des systèmes : `Puffs`, `Glow`, `Flash` et `Sparks` partent d'`OmnidirectionalBurst` (moteur). Le flash, le halo et les étincelles reprennent des matériaux de l'impact, **pas ses emitters** : ce ne sont pas des copies exactes. La fumée reprend les réglages de `NS_T_Smoke`, avec une taille, une vitesse, un nombre et une position adaptés.
- **Emitters de packs** : non utilisés. Des `NE_*` autonomes existent (étincelles, fumée, anneaux), mais je ne les ai ni inspectés ni filmés.

| Couche | Particules (CPU) | Durée (x `User.LifeTime`) |
|---|---|---|
| Flash | 1 | 0,15 |
| Glow (halo) | 1 | 0,22 |
| Sparks | 32 | 0,25 à 0,55 |
| Shockwave (mesh) | 1 | 0,5 |
| Puffs (fumée, départ à 0,04) | 18 | 0,7 à 1,0 |

`User.LifeTime` : 1,2 s par défaut. La dernière fumée peut finir vers 1,04 x `User.LifeTime`, à cause de son départ décalé.

### Notes

| Critère | Pack | Flux | Commentaire |
|---|---|---|---|
| Lisibilité de la forme | 4 | 5 | Flash, onde, puis fumée : chaque temps se lit. |
| Style stylisé cohérent | 3 | 4 | Flux : fumée et flash vont bien ensemble. Pack : fumée hachée, onde plus liquide. |
| Pas de coupure ni de surexposition | 3 | 3 | **Fumée coupée par le sol sur la glace.** Pack : franges colorées sur l'onde. Flash très clair dans les deux. |
| Timing | 4 | 4 | Pas de vraie anticipation : le flash part tout de suite. |
| Couleur pilotée par `User.Color` | 3 | 5 | Flux : vue sur la glace. **Pack : reliée, mais jamais vue dans une autre couleur.** |
| Perf (configuration) | 3 | 3 | 53 particules CPU, 5 emitters. Grands sprites translucides superposés : surcoût possible, non mesuré. |
| **Moyenne** | **3,3** | **4,0** | |

### Itérations (communes aux deux versions)

- **v1** : les 5 couches. Fumée trop petite, étincelles en gerbe étroite vers le haut.
- **v2 (gardée)** : 18 fumées plus grosses (170 à 290) et plus rapides (250 à 650), 32 étincelles plus longues, bounds élargis à ±1200. Les étincelles partent encore surtout vers le haut.
- **v3 (écartée)** : fumée plus haute (215 au lieu de 150) et étincelles plus ouvertes. Plus de coupure visible par le sol et étincelles mieux réparties, mais la fumée se détache de l'onde. J'ai restauré les 4 réglages de la v2, puis je les ai relus sur les 3 effets. **Je n'ai pas refilmé après ce retour** : la planche utilise les captures v2.

### Limites

- **Sol** : sur la glace (échelle 1,2), le bas de la fumée est coupé net. `M_VFXC_Erosion` n'a pas de fondu de profondeur ; en ajouter un est une piste, non testée.
- **Bounds** : fixes (±1200) pour les 4 couches ajoutées, dynamiques pour l'onde. Les effets s'affichent à y = -2500, 0 et 2500. Une échelle supérieure à 1,2 n'est pas vérifiée.
- **`ET_Explosion`** : copie d'`ET_Impact`, assigné, non testé en jeu. En Low, il faut vérifier que les couches à une seule particule (flash, halo et onde) apparaissent encore.
- **`User.LifeTime`** : filmé seulement à 1,2 s.
- **Compilation** : 0 erreur et 0 avertissement pour les 3 effets, contrôlée après le retour à la v2.
- **Temps de la planche** : estimés à partir du log (69 images x 0,016 s pour 33 captures), pour la ligne Pack. Flux et glace sont environ 33 et 67 ms plus tard.
- **Textures** : aucune nouvelle image Flux. Réutilisées : impact (seed 120103), onde (120402) et fumée (120502). Leurs prompts sont dans les sections de ces templates (pour l'impact, aussi dans `2026-12-01_test_flux_impact.md`).
- **Essai conservé** : `Tests/NS_Test_Explosion_Base` n'est pas utilisé et n'a pas été enregistré par mon script.

## Étincelles

**Verdict : version Flux retenue (4,3 / 5), contre 3,7 pour la version Pack.** Planche : `previews\final\Sparks.png`. Les notes sont mon jugement sur les captures.

| | Pack | Flux |
|---|---|---|
| Template | `/Game/VFXCreator/Templates/Pack/NS_T_Sparks` | `/Game/VFXCreator/Templates/Flux/NS_T_Sparks_Flux` |
| Matériau | `MI_VFX_Sparks_1` (Hack_And_Slash_FX), texture `T_VFX_Glow_1` 512 x 512 | `MI_Sparks_Flux` (parent `MI_VFX_Sparks_1`), texture `T_Sparks_Flux` 128 x 256 |

Variante glace : `/Game/VFXCreator/Generated/Flux/NS_Sparks_Flux_Ice_01` (`User.Color` 0.15 / 0.55 / 1.6 / 1, `User.Scale` 1.2).

**Base** : les deux emitters d'étincelles de `NS_T_Impact`, qui viennent de `NS_Sword_Impact`. Les 4 autres emitters sont retirés de la copie. C'est le seul candidat essayé : les autres systèmes et emitters d'étincelles des packs n'ont été ni inspectés ni filmés.

### Réglages

- 34 + 10 particules, en une seule salve. **Passées du GPU au CPU** : avec 44 particules, le GPU ne me semble pas justifié (coût non mesuré).
- `User.LifeTime` = durée maximale, 0,7 s par défaut (de 0,4 à 1,0 x pour le premier emitter, de 0,5 à 0,9 x pour le second).
- Vitesse de 700 à 1500 et de 800 à 1800, x `User.Scale`. La gravité de -980 et le freinage ne sont pas modifiés. Comme la gravité ne suit pas `User.Scale`, la forme de l'arc change avec l'échelle.
- Multiplicateur de taille : `float2(1.2, 5.0)` et `float2(0.8, 3.0)`, x `User.Scale`. Couleur `User.Color.rgb * 0.3`. Alpha `1 - âge³`.
- Bounds fixes (±900 et ±1200, repris de l'impact), espace local, `ET_Sparks`.

### Notes

| Critère | Pack | Flux | Commentaire |
|---|---|---|---|
| Lisibilité de la forme | 4 | 5 | Flux : tête brillante et queue pointue, on lit la direction. |
| Style stylisé cohérent | 3 | 4 | Pack : traits flous, plus génériques. |
| Pas de coupure ni de surexposition | 4 | 4 | Cœur blanc et léger halo ; aucun sprite coupé visible. Quelques étincelles sortent du cadre de la planche. |
| Timing | 4 | 4 | Éclat, ouverture, puis retombée en arc. Pas d'anticipation. |
| Couleur pilotée par `User.Color` | 3 | 5 | Flux : vue sur la glace. **Pack : reliée, mais jamais vue dans une autre couleur.** |
| Perf (configuration) | 4 | 4 | 2 emitters, 44 particules CPU, bounds fixes, `ET_Sparks`. |
| **Moyenne** | **3,7** | **4,3** | |

### Itérations (communes aux deux versions)

- **v1** : base de l'impact, plus de particules, CPU. Sprites trop petits, gerbe trop dispersée. La Pack était invisible.
- **v2** : sprites allongés, vitesse réduite, 34 + 10 particules. Bonne forme, mais surexposée et trop courte.
- **v3** : intensité x0,3, traits plus fins, fondu d'alpha plus tardif. L'éclat est corrigé, pas la durée.
- **Correction de la durée, après la v3** : voir ci-dessous. Elle change aussi le rendu : les étincelles vivent plus longtemps et retombent.

### Problème corrigé : durée deux fois trop courte

- **Constat** : avec `User.LifeTime` à 0,7 s, tout avait disparu vers 0,34 s. J'avais d'abord accusé la courbe d'alpha : la remplacer n'a rien allongé.
- **Cause** : les emitters du pack contiennent à la fois `ParticleState` et `UpdateAge`, avec les mêmes entrées. Chaque particule vieillit donc deux fois.
- **Test** : une copie où seul `UpdateAge` est désactivé (`Tests/NS_Test_Sparks_SansUpdateAge`), filmée en même temps que la Flux. Elle dure environ deux fois plus longtemps, autour des 0,7 s réglées.
- **Correction** : `UpdateAge` désactivé dans les deux templates et la variante glace.
- **Autre template concerné** : les deux emitters d'étincelles de `NS_T_Impact` ont les deux modules. Leur durée réelle est sans doute la moitié de la valeur réglée (non testé). Je n'y ai pas touché : c'est le rendu d'origine choisi par PB. Je n'ai pas vérifié ce point dans le Slash ni dans le Projectile.

### Problème contourné : `NS_T_Sparks` invisible

Même symptôme que pour la fumée : le template construit sur place ne s'affichait pas à y = -2500, alors que ses copies (Flux et glace) s'affichaient à leurs positions. Je n'ai pas refait de test d'échange des positions. L'original est dans `Tests/NS_T_Sparks_invisible_old` ; `NS_T_Sparks` en est une copie. Elle s'affiche à y = -2500 dans les prises v2, v3 et finale. Elle a été filmée après les réglages de la v2, mais ces réglages n'expliquent pas pourquoi l'original restait vide. **La cause reste inconnue** et l'effet n'a pas été revérifié après un redémarrage d'Unreal.

### Texture Flux retenue

- **Image 1, seed 120601** (demande `20261201-193000-etincelle-trait`, 4 images, seeds 120601 à 120604, aucune erreur, 162,7 s). Choisie sur miniatures ; je n'ai pas testé les trois autres dans l'effet.
- Préparation : `preparer_sprite.py`, 128 x 256, marge 0,06, flou 0,8. La forme est étirée pour remplir la texture. Bords à 0. Import sans sRGB, `TC_Default`, clamp.

Prompt :

> A grayscale image of one single stylized spark streak for an anime video game, perfectly vertical and centered in a square frame. The spark is one long, slim, smooth teardrop shape, like a small flying ember: the top end is a rounded, bright, pure white head, and the body becomes gradually thinner and darker gray toward the bottom, where it ends in one fine sharp point. The shape is clean, simple and symmetrical, with a soft thin gray edge around a solid white core. The streak fills about two thirds of the image height and is about one eighth as wide as it is tall, with a wide empty margin on every side so that nothing touches the edges of the frame. The whole image is strictly grayscale. The background is completely flat pure black, with no star, no cross flare, no lens flare, no extra particles, no smoke, no text, no frame and no watermark.

### Limites

- **`ET_Sparks`** : copie d'`ET_Impact`, assigné, non testé en jeu. Une échelle supérieure à 1,2 et une autre durée n'ont pas été filmées. Les bounds fixes n'ont pas été recalculés pour la durée allongée.
- **Compilation** : 0 erreur et 2 avertissements pour chacun des 3 effets. Dans `NS_T_Sparks`, avant son remplacement, ils portaient sur « Mesh Renderer Info », inutilisé par les sprites. Je n'ai pas relu le détail pour les autres.
- **Temps de la planche** : estimés à partir du log (80 images x 0,009 s pour 36 captures), pour la ligne Pack. Flux et glace sont environ 20 et 40 ms plus tard.

## Aura

**Verdict : version Flux retenue (4,2 / 5), contre 3,5 pour la version Pack.** Planche : `previews\final\Aura.png`. Les notes sont mon jugement sur les captures.

| | Pack | Flux |
|---|---|---|
| Template | `/Game/VFXCreator/Templates/Pack/NS_T_Aura` | `/Game/VFXCreator/Templates/Flux/NS_T_Aura_Flux` |
| Flammes | 2 meshes du pack, `MI_Aura_Pack` (parent `M_ky_aura14`) | sprites `Wisps` (moteur), `MI_Aura_Flux` (parent `MI_VFX_Flare_10`), `T_Aura_Flux` 256 x 512 |
| Anneau au sol | mesh du pack, `MI_Aura_Pack_Sol` (parent `MI_ky_aura14b_nonD`) | le même |
| Poussières | `MI_ky_starDust_sq` (pack) | les mêmes |

Variante glace : `/Game/VFXCreator/Generated/Flux/NS_Aura_Flux_Ice_01` (`User.Color` 0.15 / 0.55 / 1.6 / 1, `User.Scale` 1.2).

### Candidats filmés (originaux non modifiés)

5 systèmes, 4 vues chacun, après environ 3 s de préparation :

- **A. `NS_ky_aura` (retenu)** : flammes d'énergie et anneau au sol, sans motif décoratif. Vert écrit en dur.
- **B. `NS_AuraFX_Basic`** et **E. `NS_Aura_perma`** : vides ou presque dans ces vues. Cause non cherchée.
- **C. `NS_Free_Spells_Aura_Air`** : très chargé.
- **D. `NS_Preist_Aura`** : anneaux en spirale, plutôt un sort de soin.

Les autres auras des packs n'ont pas été filmées.

### Réglages

- **Effet en boucle** : il continue tant qu'il est actif. `User.LifeTime` (1,0 s par défaut) règle la durée de vie des particules, **pas la durée totale de l'effet**. Les poussières vivent de 0,1 à 0,6 x cette valeur.
- **Couleur** : le vert (5, 150, 20) des meshes est remplacé par `User.Color.rgb * 40`, et la couleur des poussières par `User.Color.rgb * 25`. `dustColor` et `hilightColor` sont neutres et faibles (10 et 0,1) dans mes Material Instances. Quelques reflets clairs restent visibles sur l'anneau.
- **Retiré** : l'emitter `light` du pack (lumière dynamique), pour les perfs.
- **Flux** : `auraIn` et `auraOut` sont remplacés par `Wisps` : 3 volutes toutes les 0,12 x `User.LifeTime`. Elles sont placées sur un cercle de 75 x `User.Scale` selon l'angle d'or, inclinées de ±8° au plus, et montent. La texture de `M_ky_aura14` n'est pas un paramètre : le changement porte donc aussi sur la technique.
- **Config** : CPU, bounds fixes (±400 en x et y, de -150 à 600 en z), `ET_Aura`.
- **Particules en régime continu, estimées** : environ 45 pour la Flux (21 volutes, 21 poussières, 2 anneaux) et 27 pour la Pack. Calcul fait à partir des réglages, pas mesuré.

### Notes

| Critère | Pack | Flux | Commentaire |
|---|---|---|---|
| Lisibilité de la forme | 3 | 4 | Pack : forme turbulente. Flux : flammes nettes, mais **encore denses devant un personnage**. |
| Style stylisé cohérent | 3 | 5 | Flux : flammes de dessin animé, simples et lisibles. |
| Pas de coupure ni de surexposition | 4 | 4 | Aucun sprite coupé visible, mais le haut de la glace sort du cadre sur certaines vues. Base des flammes claire. |
| Timing | 4 | 4 | Montée sur environ 1 s, puis boucle. L'arrêt n'a pas été filmé. |
| Couleur pilotée par `User.Color` | 3 | 4 | Flux : vue sur la glace, avec quelques reflets clairs. **Pack : reliée, mais jamais vue dans une autre couleur.** |
| Perf (configuration) | 4 | 4 | Lumière dynamique retirée. Flammes translucides superposées : surcoût possible, non mesuré. |
| **Moyenne** | **3,5** | **4,2** | |

### Itérations

- **v1** : Pack neutre et volutes Flux. Flammes trop opaques, reflets blancs sur l'anneau de la glace.
- **v2 (gardée)** : reflets du matériau très réduits (Pack et anneau de la Flux). Volutes plus fines (0,38 au lieu de 0,5), plus transparentes (0,45 au lieu de 0,8) et plus nombreuses (3 au lieu de 2). Pas de 3e itération.

### Problèmes corrigés

1. **Masque mal recadré** : le fond de l'image Flux n'était pas noir pur (jusqu'à environ 50 sur 255 par endroits). Le script `nettoyer_flamme.py` (noir à 55, bas fondu sur 35 % de la hauteur) l'a corrigé. La première version, `T_Aura_Flux_gris.png`, n'est pas utilisée.
2. **`smoothstep` refusé par le moteur CPU (Vector VM)** : erreur trouvée dans le log. Elle n'est pas apparue dans l'étape où je l'avais ajoutée, seulement à la suivante. Remplacé par `saturate`. L'effet en erreur n'a pas été enregistré par mon script.

### Texture Flux retenue

- **Image 1, seed 120701** (demande `20261201-194500-aura-flamme`, 4 images, seeds 120701 à 120704, aucune erreur, 78,6 s). Choisie sur miniatures ; je n'ai pas testé les trois autres dans l'effet.
- Préparation : `nettoyer_flamme.py`, puis `preparer_sprite.py` (256 x 512, `garder_ratio`, marge 0,06, flou 1,2). Fichier : `T_Aura_Flux_v2_gris.png`. Bords à 0. Import sans sRGB, `TC_Default`, clamp.

Prompt :

> A grayscale image of one single stylized energy wisp for an anime video game power aura, seen straight from the front, vertical and centered in a square frame. The wisp is one tall, smooth, flowing flame-like shape that rises upward: its base is wide and soft, its body bends in one gentle S-shaped curve, and it ends at the top in one or two thin pointed tips. The inside of the shape is bright white near the center and fades smoothly and continuously through gray to nearly black at its outer edges, in a simple, clean, hand-painted style. The lower part of the wisp fades out softly into black, with no hard bottom edge. The wisp fills about three quarters of the image height, with an empty margin on every side so that nothing touches the edges of the frame. The whole image is strictly grayscale. The background is completely flat pure black, with no candle, no wood, no smoke, no sparks, no character, no flower, no text, no frame and no watermark.

### Limites

- **Pas testé** : l'aura sur un personnage (visibilité, déplacement), son arrêt, `ET_Aura` en jeu (copie d'`ET_Impact`, pas réglée pour un effet en boucle), une autre valeur de `User.LifeTime`, une échelle supérieure à 1,2.
- **Échelle** : l'accélération et les mouvements d'orbite des poussières ne suivent pas `User.Scale`, ni la hauteur de départ des meshes.
- **Compilation** : 0 erreur. 6 avertissements pour la Pack, 4 pour la Flux et pour la glace. J'ai lu ceux de la Flux pendant l'erreur : modules et entrées dépréciés du pack, dans `dust_sq` et `ground`. Je n'ai pas relu le détail des autres.
- **Bounds fixes** : la Pack s'affiche à y = -2000, la Flux à y = 0 et la glace à y = 2000.
- **Temps de la planche** : estimés à partir du log (106 images x 0,016 s pour 48 captures), pour la ligne Pack. Flux et glace sont environ 35 et 71 ms plus tard.
