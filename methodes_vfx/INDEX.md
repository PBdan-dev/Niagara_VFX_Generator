# Bibliothèque de méthodes VFX par type — INDEX

Créée le 04/12/2026. À consulter à l'**étape 2 du process** (choisir le meilleur outil par élément), après la décomposition idéale et avant la fiche technique.

## Mode d'emploi
1. Lire `00_principes_communs.md` (timing, lisibilité, boîte à outils stylisée, règles du projet).
2. Ouvrir la fiche du type (et des types voisins : un projectile de feu = 11 + 01 + 12).
3. Reprendre sa table « Composition typique » comme check-list d'éléments.
4. Pour chaque élément : méthode de la fiche → brique/template existant (« Nos acquis ») → exemple de pack équivalent à inspecter (lecture seule).
5. Vérifier la section « Pièges » avant de construire.

Toutes les sources citées ont été ouvertes et lues le 04/12/2026. Quand une page ne fait que présenter une vidéo, la fiche le signale.

## Fiches
| # | Type | Fichier | Méthode clé | État chez nous |
|---|---|---|---|---|
| 00 | Principes communs | [00_principes_communs.md](00_principes_communs.md) | anticipation/pic/dissipation ; érosion + rampe | — |
| 01 | Feu stylisé / cel | [01_feu_cel.md](01_feu_cel.md) | textures N&B postérisées et décalées, érosion en paliers, mesh au centre | **manque feu cel ≥ 4** |
| 02 | Slash / coup | [02_slash.md](02_slash.md) | mesh croissant UV propres + bruit défilant en U + bords doux | Slash_Flux ; FireSlash 3,5–4 |
| 03 | Explosion | [03_explosion.md](03_explosion.md) | flash → boule → onde → étincelles → fumée persistante | NS_C_Explosion 4,25 |
| 04 | Fumée | [04_fumee.md](04_fumee.md) | atlas 2×2 filamenteux, seuil cel, depth fade | Smoke_Flux 4,2 |
| 05 | Eau / liquide | [05_eau_liquide.md](05_eau_liquide.md) | 2 panners + cutout dur + UV déformées + WPO | Water_Flux 4,0 |
| 06 | Foudre | [06_foudre.md](06_foudre.md) | mesh en croix, U défilant, grappes décalées | Strike_Baked 4,5 |
| 07 | Glace | [07_glace.md](07_glace.md) | givre décal → pics squash & stretch → effondrement | IceSpell_v2 |
| 08 | Roche / terre | [08_roche_terre.md](08_roche_terre.md) | anticipation « lutte », pics anguleux, débris accélérés | Debris_Mesh_Proc 3,3 |
| 09 | Vent / tornade | [09_vent_tornade.md](09_vent_tornade.md) | cônes emboîtés, torsion dans le shader, vitesses par couche | SandTornado_v2 |
| 10 | Magie / aura / bouclier | [10_magie_aura_bouclier.md](10_magie_aura_bouclier.md) | dôme mesh Fresnel + intersection depth + motif | **manque sphère bouclier** |
| 11 | Projectile + traînée | [11_projectile_trainee.md](11_projectile_trainee.md) | cœur mesh + 2 ribbons, spawn par distance | Trail_Flux 3,4 |
| 12 | Impact | [12_impact.md](12_impact.md) | flash 1 frame, forme anguleuse directionnelle | Flash_Proc 3,0 |
| 13 | Portail / téléport | [13_portail_teleport.md](13_portail_teleport.md) | disque UV polaires + tore Vortex Force + fond noir | Teleport_v2 |
| 14 | Soin / buff | [14_soin_buff.md](14_soin_buff.md) | rythme lent, symboles grands et rares, cercle au sol | à convertir |
| 15 | Poison / acide | [15_poison_acide.md](15_poison_acide.md) | texture 4 canaux, brume 2 panners, bulles cuites | PoisonSkull 4 |
| 16 | Décals au sol | [16_decals_sol.md](16_decals_sol.md) | Decal Renderer Niagara ou cube projeté | GroundMark_Flux 2,8 |
| 17 | Distorsion | [17_distorsion.md](17_distorsion.md) | normal map défilante × masque, Pixel Normal Offset | Distortion_Proc 2,0 |
| 18 | Dissolution | [18_dissolution.md](18_dissolution.md) | bruit vs seuil + bande de bord + particules du bord | **manque** |

## Limites connues
- Soin/buff et poison/acide : peu de breakdowns techniques publics détaillés ; compléter par l'inspection des NS des packs.
- Plusieurs articles 80.lv ne sont que des présentations de vidéos : la fiche n'en retient que ce qui est écrit.
- Sources Unity incluses quand la technique est transposable (matériau/shader), signalées par le moteur.
