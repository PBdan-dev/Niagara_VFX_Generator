# Nouveau template Impact, base C (2026-11-30)

Base : `/Game/Hack_And_Slash_FX/VFX_Niagara/Impacts/NS_Sword_Impact`. Le choix de C par PB m'a été transmis par l'assistant du projet. La planche `v3_planche.png` n'a pas été assemblée : la demande a été annulée.

## 1. Fichiers Unreal

| Chemin | Contenu |
|---|---|
| `/Game/VFXCreator/Templates/Pack/NS_T_Impact` | **Nouveau template**, copie de C |
| `/Game/VFXCreator/Generated/Pack/NS_Impact_Ice_02` | **Variante glace** |
| `/Game/VFXCreator/Templates/Pack/NS_T_Impact_A_BasicHit_old` | Ancien template, renommé |
| `/Game/VFXCreator/_Redirecteurs/NS_T_Impact_redir` | Redirecteur laissé par le renommage, conservé pour ne rien supprimer |
| `/Game/VFXCreator/Maps/L_VFXCompare_AvantApres` | Niveau des captures, à fond gris |
| `/Game/VFXCreator/Materials/MI_Backdrop_Gris` | Matériau du fond |

`NS_Impact_Ice_01` reste une copie indépendante de l'ancien template. Les copies de C utilisent toujours les matériaux du pack : il faut le garder, ou migrer ces dépendances avec l'effet.

## 2. Paramètres

