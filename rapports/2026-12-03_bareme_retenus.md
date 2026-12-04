# Barème appliqué aux effets retenus (3 décembre 2026)

Barème validé par PB : **note = A + B + C**, bornée de 0 à 5.
- **A, conformité** : silhouette, rythme, couleur/style, respect du rôle, finition ; 1 point chacun.
- **B, défauts** : −0,5 par défaut courant ; −1 pour un coût excessif ou un défaut qui casse le rôle.
- **C, bonus** : +0,25 pour des réglages utiles, +0,25 pour une variation aléatoire.
- **Lecture** : sous 3 = rejeté ; de 3 à 3,9 = test ; 4 et plus = retenu.

Ma note sert de filtre ; celle de PB est la note finale.

**Captures** : nouvelles, prises de face, de profil et de dessus, sur la carte temporaire (fond désert clair).
- Une planche et un GIF de face par effet : `previews/final/bareme/<Nom>.png` et `.gif`.
- Planche récapitulative : [Bareme_retenus.png](../previews/final/Bareme_retenus.png).

Aucun effet n'a été modifié.

## Tableau

| Effet | A détaillé (silhouette / rythme / couleur / rôle / finition) | Défauts B | Bonus C | Note finale | Statut | Écart avec l'ancienne note |
|---|---|---|---|---|---|---|
| `NS_T_Lightning_Proc` (ex-v4A) | 0,5 / 1 / 0,75 / 1 / 0,5 = **3,75**. Frappe rapide et impact net ; le trait est fin et pâle, presque perdu sur un ciel clair. | 0 | +0,5 (réglages, forme différente à chaque frappe) | **4,25** | retenu | +0,05 (4,2) |
| `NS_T_Lightning_Strike_Baked` (ex-v4B) | 1 / 1 / 0,75 / 1 / 0,5 = **4,25**. Éclair ramifié bien lisible sous tous les angles ; même impact que la Proc. | 0 | +0,25 (réglages ; même éclair à chaque fois) | **4,5** | retenu | pas de note chiffrée avant |
| `NS_T_Lightning_Continuous_Flux` (ex-v3) | 0,75 / 0,5 / 0,75 / 0,5 / 0,5 = **3,0**. Belle colonne en zigzag avec branches, mais elle ne dure pas. | −1 : n'est pas continu. Les émetteurs Arc, Arc2, Branches et Etincelles sont en *Loop Behavior = Multiple* : l'effet s'arrête vers 1 s et ne revient pas (capture de 4,4 s). | +0,5 | **2,5** | **rejeté, dans `A_Supprimer/`** | −1,3 (3,8) |
| ↳ `Templates/2_Base/NS_T_Lightning_Continuous_Flux` (copie corrigée, ex-`Test/NS_Lightning_Continuous_Boucle`, mise en place par PB le 03/12 au soir) | 0,75 / 0,75 / 0,75 / 1 / 0,5 = **3,75**. Tourne en boucle (capture de 4,4 s). | −0,5 : flash, anneau et lueur d'impact ne jouent qu'au début (*Once*) ; ensuite l'arc flotte sans toucher le sol. | +0,5 | **3,75** | **retenu (remplace l'original)** | +1,25 par rapport à l'original (2,5) |
| `NS_T_Fire_Pack` | 0,5 / 0,75 / 0,75 / 1 / 0,5 = **3,5**. Petite boule de flamme floue, qui apparaît vers 0,5 s ; peu de forme, ni fumée ni braises visibles. | −0,5 : suit la caméra (même image de dessus) | +0,5 | **3,5** | test | −0,1 (3,6) |
| `NS_T_Fire_Candle_Baked` (ex-v5B) | 1 / 0,75 / 0,75 / 1 / 0,75 = **4,25**. Une seule langue qui ondule, pointe entière, braises. | −1 : disparaît vu de dessus (−0,5) ; boucle cuite de 2,7 s, reconnaissable (−0,5) | +0,25 (réglages ; couleur cuite) | **3,5** | test | −0,4 (3,9) |
| `NS_T_Water_Flux` | 1 / 1 / 0,5 / 1 / 0,5 = **4,0**. Couronne, anneaux, gouttes, flaque : chaîne complète ; bleu très pâle sur le sable. | −0,5 : membrane centrale en « papier froissé » à 0,3 s | +0,5 | **4,0** | retenu | 0 (4,0) |
| `NS_T_Water_Splash_Flux` (ex-A2) | 1 / 1 / 0,5 / 1 / 0,5 = **4,0**. Même chaîne, plus grande ; les anneaux de gouttes s'étalent bien. | −0,5 : même membrane, plus visible | +0,5 | **4,0** | retenu | pas de note chiffrée avant |
| `NS_C_Explosion` (v3) | 1 / 1 / 0,75 / 1 / 0,5 = **4,25**. Flash → boule → fumée blanche → fumée sombre, style cartoon cohérent ; une bouffée blanche se détache sous la boule. | −0,5 : suit la caméra (même dessin de dessus) | +0,5 | **4,25** | retenu | +0,25 (4,0) |

