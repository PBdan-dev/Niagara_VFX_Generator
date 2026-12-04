# Test MCP Niagara dans VFX_Lab (2026-11-29)

## Résumé

- Le serveur Unreal MCP répond sur le port 8001. Le log confirme que c'est bien `VFX_Lab.uproject`. Je n'ai pas contacté le port 8000.
- Le MCP permet de dupliquer, lire, modifier, compiler et enregistrer des Niagara Systems.
- Le template `NS_T_Impact` et la variante `NS_Impact_Ice_01` sont créés. Les deux compilent avec 0 erreur. Il reste 3 avertissements et 2 infos, déjà présents avant mes changements.
- La variante a été vue en mode Simulate et capturée.
- Non disponible ou non fait : Python éditeur libre (`import unreal` refusé), commandes console (aucun outil trouvé dans les toolsets décrits), mesure du coût en ms (non faite). Aucun Effect Type n'est assigné.

## 1. Connexion et toolsets

Log : `Starting MCP server on port 8001`, puis `Created new HttpListener on 127.0.0.1:8001`.

### Toolsets décrits (`describe_toolset`)

| Toolset | Utilité |
|---|---|
| `NiagaraToolsets.NiagaraToolset_System` | Systems, emitters, modules, inputs, renderers, User Parameters, compilation |
| `NiagaraToolsets.NiagaraToolset_Component` | Composant placé : `SetSystem`, `SetVariable`, `GetVariable`, `GetUserVariables` |
| `NiagaraToolsets.NiagaraToolset_Info` | Valeurs d'enum |
| `NiagaraToolsets.NiagaraToolset_Blueprint` | Blueprint autour d'un NS (non testé) |
| `NiagaraToolsets.NiagaraToolset_Assets` | Recherche de modules Niagara (non testé) |
| `editor_toolset.toolsets.asset.AssetTools` | Recherche, duplication, enregistrement, fichiers texte |
| `editor_toolset.toolsets.data_asset.DataAssetTools` | Création de Data Assets (non testé) |
| `editor_toolset.toolsets.material.MaterialTools` | Graphes de matériaux (non testé) |
| `editor_toolset.toolsets.material_instance.MaterialInstanceTools` | Material Instances (non testé) |
| `editor_toolset.toolsets.scene.SceneTools` | Niveaux et acteurs ; pas d'outil « nouveau niveau » |
| `editor_toolset.toolsets.actor.ActorTools` | Composants, transforms, bounds |
| `editor_toolset.toolsets.object.ObjectTools` | Propriétés d'un UObject |
| `EditorToolset.EditorAppToolset` | Caméra, captures, PIE/Simulate, recherche de CVars (pas d'écriture) |
| `EditorToolset.LogsToolset` | Lecture du log |
| `editor_toolset.toolsets.programmatic.ProgrammaticToolset` | Script Python en sandbox qui enchaîne des appels d'outils |
| `ToolsetRegistry.AgentSkillToolset` | Skills fournis par l'éditeur |
| `PhysicsToolsets.PhysicsAssetToolset` | Décrit aussi, sans rapport avec ce test |

### Autres toolsets listés, non décrits

- `DataRegistryToolset.DataRegistryTools`
- `GameplayTagsToolset.GameplayTagsToolset`
- `AutomationTestToolset.AutomationTestToolset`
- `SemanticSearchToolset.SemanticSearchToolset`
- `DataflowAgent.DataflowAgentToolset`
- `ConfigSettingsToolset.ConfigSettingsToolset`
- `GameFeaturesToolset.GameFeaturesToolset`
- `PluginToolset.PluginToolset`
- `WorldConditionsToolset.WorldConditionTools`
- `GASToolsets.GameplayCueToolset`, `GASToolsets.AttributeSetToolset`, `GASToolsets.AbilitySystemInspectorToolset`
- `PCGToolset.PCGToolset`, `PCGToolset.PCGSpatialToolset`
- `SlateInspectorToolset.SlateInspectorToolset`
- `UMGToolSet.UMGToolSet`
- `state_tree_toolset.toolsets.state_tree.StateTreeTools`
- `conversation_toolset.toolsets.conversation.ConversationTools`
- `aimodule_toolset.toolsets.behavior_tree.BehaviorTreeTools`
- `editor_toolset.toolsets.` : `blueprint.BlueprintTools`, `curve_table.CurveTableTools`, `data_table.DataTableTools`, `primitive.PrimitiveTools`, `skeletal_mesh.SkeletalMeshTools`, `static_mesh.StaticMeshTools`, `string_table.StringTableTools`, `texture.TextureTools`
- `animation_toolset.toolsets.` : `controlrig.ControlRigTools`, `sequencer.SequencerTools`, `keyframing.SequencerKeyframingTools`, `controlrig_sequencer.SequencerControlRigTools`, `outliner.SequencerOutlinerTools`, `conditions.SequencerConditionTools`, `custom_bindings.SequencerCustomBindingTools`, `import_export.SequencerImportExportTools`

Skills de l'éditeur lus avant de travailler : fundamentals, optimization, renderers, level_placement.

## 2. Capacités Niagara

| Test | Résultat | Détail |
|---|---|---|
| (a) Dupliquer un NS | Oui | `AssetTools.duplicate` |
| (b) Lister emitters, modules et valeurs | Oui | `GetSystemSummary`, `GetEmitterTopology`, `GetEmitterInputValues`, `GetDynamicInputChain`. Certains inputs reviennent en type « Unsupported ». |
| (c) Lire et écrire des User Parameters | Oui | Sur l'asset : `GetUserVariables`, et `AddUserVariables` (ajoute ou remplace). Sur le composant : lecture testée, `SetVariable` non testé. |
| (c bis) Relier un paramètre à un module | Oui | `SetStackInputData`, par lien direct ou par expression HLSL |
| (d) Changer le matériau d'un renderer | Oui | `SetRendererData` sur `NS_Test_Capabilities` : `MI_Hit_1` remplacé par `MI_Radial_2`, relu et compilé sans erreur. Rendu non regardé. |
| (e) Python éditeur | **Non** par l'outil de script testé | Erreur ci-dessous. `unreal.NiagaraPythonEmitter` n'a donc pas pu être testé. Aucun autre outil Python trouvé dans les toolsets décrits. |
| Bounds fixes | Oui | `SetSystemData`, au niveau du système |
| Compilation et problèmes du stack | Oui | `GetSystemCompileState` et `GetStackIssues` |

Erreur exacte du test (e) :

```
Import of 'unreal' is not permitted. Allowed modules: frozenset({'re', 'copy', 'math', 'time', 'datetime', 'json'})
```

### Erreurs rencontrées

1. **HLSL et `Particles.Initial.*`** : `Cannot use variable in custom expression, it hasn't been encountered yet: Particles.Initial.SpriteSize`. `SetStackInputData` avait pourtant répondu sans erreur : il faut **toujours vérifier la compilation après une écriture**. Corrigé en rétablissant le lien d'origine et en appliquant `User.Scale` au spawn.
2. **`GetSystemCompileState`** a répondu une fois `UpToDate` avec `bIsCompiling` et `bIsStale` à `true`. Il faut relire jusqu'à ce que les deux soient à `false`.
3. **`get_dependencies`** a échoué sur la copie non enregistrée (`'NoneType' object is not iterable`). L'appel a réussi après enregistrement.
4. **`Component.SetSystem`** refuse le système déjà assigné : `New Niagara System is the same as the existing System.`
5. **`CaptureViewport`** exige `annotations`, pourtant facultatif dans le schéma : `input param "annotations" needs a default value`.

## 3. Ce qui a été créé

| Chemin | Contenu |
|---|---|
| `/Game/VFXCreator/Templates/Pack/NS_T_Impact` | Template |
| `/Game/VFXCreator/Generated/Pack/NS_Impact_Ice_01` | Variante glace |
| `/Game/VFXCreator/Tests/NS_Test_Capabilities` | Copie du test de matériau, peut être jetée |
| `/Game/VFXCreator/Maps/L_VFXPreview` | Niveau d'aperçu |

Source : `/Game/sA_Megapack_v1/sA_StylizedAttacksPack/FX/NiagaraSystems/NS_BasicHit`. Je l'ai choisie sur sa structure, sans comparer le rendu des candidats : 3 emitters, 1 renderer sprite chacun, et un `User.LifeTime` déjà présent.

Les copies utilisent toujours les matériaux du pack et héritent de ses emitters. Il faut donc garder le pack, ou migrer ces dépendances avec l'effet.

### User Parameters

| Paramètre | Type | Template | Ice_01 |
|---|---|---|---|
| `User.Color` (ajouté) | LinearColor HDR | 37 / 6 / 0,7 / 1 | 2 / 14 / 37 / 1 |
| `User.Scale` (ajouté) | float | 1,0 | 1,2 |
| `User.LifeTime` (existant) | float, en secondes | 0,4 | 0,4 |

J'ai gardé le nom `User.LifeTime` : les noms Niagara ne tiennent normalement pas compte de la casse (non testé ici).

### Câblage du template

- **Color** : lien direct pour le flash et les étincelles. La flamme utilise `User.Color.rgb * 93.8`, car son matériau recevait des valeurs bien plus élevées. Son facteur aléatoire d'origine est conservé.
- **Scale** : taille des 3 emitters, vitesse radiale des étincelles et décalage vertical de la flamme. La gravité, la vitesse verticale de la flamme et les rayons de spawn ne changent pas.
- **LifeTime** : flamme x1 (lien d'origine), flash x0,75, étincelles de x0,25 à x1,5. À 0,4 s, on retrouve les durées d'origine.

La couleur par défaut n'est pas identique à celle du pack :
- Étincelles : 36 / 7 / 0,7 à l'origine, 37 / 6 / 0,7 maintenant.
- Vert de la flamme (avant le facteur aléatoire) : environ 469 à l'origine, environ 563 maintenant.

Pour `Ice_01`, seules les valeurs de `User.Color` et `User.Scale` ont été changées.

## 4. Vérifications perf

Il s'agit de données de configuration. **Je n'ai mesuré aucun temps CPU ou GPU.**

| Emitter | Simulation | Renderers | Spawn |
|---|---|---|---|
| `NE_Flame_Basic_001` | CPU | 1 sprite | Burst de 1 + SpawnRate de 1/s pendant 1 s |
| `NE_Basic_Flash001` | CPU | 1 sprite | Burst de 1 |
| `NE_SimpleBurst` | CPU | 1 sprite | Burst de 250 |

| Point | Avant | Template et Ice_01 |
|---|---|---|
| Renderers au total | 3 | 3 |
| Bounds fixes du système | Non | **Oui, ±450 cm** |
| `CalculateBoundsMode` des emitters | Dynamic | Dynamic (inchangé, les bounds fixes sont sur le système) |
| Effect Type | Aucun | Aucun |
| Tri des sprites (`SortMode`) | None | Non modifié |
| `bRequireCurrentFrameData` | true | true (inchangé) |

Les ±450 cm sont une estimation d'après les vitesses et durées de vie, pas une mesure. Ils ne suivent ni `User.Scale` ni `User.LifeTime` : à revoir si ces valeurs augmentent nettement.

Pistes, non appliquées :
- **Effect Type** : le seul trouvé par la recherche est `/Game/SlashTrail_SoftTofu/Niagara/NET_UEFN_Default_SoftTofu`. Il vient d'un pack et je n'ai pas examiné ses réglages, donc je ne l'ai pas assigné. Je recommande d'en créer un pour les impacts ; le skill d'optimisation de l'éditeur demande un accord avant d'en créer un.
- **250 étincelles sur CPU** : essayer le GPU ou réduire le nombre, puis mesurer.
- **SpawnRate de la flamme** : il pourrait ajouter une flamme tardive en plus du burst. À vérifier à l'œil.

Les 3 avertissements signalent un module `InitializeParticle` déprécié, un par emitter. Pour `NE_Flame_Basic_001`, dont j'ai lu le message complet, le module est hérité et doit être corrigé dans l'emitter parent. Je n'y ai pas touché : c'est un asset du pack.

## 5. Niveau et capture

- **Niveau** : duplication de `/Engine/Maps/Templates/Template_Default`, avec sol et lumière. J'y ai ajouté `FX_Impact_Ice_01` et la caméra `Cam_VFXPreview`.
- **Niveau remplacé** : pour l'ouvrir, j'ai remplacé `/Temp/Untitled_1`, qui était marqué comme modifié. Le log montre que l'éditeur l'avait chargé au démarrage depuis le modèle Open World. Je n'y ai vu aucun acteur ajouté, mais je n'ai pas comparé les propriétés de chaque acteur. Il n'a pas été enregistré.
- **Capture** : `C:\Users\pbdan\Claude_Files\Claude_Projects\Niagara VFX Creator\previews\NS_Impact_Ice_01_sim_01.png`, 3051 x 1096 px. Elle vient de la vue de l'éditeur, placée presque comme `Cam_VFXPreview`, et non de la caméra elle-même.

Les 3 premières captures, hors Simulate, ne montraient aucune particule. Méthode qui a marché :
1. `StartPIE` avec `bSimulate=true` et `warmupSeconds=0.1`.
2. `CaptureViewport` dans un appel séparé, avec écriture du base64 par `write_file` dans `VFX_Lab\Saved`.
3. `StopPIE`.
4. Décodage avec `scripts\decoder_captures.py`.

Cette méthode a fonctionné au seul essai fait. Le moment exact de l'effet capturé n'est pas contrôlé.

### Ce que montre l'image

- L'anneau, la flamme et les étincelles sont bien bleu glacé.
- **Anneau** : ses bords sont aplatis, il paraît coupé par les limites du sprite. Je n'ai pas comparé avec l'original, donc je ne sais pas si cela vient du pack.
- **Cœur** : il est presque blanc, surexposé. Baisser `User.Color`, ou le facteur 93,8 pour la flamme seule.
- La capture ne montre qu'un instant. Je n'ai ni vérifié toute l'animation, ni affiché le template ou l'original.

## 6. Contrôles finaux

- Les 4 assets créés n'ont aucune modification en attente. Le `.umap` sur disque contient bien l'effet et la caméra.
- Dans `VFX_Lab\Content`, aucun fichier hors de `VFXCreator` n'a une date de modification postérieure à 23:46. Mon travail dans l'éditeur a commencé après.
- Le NS source et ses 3 emitters parents n'avaient aucune modification en attente après la création des copies.
- Je n'ai rien lu ni écrit dans les dossiers de Deeper et de Migrate_Project. Leurs noms apparaissent seulement dans la liste des projets récents du log de VFX_Lab.
- Simulate est arrêté et `L_VFXPreview` est resté ouvert dans l'éditeur.
- Hors d'Unreal, j'ai créé `scripts\decoder_captures.py`, la capture et ce rapport.
- Mes 3 captures sans particules et les 3 fichiers base64 sont dans `C:\Users\pbdan\Claude_Files\_a_supprimer\Niagara_VFX_Creator_2026-11-29\`. Rien n'a été supprimé.

## 7. Blocages et décisions pour PB

1. **Effect Type** : d'accord pour en créer un dédié aux impacts sous `/Game/VFXCreator/` ?
2. **Rendu** : la base `NS_BasicHit` convient-elle, ou faut-il en essayer une autre ? Si elle convient, je corrigerais d'abord l'anneau et la surexposition.
3. **Python éditeur** : indisponible par l'outil testé. Ce n'est pas bloquant pour créer des variantes par paramètres.
4. **Perf réelle** : il reste à mesurer les temps CPU et GPU dans l'éditeur. Je n'ai pas trouvé d'outil pour cela dans les toolsets décrits.

## Mise à jour du 2026-12-02 : capacités découvertes depuis

- **Blueprint : possible.** `BlueprintTools` permet de créer un Blueprint, d'ajouter des variables et de les rendre réglables par acteur. Un graphe complet s'écrit dans un langage texte avec `write_graph_dsl` (doc : `get_graph_dsl_docs`), puis on le compile. `ActorTools.add_component` ajoute des composants (Niagara, ProjectileMovement). `ObjectTools.set_properties` sur l'objet par défaut règle les valeurs. Exemple : `/Game/VFXCreator/Composed/BP_VFXC_Fireball`.
- **Modules Niagara** : `AddModule` ajoute un module à la fin d'une pile (`moduleName` vide). Chemins utiles :
  - `/Niagara/Modules/Update/Color/ScaleColor` ;
  - `/Niagara/Modules/Update/Orientation/SpriteRotationRate` ;
  - `/Niagara/Modules/Update/Renderers/Sprite/SpriteFacingAndAlignment`, avec les entrées `WriteFacing` et `Sprite Facing`.
- **Orientation d'un sprite** : le rendu sprite n'a pas de propriété de vecteur. En `CustomFacingVector`, il lit `Particles.SpriteFacing`, écrit par le module ci-dessus.
- **Faisceau** : emitter moteur `/Niagara/DefaultAssets/Templates/Emitters/StaticBeam`. `BeamEmitterSetup` est dans la pile Emitter Update, et `BeamWidth` dans Particle Spawn : sa valeur est donc fixée à la naissance.
- **Recherche de modules** : `NiagaraToolset_Assets.FindNiagaraScripts` demande tous ses paramètres (`folderPath`, `name`, `usages`, `visibilities`, `moduleUsageBitmask`, `bRecursive`, `bIncludeDeprecated`).
- **Vector VM (CPU)** : `smoothstep` est refusé. `saturate`, `pow`, `sin`, `frac`, `Particles.Age` et `Particles.UniqueID` passent.
- **Noms de fichiers** : `write_file` peut écrire le nom en minuscules (`_FB` devient `_fb`). Windows les lit quand même, mais Bash les cherche en respectant la casse.