| Paramètre | Type | Template (rendu d'origine) | `Ice_02` |
|---|---|---|---|
| `User.Color` | LinearColor | 1 / 1 / 1 / 1 | 0,15 / 0,55 / 1,6 / 1 |
| `User.Scale` | float | 1,0 | 1,2 |
| `User.LifeTime` | float, en secondes | 0,2 | 0,2 |

- **`User.Color` est une teinte.** Elle multiplie la couleur des 6 emitters, courbes comprises, par `Scale RGB` dans `ScaleColor`. C'est ce qui garde les couleurs d'origine par défaut. **Son alpha n'est pas utilisé.**
- **`User.Scale`** : tailles, vitesse et rayon de spawn des étincelles, et seuil de vitesse qui les étire. La gravité et le freinage ne changent pas. Pour les étincelles, la taille passe par `Sprite Size Modulation`, dans le module qui calcule la taille selon la masse. Je n'ai pas mesuré que leur taille suit exactement l'échelle.
- **`User.LifeTime`** : durée de vie des particules des 6 emitters, avec un ratio pour chacun (de x0,75 à x2). Les durées de boucle des emitters ne changent pas. Je n'ai pas testé d'autre valeur que 0,2.

`Ice_02` est une copie du template. Seuls `User.Color` et `User.Scale` ont changé.

## 3. Perf (configuration, aucun temps mesuré)

| Emitter | Simulation | Particules max | Bounds fixes |
|---|---|---|---|
| `Impact_Glow` | CPU | 1 | ±300 cm |
| `Impact_Chromatic_Flare` | CPU | 1 | ±300 cm |
| `Impact_Flare_Purple` | CPU | 1 | ±300 cm |
| `Impact_Line` | CPU | 1 | ±300 cm |
| `Impact_Sparks_Stretched_1` | GPU | 15 | ±900 cm |
| `Impact_Sparks_Stretched_2` | GPU | 15 | ±1200 cm |

- **Total** : 6 emitters, 6 renderers sprite, **34 particules max**, d'après les bursts. Les 5 emitters désactivés ont été retirés.
- **Bounds** : dans le pack, les deux emitters GPU étaient à ±100 cm. Dans le cas extrême, sans compter la gravité, leurs étincelles parcourent environ 660 et 890 cm à l'échelle 1. J'ai donc agrandi ces bounds. Les valeurs couvrent l'échelle 1,2, mais **elles ne suivent ni `User.Scale` ni `User.LifeTime`** : à revoir au-delà. Les ±300 cm des emitters CPU sont une marge estimée. Des bounds plus grands gardent l'effet actif un peu plus longtemps hors écran.
- **GPU** : 15 particules max par emitter, c'est peu. Le skill d'optimisation de l'éditeur conseille le GPU au-delà d'environ 100 particules. Passer les étincelles sur CPU est à tester ; je ne l'ai pas fait, pour garder le rendu d'origine.
- **`ET_Impact`** est assigné au template et à `Ice_02`. Le culling et la réduction du spawn ne sont toujours pas testés en jeu.

## 4. Vérifications

- **Template** : compilation vérifiée après chaque retrait d'emitter, puis après chaque groupe de changements (paramètres, couleur, échelle CPU, échelle GPU, durée, bounds, Effect Type). Je ne l'ai pas vérifiée après chaque valeur isolée. Toujours 0 erreur.
- **Avertissements** : 10 sur la copie d'origine, 6 après le retrait des 5 emitters (aussi sur `Ice_02`). Ils concernent tous `InitializeParticle001` et viennent du pack.
- **`Ice_02`** : 0 erreur, compilation à jour, puis enregistrement.
- **Original** : aucune modification en attente. Dans `VFX_Lab\Content`, aucun fichier hors de `VFXCreator` n'a changé depuis 23:46 le 29/11.
- **Rendu par défaut** : sur `controle_template_vs_original.png`, le template a le même type de rendu que l'original. Par construction, les valeurs par défaut redonnent les réglages d'origine, à l'arrondi près. Comme les étincelles sont aléatoires et les captures décalées d'environ 13 ms, **je ne peux pas certifier des images identiques**. À 0,18 s, le halo encore visible sur l'original ne l'est plus sur le template ; ce décalage peut l'expliquer.

## 5. Planches

Dans `C:\Users\pbdan\Claude_Files\Claude_Projects\Niagara VFX Creator\previews\compare_impact\` :
- **`original_vs_claude.png`** : la planche demandée, original en haut et `Ice_02` en bas.
- `controle_template_vs_original.png` : contrôle du rendu par défaut.

Comment les lire :
- **Une ligne = un effet. Une colonne = un instant.** On compare les deux images d'une même colonne.
- **Cadrage** : même fond, même distance (350 cm) et même champ, avec une vue par effet, recadrée en carré. Des étincelles sortent du cadre.
- **Temps** : calculés pour la première capture de chaque colonne (l'original), soit le nombre d'images du log x 2 ms : 11, 29, 56 et 91 images, donc 0,022 / 0,058 / 0,112 / 0,182 s. Ce calcul suppose que l'effet démarre avec le monde. `Ice_02` est environ 7 ms plus tard.
- **Aléatoire** : chaque colonne vient d'un lancement différent. Les étincelles ne se suivent donc pas d'une colonne à l'autre.
- **Bandeau « seuls 2 paramètres changent »** : c'est exact pour les réglages visuels. Les bounds, l'Effect Type et les emitters désactivés retirés diffèrent aussi de l'original.

Script : `scripts\planche_original_vs_claude.py`. Il lit des captures temporaires, maintenant rangées dans `_a_supprimer`.

## 6. Problèmes rencontrés

1. **Redirecteur** : le renommage en laisse un à l'ancien nom, ce qui gêne la création du nouveau template. Le niveau pointait encore dessus sur le disque. Je l'ai relié à l'ancien template renommé et enregistré, j'ai vérifié que plus rien n'utilisait le redirecteur, puis je l'ai déplacé.
2. **Compilation de `Ice_02` bloquée** : `GetSystemCompileState` a dépassé 120 s deux fois. Après ouverture de l'effet dans l'éditeur Niagara (`OpenEditorForAsset`), il a compilé en 1,9 s. Si cela se reproduit, ouvrir l'effet avant de vérifier. La cause n'est pas connue.
3. **Cadence basse pendant les captures** : le log indique « max tick rate 3 ». La cause n'est pas vérifiée. J'ai adapté les délais.
4. **Dernier instant** : l'outil a signalé un délai dépassé au lancement, mais Simulate tournait et les captures ont été faites.
5. **Ralenti** : `maxUndilatedFrameTime` a été modifié pendant les captures, puis remis à 0,4 s, relu et enregistré.

À la fin des captures, Simulate était arrêté et le niveau `L_VFXCompare_AvantApres` ouvert. J'ai aussi ouvert l'éditeur de `Ice_02`. Je n'ai utilisé que le port 8001, et je n'ai rien lu ni écrit dans les dossiers de Deeper et de Migrate_Project. Rien n'a été supprimé : les captures temporaires sont dans `C:\Users\pbdan\Claude_Files\_a_supprimer\Niagara_VFX_Creator_2026-11-29\original_vs_claude\`.