## Lecture

- **Toujours retenus** : Lightning_Proc, Lightning_Strike_Baked, Water_Flux, Water_Splash_Flux, NS_C_Explosion.
- **Retombent en test** : Fire_Pack et Fire_Candle_Baked. Le feu reste le point faible de la bibliothèque ; l'exercice 02 (FireSlash) est l'occasion de tester les feux stylisés de la bibliothèque de textures.
- **Remplacé** : Lightning_Continuous_Flux (l'original, non modifié) est dans `A_Supprimer/` ; PB a mis la copie corrigée à sa place le 03/12 au soir.
  - **Correction faite sur une copie** : `Test/NS_Lightning_Continuous_Boucle`, aujourd'hui `Templates/2_Base/NS_T_Lightning_Continuous_Flux`, avec le *Loop Behavior* d'Arc, Arc2, Branches et Etincelles en *Infinite*. Elle tourne en boucle ; note **3,75, retenue**.
  - Modifier le template retenu directement a été refusé par le contrôle des permissions ; c'est donc à PB de décider si la copie le remplace.
  - Prochain pas suggéré : passer aussi FlashImpact et AnneauSol en boucle, avec un rythme plus lent, pour que l'arc garde un point d'impact au sol. Planche et GIF : `previews/final/bareme/NS_Lightning_Continuous_Boucle.png/.gif`.

## Pistes de correction (non faites, à valider)

| Effet | Piste |
|---|---|
| `NS_T_Lightning_Continuous_Flux` | Copie corrigée en place dans `Templates/2_Base/` ; reste à boucler l'impact au sol. |
| `NS_T_Lightning_Proc` | Trait plus épais ou halo autour du trait, pour qu'il reste lisible sur fond clair. |
| `NS_T_Fire_Pack` | Remplacer la boule par 2 ou 3 sprites `T_FireStylized` déphasés (bibliothèque), et ajouter braises et fumée. |
| `NS_T_Fire_Candle_Baked` | Un 2e sprite croisé à 90°, pour la vue de dessus ; un décalage de départ aléatoire dans la boucle. |
| `NS_T_Water_Flux`, `NS_T_Water_Splash_Flux` | Membrane : texture plus douce ou opacité plus basse au pic ; bleu un peu plus saturé. |
| `NS_C_Explosion` | Supprimer la bouffée blanche détachée, ou la recoller sous la boule. |

## Vérification du remplacement (03/12, 21 h, lecture seule)

- La copie qui boucle (`NS_Lightning_Continuous_Boucle` à 21 h, renommée depuis) existe ; Arc, Arc2, Branches, Etincelles en *Infinite* (FlashHaut, FlashImpact, AnneauSol en *Once*, comme prévu).
- Renommage fait par PB (20 h 15) : l'asset est `Templates/2_Base/NS_T_Lightning_Continuous_Flux`, aucun redirecteur hors de `A_Supprimer/` (toujours 40, tous anciens).
- Ancien : `A_Supprimer/NS_T_Lightning_Continuous_Flux`. Aucun référenceur sur l'ancien ni sur le nouveau.
- Aucun redirecteur créé par ce déplacement (ni dans `Test/`, ni dans `Templates/2_Base/`). Redirecteurs restants, plus anciens, non touchés : 39 dans `A_Supprimer/_Redirecteurs/` et `A_Supprimer/Bricks/NS_B_GroundMark`.
- `Templates/2_Base/` contient 25 assets, la même liste qu'avant, à ce remplacement près.
