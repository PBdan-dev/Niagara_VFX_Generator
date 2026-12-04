# Effect Type et comparaison de 4 impacts (2026-11-29)

Travail demandé par l'assistant du projet. Quand ce rapport a été écrit, PB n'avait répondu ni sur l'Effect Type, ni sur le choix de la base.

**Mise à jour du 30/11 :** l'assistant du projet a indiqué que PB a choisi la base C. Le `NS_T_Impact` de ce rapport s'appelle maintenant `NS_T_Impact_A_BasicHit_old`. Voir `2026-11-30_template_impact_base_C.md`.

## 1. Effect Type `/Game/VFXCreator/EffectTypes/ET_Impact`

| Réglage | Valeur (relue dans l'éditeur) |
|---|---|
| Culling par distance | 5000 cm |
| Budget d'instances | 32, toutes instances de `ET_Impact` confondues |
| Spawn en Low / Medium / High et plus | x0,5 / x0,75 / x1 |
| `updateFrequency` | SpawnOnly : contrôle au lancement de l'effet seulement |
| `cullReaction` | DeactivateImmediate |
| `bAllowCullingForLocalPlayers` | false : les effets liés au joueur local ne sont pas soumis au culling |
| `significanceHandler` | Aucun |
| Culling par visibilité, budget global | Désactivés |

- Assigné à `NS_T_Impact` et `NS_Impact_Ice_01`. Les deux ont été vérifiés (0 erreur, toujours 3 avertissements et 2 infos) puis enregistrés. Leurs User Parameters n'ont pas changé.
- `bOverrideScalabilitySettings` est à false sur les deux systèmes.
- **Non testé en jeu** : le culling, la limite de 32 et la réduction du spawn. Je n'ai pas trouvé d'outil pour changer le niveau de qualité dans les toolsets décrits. À vérifier en Low : ce que devient un burst d'une seule particule (flash, flamme) avec x0,5.
- Comme les effets liés au joueur local échappent au culling, le budget de 32 n'est pas un plafond strict.
- **Niveaux de qualité** : les masques Low (-31) et Medium (-30) reprennent le codage de l'Effect Type du pack. Pour « High et plus », j'ai utilisé -4, déduit de ce codage. À vérifier dans l'éditeur.
- **Création** : la création directe donne une erreur : `NiagaraEffectType ... cannot be stored in a DataAsset`. Mon script prévoyait alors de dupliquer `/Game/SlashTrail_SoftTofu/Niagara/NET_UEFN_Default_SoftTofu`. Le log confirme l'enregistrement de `ET_Impact`, mais pas de quelle étape il vient ; la duplication est l'explication la plus probable. L'asset a la bonne classe, tous les réglages du tableau ont été relus et il ne dépend d'aucun asset de pack. Celui du pack n'a pas été modifié.

## 2. Comparaison

Niveau : `/Game/VFXCreator/Maps/L_VFXCompare_Impact`. Les effets sont les originaux des packs, placés sans modification.

| | Effet | Emitters actifs | Simulation | Renderers | Particules max (théorique) | User Parameters |
|---|---|---|---|---|---|---|
| A | `NS_BasicHit` | 3 | 3 CPU | 3 sprites | ~253 | `LifeTime` |
| B | `NS_Hit` | 6 | 6 CPU | 6 sprites | ~70 | `Color01`, `Color02`, `Scale` |
| C | `NS_Sword_Impact` | 6 (+ 5 désactivés) | 4 CPU + 2 GPU | 6 sprites | 34 | aucun |
| D | `NS_Hit_Ice_Once` | 3 | 1 CPU + 2 GPU | 2 sprites + 1 mesh | ~104 | 13, dont couleur, tailles, durées et nombres |

Chemins :
- A : `/Game/sA_Megapack_v1/sA_StylizedAttacksPack/FX/NiagaraSystems/NS_BasicHit`
- B : `/Game/sA_Megapack_v1/sA_Projectilevfx/Vfx/Fx/Niagara_Systems/NS_Hit`
- C : `/Game/Hack_And_Slash_FX/VFX_Niagara/Impacts/NS_Sword_Impact`
- D : `/Game/SlashTrail_SoftTofu/Niagara/Ice/NS_Hit_Ice_Once`

Le nombre de particules est **calculé, pas mesuré**. Il additionne les bursts (valeur haute quand c'est une plage) et les SpawnRate multipliés par la durée de boucle, sans retirer les particules déjà mortes. Seuls les modules de spawn de l'étape Emitter Update ont été relevés.

Aucun des 4 originaux n'a de bounds fixes au niveau du système. Seul D a un Effect Type, celui de son pack. Je n'ai mesuré aucun temps CPU ou GPU.

### Ce que montrent les images

- **A** : petit, avec un anneau net, un centre lumineux et des étincelles. Son centre est surexposé et les bords de son anneau sont légèrement aplatis : **ces défauts d'Ice_01 étaient déjà dans l'original**. L'aplatissement se voit davantage sur Ice_01. Voir `anneau_original_vs_ice.png` (original à gauche, Ice_01 à droite, échelles différentes).
- **B** : le plus grand et le plus dessiné, en forme de fleur. Sa couleur et son échelle sont déjà exposées, mais je n'ai pas vérifié quels emitters elles pilotent. À l'instant 3, sa partie basse est coupée, probablement par le sol.
- **C** : petit, discret et très bref. Il n'est plus visible à l'instant 3. Il n'a aucun User Parameter.
- **D** : le plus lumineux, très surexposé au début. Il est déjà sur le thème de la glace, avec des fragments en mesh et 13 paramètres.

### Méthode et limites

- **Première version écartée** : C était presque fini dès la première image, et B débordait sur ses voisins.
- **Version gardée** : effets plus espacés, une vue par effet, même distance (1100 cm) et même champ. Les tailles sont donc comparables dans la planche.
- **Instants** : une session Simulate par ligne, au ralenti. Les quatre effets d'une ligne sont capturés dans le même script, l'un après l'autre. **Correction du 30/11 :** ils ne sont pas exactement au même instant. Le monde avance pendant le script : environ 15 images à 2 ms d'après le log, soit un décalage d'environ 0,03 s au plus. Délais réels demandés : 0,1 / 0,5 / 1,2 / 3 s. Ce n'est pas l'âge des effets. D'après le log, l'instant 3 est à environ 0,24 s et l'instant 4 à environ 0,49 s pour la première capture ; je n'ai pas calculé les deux autres. L'aléatoire peut changer d'une ligne à l'autre.
- **« Pic »** : il n'arrive pas au même moment pour chaque effet. La planche montre donc 4 instants, de « 1 début » à « 4 fin », sans ligne « pic ».
- **Ralenti** : j'ai mis `maxUndilatedFrameTime` à 0,002 s dans ce niveau pendant les captures. La valeur d'origine (0,4 s) est remise, relue et enregistrée.
- Les images viennent de la vue de l'éditeur. De petits traits clairs apparaissent au sol dans certaines cases de A et C ; je n'ai pas cherché leur origine.

## 3. Fichiers

Dans `C:\Users\pbdan\Claude_Files\Claude_Projects\Niagara VFX Creator\` :
- Planche : `previews\compare_impact\v2_planche.png`
- 16 vignettes : `previews\compare_impact\v2_m1..m4_A..D_<nom>.png`
- Gros plan de l'anneau : `previews\compare_impact\anneau_original_vs_ice.png`
- Script : `scripts\planche_compare_impact_v2.py`. Il lit des captures temporaires : il faut les refaire, ou les reprendre dans `_a_supprimer`, pour le relancer.

La première version, la planche d'essai, son script et les captures base64 sont dans `C:\Users\pbdan\Claude_Files\_a_supprimer\Niagara_VFX_Creator_2026-11-29\compare_impact\`. Rien n'a été supprimé.

## 4. Contrôles

- Après le travail dans l'éditeur, aucune modification en attente sur les 4 originaux, l'Effect Type du pack, `ET_Impact`, les deux niveaux, `NS_T_Impact` et `NS_Impact_Ice_01`.
- `L_VFXPreview` n'avait pas de modification en attente avant l'ouverture du niveau de comparaison.
- Port 8001 uniquement. Je n'ai rien lu ni écrit dans les dossiers de Deeper et de Migrate_Project.
- Simulate est arrêté et `L_VFXCompare_Impact` est resté ouvert dans l'éditeur.

## 5. Décisions pour PB

1. **Base** : A, B, C ou D ? Pour un impact de glace, je recommande **D** : il est déjà sur ce thème et c'est celui qui expose le plus de paramètres. Il faudra réduire sa luminosité et vérifier ses 2 emitters GPU sur la cible. Pour un style plus dessiné, plutôt B.
2. **`ET_Impact`** : ces réglages conviennent-ils ? Sinon, ils se changent dans l'asset, ou l'Effect Type peut être retiré des deux effets.
