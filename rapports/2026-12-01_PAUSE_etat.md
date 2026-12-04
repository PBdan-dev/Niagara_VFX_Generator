# État au moment de la pause (2026-12-02, 00:00)

Pause demandée par PB, transmise par le coordinateur. **Aucune nouvelle action avant une consigne de reprise.**

## Terminé

- **8 premiers templates** (Pack, Flux et glace) : Impact, Slash, Projectile, Onde de choc, Fumée, Explosion, Étincelles, Aura. Non modifiés depuis leur livraison. Rapport : `2026-12-01_templates_finaux.md`.
- **Boule de feu composée** : `/Game/VFXCreator/Composed/BP_VFXC_Fireball` (4,3 / 5, v4 retenue), compilée et enregistrée. Planche, GIF et vidéo dans `previews\composes\`. Rapport : `2026-12-01_compose_fireball.md`.
- **Captures des défauts (explosion et aura)** : annulées. L'essai sur l'explosion est rangé dans `_a_supprimer`. Celui sur l'aura n'avait pas commencé.

## En cours : les 12 templates restants

**Aucun n'est construit.** Pas d'asset Unreal, de texture importée ni de planche pour ces 12 types. Étape en cours : préparation (bases Pack et images Flux).

- **Images Flux** : 12 demandes déposées à 23:48, avant la pause (3 images chacune, script `scripts\deposer_flux_lots34.py`, qui contient les prompts et les seeds).
  - **10 terminées**, statut `ok` : feu, soin, bouclier, éclair, rayon, cercle magique, portail, objet, montée de niveau, poussière. **Pas encore regardées, copiées ni préparées.** Elles sont dans `Claude_ComfyUI\Output_IMG\` (`20261201-235001-…` à `235010-…`).
  - **2 encore dans `Input_TXT`** à 00:00 : `20261201-235011-eau-gerbe` et `20261201-235012-ambiance-feuille`. **Si le script de PB tourne, elles seront générées malgré la pause.** Je ne les ai pas retirées : le skill interdit d'y supprimer quoi que ce soit. Ne pas les redéposer à la reprise.
- **Bases Pack** : candidats repérés dans l'inventaire et présents dans VFX_Lab, mais **ni inspectés ni filmés** :

| Type | Candidats |
|---|---|
| Feu | NS_Flame_Single, NS_Flame_Trail |
| Soin | NS_Free_Spells_Buff_Healing, NS_Healing_1, NS_Healing_2 |
| Bouclier | NS_Shield, NS_Shield_2, NS_Shield_3, NS_Preist_Shield |
| Éclair | NS_Free_Spells_Buff_Lightning, NS_ky_thunderStorm |
| Rayon | NS_Ray, NS_Ray_1, NS_Ray_2, NS_Ray_4, NS_Priest_Beam |
| Cercle magique | NS_Free_Spells_Circle, NS_Aoe, NS_AOE_Attack_1, NS_Targeting_Circle |
| Portail | NS_Status_Teleport_Portal |
| Objet à ramasser | NS_PickUp_Aura, NS_Pickup_1, NS_Pickup_3, NS_Status_ItemHighlight |
| Montée de niveau | NS_Free_Spells_LevelUp, NS_Status_LevelUp |
| Poussière / pas | NS_ky_trail_windDust (traînée, peu adaptée d'après son nom) |
| Éclaboussure d'eau | NS_ky_aquaStorm ; NS_ky_hit_water et NS_Hit_water (trouvés dans VFX_Lab) |
| Ambiance | aucun trouvé par nom : version Flux seule, sauf découverte |

## Reste à faire

1. Les 12 types, dans cet ordre : feu, soin, bouclier, éclair, rayon, cercle magique, puis portail, objet, montée de niveau, poussière, eau, ambiance. Pour chacun : version Pack s'il y a un bon candidat, version Flux, jugement et planche `previews\final\<Type>.png`. Après 3 essais bloqués : noter « besoin Blender (phase 1c) » et passer au suivant.
2. Planche récapitulative unique : `previews\final\Recap_12_templates.png`.
3. Rapport unique : `rapports\2026-12-01_templates_lot3_lot4.md`.
4. Effect Types de ces 12 types : à créer par duplication d'`ET_Impact`.
5. Capacités MCP : les nouveautés sont dans le rapport de la boule de feu. L'inventaire `2026-11-29_test_mcp_niagara.md` n'est pas encore mis à jour.

## État technique à la pause

- **Unreal** : simulation arrêtée. Aucune modification en attente parmi les 100 assets renvoyés par la recherche dans `/Game/VFXCreator/` (je n'ai pas vérifié si elle limite ses résultats). Pour la boule de feu et le niveau, l'enregistrement a réussi.
- **Niveau ouvert** : `L_VFXStudio_Sol`, enregistré. Il contient l'acteur `BP_VFXC_Fireball`, qui se déclenchera à chaque lecture ou simulation : le retirer avant les prochaines captures. `maxUndilatedFrameTime` est revenu à 0,4.
- **Au redémarrage d'Unreal à 22:44**, un niveau sans nom, marqué comme modifié, était ouvert. Il contenait 145 acteurs, tous des types du modèle Open World. Je l'ai quitté sans l'enregistrer. Je n'ai pas comparé les réglages de chaque acteur.
- **Packs** : aucun fichier modifié hors de `VFXCreator` dans `VFX_Lab\Content`. Deeper et Migrate_Project : aucune écriture. Une recherche de fichiers par nom dans `Claude_Files` a aussi parcouru le dossier de Deeper, en lecture seule.
- **Fichiers temporaires** : rangés dans `_a_supprimer\Niagara_VFX_Creator_2026-12-01\`.
- **Pack Fumée et Pack Étincelles** : existent toujours, mais leur affichage n'a pas été revérifié depuis le redémarrage d'Unreal.
