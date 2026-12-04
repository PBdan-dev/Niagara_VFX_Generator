# Boule de feu composée (2026-12-01)

Demande transmise par le coordinateur. **Note : 4,3 / 5** (mon jugement sur les captures).

| Fichier | Chemin |
|---|---|
| Blueprint | `/Game/VFXCreator/Composed/BP_VFXC_Fireball` |
| Planche | `previews\composes\Fireball.png` (8 instants : TIR, VOL, IMPACT, DISSIPATION) |
| GIF et vidéo | `previews\composes\Fireball.gif` (5,7 Mo) et `Fireball.mp4` (0,2 Mo) |
| Script du graphe | `scripts\unreal\fireball_graphe_v4.py` (écrit après coup à partir de la v2, syntaxe vérifiée, jamais exécuté) ; `fireball_graphe_v2.py` est une version antérieure |

## Méthode : Blueprint acteur, sans repli Niagara

Tout a été fait par MCP : création du Blueprint, composants, variables, graphe, compilation et placement dans le niveau. Les 16 templates ne sont pas modifiés : le Blueprint change seulement `User.Color`, `User.Scale` et parfois `User.LifeTime` sur les systèmes qu'il lance.

**Au lancement de l'acteur (`BeginPlay`)**
1. **Tir** : `NS_T_Impact_Flux` (x1,8, 0,2 s). La boule (`NS_T_Projectile_Flux`) part vers l'avant de l'acteur (+X).
2. **Vol** : `ProjectileMovement` à 1667 cm/s, sans gravité, pendant `DureeVol` (0,6 s). Cela donne environ 10 m.
3. **Impact** : la boule s'arrête, s'éteint et devient invisible. Apparaissent alors `NS_T_Impact_Flux` (x3), `NS_T_Shockwave_Flux` (x1), une boule de flammes faite avec `NS_T_Smoke_Flux` en couleur feu (x1, 0,6 s) et `NS_T_Sparks_Flux` (x0,9).
4. **Fumée**, 0,12 s plus tard : `NS_T_Smoke_Flux` brune (x1,1, 1,2 s). L'acteur est supprimé 2 s après.

**Variables réglables sur chaque acteur** : `CouleurFeu` (1.6 / 0.45 / 0.06), `CouleurFumee` (0.22 / 0.13 / 0.09), `DureeVol` (0,6 s) et `Echelle` (1,0). `Echelle` ne change ni la vitesse ni la distance. Une autre `DureeVol` change la distance, pas la vitesse.

## Itérations

- **v1** : fonctionne dès le premier essai. La boule reste visible après l'impact, les flashs sont faibles, la fumée est coupée par le sol et il n'y a pas de phase de flammes.
- **v2** : boule masquée à l'impact, flashs agrandis (impact x5), boule de flammes ajoutée, effets relevés de 110 cm. La fumée passe devant les flammes, puis derrière.
- **v3** : ordre d'affichage fixé (onde 0, fumée 1, flammes 2, étincelles 3, éclat 4) et fumée retardée de 0,12 s. Plus de saut visible dans les vues regardées, mais de gros ovales clairs, sans doute les étincelles de l'impact à x5.
- **v4 (retenue)** : impact à x3. Les gros ovales ont disparu. Il reste quelques étincelles rondes et l'onde est très claire au début.

| Critère | Note |
|---|---|
| Lisibilité | 5 |
| Timing | 4 |
| Cohérence des couleurs | 5 |
| Pas de surcharge ni de surexposition | 3 |
| **Moyenne** | **4,3** |

## Coût estimé, à partir de la configuration (pas mesuré)

- **Systèmes** : 5 lancés à l'impact au total (4 tout de suite, la fumée 0,12 s plus tard). La boule masquée peut encore être simulée : jusqu'à 6 actifs.
- **Particules** : environ 107 lancées à l'impact au total (impact environ 34, onde 1, flammes 14, étincelles 44, fumée 14), sans celles de la boule et du tir. Toutes ne sont pas forcément visibles en même temps.
- **GPU** : le template Impact a 2 emitters GPU, et il est lancé deux fois (tir et impact). Les autres systèmes d'impact sont sur CPU.
- **Blueprint** : mon graphe n'utilise pas d'événement Tick, mais `ProjectileMovement` se met à jour à chaque image pendant le vol.

## Limites

- **Pas de collision** : l'impact se déclenche après `DureeVol`, pas au contact d'un objet. Pour le jeu, il faudra ajouter une collision et déclencher l'impact à son contact.
- **Pas testé** : plusieurs boules à la fois, réseau, réutilisation des systèmes (pooling), autres échelles, durées ou couleurs, Effect Types en jeu et coût réel.
- **Onde** : elle reste horizontale. Elle est conçue pour un impact au sol, pas contre un mur.
- **Boule masquée** : sa traînée disparaît d'un coup à l'impact.
- **Temps** : estimés à partir du log (221 images x 10 ms pour 62 vues, environ 36 ms par vue). La vitesse du GIF et de la vidéo vient de cette estimation.
- **Captures v4** : une seule prise. Les particules aléatoires changent à chaque lancement.

## Capacités MCP découvertes

- **Blueprint : oui.** `BlueprintTools` permet de créer un Blueprint, d'ajouter des variables, d'écrire un graphe complet dans un langage texte (`write_graph_dsl`, doc avec `get_graph_dsl_docs`) et de le compiler. `ActorTools.add_component` ajoute les composants. `ObjectTools.set_properties` règle leurs valeurs et les valeurs par défaut du Blueprint.
- **Nœuds Niagara utilisés** : `Niagara|SpawnSystematLocation`, `Niagara|SetNiagaraVariable(LinearColor)` et `(Float)`, avec des noms comme `User.Color`.
- **Réécriture** : j'ai supprimé les anciens nœuds du graphe, sauf les événements, avant chaque nouvelle version. Je n'ai pas testé si `write_graph_dsl` les aurait remplacés seul.
- **Noms de fichiers** : Unreal a écrit `_fb.txt` au lieu de `_FB.txt` pour les captures. Windows les lit quand même, mais un motif `*_FB.txt` dans Bash ne les trouve pas.
- **HLSL Niagara sur CPU** : `smoothstep` ne compile pas (Vector VM). Utiliser `saturate`.

## Prochaine combinaison conseillée

**Coup d'épée enflammé** : Slash + Impact + Étincelles + courte boule de flammes. Elle reprend la couleur feu et l'ordre d'affichage de cette boule de feu, et le Slash n'a pas encore été utilisé dans un effet composé.
