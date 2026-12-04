# 01 — Feu stylisé / cel

## Composition typique
| Couche | Rôle | Timing |
|---|---|---|
| Cœur de flamme (mesh ou sprites serrés) | silhouette, lecture de l'intensité | boucle |
| Langues secondaires | variation, hauteur | boucle, vitesses différentes |
| Braises (triangles ambrés) | vie, échelle | durée 0,5–1,5 s, peu nombreuses |
| Fumée sombre peinte | contraste sur fond clair | au-dessus, plus lente |
| Lueur sol / décal brûlé | ancrage | fixe |
| Lumière ponctuelle | lisibilité | scintillement léger |
| Distorsion chaleur (optionnel) | réalisme léger | au-dessus du cœur |

## Rendu / matériau
- Base : 1 à 3 textures N&B combinées, **postérisées en paliers** (pas de dégradé continu).
- Échantillonner les textures avec des **décalages temporels** différents → la flamme ondule.
- Érosion douce (SmoothStep dans le matériau) plutôt qu'une soustraction d'alpha ; texture d'érosion **à valeurs plates** pour un rendu dessiné.
- Rampe : jaune/blanc au centre → rouge sur les bords ; émissif érodé à un autre rythme que l'opacité.
- Alpha × alpha de la vertex color pour le fondu en fin de vie.
- Option 100 % procédurale : bruit + ondulation + temps quantifié (imite un flipbook dessiné).
- Masked (cel net) ou Translucent ; si translucent, un fond sombre (fumée) évite la disparition sur fond clair.

## Meshes / textures (nos outils)
- **Langues pointues** : bruit étiré verticalement + cisaillement + seuil de hauteur, ne garder que ce qui est relié à la base (`slash_toon_flames.py`). **Pas de sim fluide cuite** (donne des volutes rondes).
- Mesh de flamme : cône/plans croisés Python, UV verticales, le shader fait l'animation.
- Flux : utile pour la fumée peinte et les formes de flamme dessinées (masques N&B sur fond noir).
- Textures RGB empaquetées : 3 masques de flamme, 3 vitesses de défilement.

## Réglages Niagara
- Sprites : alignement caméra + **mesh au centre** pour la vue de dessus.
- Spawn rate modéré ; tailles variées ; rapprocher les particules du cœur.
- Lumière : Light Renderer, rayon modeste, intensité bruitée.

## Pièges
- Bords durs de texture → flammes « découpées ». Blanc au bord = faux.
- Sim fluide cuite = champignons. Billboard seul = disparaît vu de dessus.
- Trop de bloom bleu/orange → bouillie : réduire l'intensité HDR.

## Nos acquis
- Fire_Pack 3,5 ; Fire_Candle_Baked 3,5 (test). **Feu cel ≥ 4 manquant**. Slash de feu unique : 3,5–4.

## Sources
- Charles Boury — *Making Fire* (postérisation, 3 textures N&B décalées, mesh par niveau, décal sol, braises triangles, ~180 particules) : https://charlesboury.fr/articles/fire-fx-breakdown.html
- Real Time VFX — *About Fire from infernal Vel'Koz* (blanc au centre, SmoothStep, érosion en paliers, rampe) : https://realtimevfx.com/t/about-fire-from-infernal-velkoz/13491
- 80.lv — *Fully Procedural Stylized Fire Shader* (Amber Rutherford ; temps quantifié, ondulation, bruit) : https://80.lv/articles/check-out-this-fully-procedural-stylized-fire-vfx-made-with-shaders
- 80.lv — *Creating a Campfire VFX in UE4* (Erik Forsström ; 6 shaders : flammes, fumée en sphères, braises, distorsion, bois, ombres) : https://80.lv/articles/creating-a-campfire-vfx-in-ue4
