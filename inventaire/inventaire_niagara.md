# Inventaire des systèmes Niagara

Généré le 29/11/2026 par lecture des fichiers (sans ouvrir Unreal). Lecture seule : aucun fichier source modifié.

Exclus : `ClaudeTests` (190 tests antérieurs de Claude) et 247 systèmes Cascade (ancien format).

| # | Archétype | Systèmes | Familles uniques | Stylisé | Semi-réaliste | À vérifier | Projet PB | GPU | Packs principaux |
|---|---|---|---|---|---|---|---|---|---|
| - | Non classé | 4 | 3 | 0 | 3 | 0 | 1 | 0 | AdvancedMagicFX13 (2), 0_CoreGame (1), FX_RPGEffects (1) |
| 1 | Impact/hit | 73 | 38 | 54 | 15 | 0 | 4 | 36 | SlashTrail_SoftTofu (32), sA_Megapack_v1 (17), AdvancedMagicFX12 (8) |
| 4 | Onde de choc | 88 | 8 | 1 | 3 | 84 | 0 | 0 | Vefects (84), FX_RPGEffects (3), Free_Spells (1) |
| 5 | Aura/buff/statut | 122 | 56 | 108 | 13 | 0 | 1 | 28 | MeleeWeaponAura_VFX (60), SlashTrail_SoftTofu (28), sA_Megapack_v1 (10) |
| 6 | Slash | 73 | 67 | 62 | 8 | 0 | 3 | 60 | SlashTrail_SoftTofu (32), Hack_And_Slash_FX (30), AdvancedMagicFX13 (6) |
| 7 | Projectile/traînée/tir | 64 | 44 | 35 | 27 | 0 | 2 | 0 | sA_Megapack_v1 (35), FX_RPGEffects (15), AdvancedMagicFX12 (7) |
| 8 | Explosion | 11 | 6 | 5 | 6 | 0 | 0 | 0 | AdvancedMagicFX13 (5), sA_Megapack_v1 (4), FX_VarietyPack (1) |
| 9 | Feu | 6 | 6 | 2 | 3 | 0 | 1 | 0 | AdvancedMagicFX12 (2), sA_Megapack_v1 (2), 0_CoreGame (1) |
| 10 | Soin | 10 | 7 | 5 | 5 | 0 | 0 | 0 | FX_RPGEffects (3), sA_Megapack_v1 (3), AdvancedMagicFX13 (2) |
| 11 | Bouclier | 5 | 3 | 3 | 2 | 0 | 0 | 0 | sA_Megapack_v1 (3), FX_RPGEffects (2) |
| 12 | Portail/téléport/blink | 16 | 14 | 14 | 2 | 0 | 0 | 14 | BlinkAndDashVFX (14), FX_RPGEffects (2) |
| 13 | Rayon/laser | 9 | 4 | 7 | 2 | 0 | 0 | 0 | sA_Megapack_v1 (7), FX_RPGEffects (2) |
| 14 | Éclair | 8 | 8 | 3 | 5 | 0 | 0 | 1 | AdvancedMagicFX12 (3), Free_Spells (2), AdvancedMagicFX13 (1) |
| 15 | Cercle magique/ciblage | 13 | 10 | 8 | 5 | 0 | 0 | 0 | sA_Megapack_v1 (7), FX_RPGEffects (5), Free_Spells (1) |
| 16 | Pickup | 13 | 5 | 9 | 1 | 0 | 3 | 0 | sA_Megapack_v1 (9), 0_CoreGame (3), FX_RPGEffects (1) |
| 17 | Level-up/quête | 3 | 3 | 1 | 2 | 0 | 0 | 0 | FX_RPGEffects (2), Free_Spells (1) |
| 18 | Poussière | 6 | 5 | 0 | 6 | 0 | 0 | 0 | AdvancedMagicFX12 (6) |
| 19 | Eau | 2 | 2 | 0 | 2 | 0 | 0 | 0 | AdvancedMagicFX12 (1), AdvancedMagicFX13 (1) |
| 21 | Trail générique | 36 | 17 | 21 | 7 | 0 | 8 | 0 | SwordTrailVFX (18), 0_CoreGame (8), AdvancedMagicFX12 (7) |
| 22 | Sort/magie générique | 14 | 10 | 7 | 7 | 0 | 0 | 0 | sA_Megapack_v1 (7), AdvancedMagicFX13 (4), FX_RPGEffects (3) |

Détail complet (un système par ligne, avec renderers, flipbook, chemin) : `inventaire_niagara.csv`.

**Limites** : archétype déduit du nom ; style déduit du pack (à confirmer visuellement) ; GPU/renderers/flipbook détectés par chaînes dans le fichier (fiable à ~90 %). Audit précis via Unreal MCP à l'étape suivante.