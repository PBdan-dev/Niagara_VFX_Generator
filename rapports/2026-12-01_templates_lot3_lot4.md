# Templates des lots 3 et 4 : les 12 types restants (2026-12-02)

Demande transmise par le coordinateur : faire les 12 types restants d'un seul tenant, avec une planche récapitulative et un rapport unique. Les notes sont **mon jugement sur les captures**. Je n'ai mesuré aucun coût CPU ou GPU : les nombres de particules sont estimés à partir des réglages.

**Planche récapitulative** : `previews\final\Recap_12_templates.png`. **Planches individuelles** : `previews\final\<Type>.png`, avec les versions Pack et Flux et la variante glace. Pour les boucles, elles montrent l'état stable. Pour les effets courts, elles montrent le déroulé.

## Bilan

| Type | Pack | Flux | Retenue | Boucle | Particules (estim.) | Effect Type |
|---|---|---|---|---|---|---|
| Feu stylisé | 2,8 | 3,4 | **Flux** | oui | ≈ 17 | ET_Fire |
| Soin | 3,8 | 3,4 | **Pack** | non (≈ 1,6 s) | Pack non compté ; Flux ≈ 10 | ET_Heal |
| Bouclier | – | 3,6 | **Flux** | oui | 1 | ET_Shield |
| Éclair | 3,5 | 3,8 | **Flux** | non (0,5 s) | 4 | ET_Lightning |
| Rayon | – | 3,4 | **Flux** | oui | ≈ 50 (48 dans le ruban) | ET_Beam |
| Cercle magique | 3,3 | 3,8 | **Flux** | oui | ≈ 6 | ET_MagicCircle |
| Portail | 3,6 | 3,8 | **Flux** | oui | ≈ 15 | ET_Portal |
| Objet à ramasser | 3,2 | 3,7 | **Flux** | oui | ≈ 6 | ET_Pickup |
| Montée de niveau | 4,1 | 3,7 | **Pack** | non (≈ 1,5 s) | Pack non compté ; Flux ≈ 16 | ET_LevelUp |
| Poussière / pas | – | 3,6 | **Flux** | non (0,8 s) | 6 | ET_Dust |
| Éclaboussure d'eau | – | 3,8 | **Flux** | non (0,9 s) | 14 | ET_Water |
| Ambiance (feuilles et lucioles) | – | 3,3 | **Flux** | oui | ≈ 85 | ET_Ambient |

- **Simulation** : tout est sur **CPU**. Les bounds sont fixes pour les versions Flux. Pour les versions Pack, ce sont ceux des originaux, que je n'ai ni relus ni modifiés.
- **Compilation** : 0 erreur pour les 19 templates et les 12 variantes glace. Il y a 0 avertissement partout, sauf pour `NS_T_Fire` (Pack), qui en a 2. Je n'en ai pas cherché la cause.
- **Aucun type n'est classé « besoin Blender »** : le bouclier et le rayon ont pu être faits en sprites et en ruban. Une vraie sphère pour le bouclier serait toutefois une amélioration.

## Fichiers

- **Templates** : `/Game/VFXCreator/Templates/Pack/NS_T_<Type>_Flux` (12) et `NS_T_<Type>` (7 versions Pack : Fire, Heal, Lightning, MagicCircle, Portal, Pickup, LevelUp).
- **Variantes glace** : `/Game/VFXCreator/Generated/NS_<Type>_Flux_Ice_01`, sauf `NS_Heal_Pack_Ice_01` et `NS_LevelUp_Pack_Ice_01`. Réglages : `User.Color` 0.15 / 0.55 / 1.6 / 1 et `User.Scale` 1.2.
- **Textures et matériaux** : textures dans `/Game/VFXCreator/Textures/Lot34/T_<Type>_Flux`, Material Instances dans `/Game/VFXCreator/Materials/MI_<Type>_Flux`. Feu, poussière, eau et feuille utilisent l'érosion à deux tons (`M_VFXC_Erosion`) ; les autres, `MI_VFX_Flare_10` du pack Hack_And_Slash_FX.
- **Effect Types** : 12 copies d'`ET_Impact`, avec les mêmes réglages.
- **Scripts** :
  - `scripts\deposer_flux_lots34.py` : prompts et seeds.
  - `scripts\preparer_lot34.py` et `scripts\nettoyer_flamme.py` : préparation des masques.
  - `scripts\unreal\constructeur_flux_lot34.py` : construction des versions Flux.
  - `scripts\planches_lot34.py` : planches.

## Méthode

**Versions Pack**
- 19 candidats de l'inventaire filmés, sans modification. 7 retenus ; les autres étaient trop petits, vides, à usage unique ou cassés (texture à damier).
- Copie, puis ajout de `User.Color`, `User.Scale` et `User.LifeTime`, et attribution de l'Effect Type.
- **Couleur** : un module `ScaleColor` est ajouté à la fin de chaque emitter et branché sur la couleur courante. En blanc, il garde le rendu d'origine.
- **Limite constatée** : sur le soin et la montée de niveau, la teinte glace ne s'applique presque pas. Leurs couleurs viennent surtout de leurs matériaux. **`User.Scale` et `User.LifeTime` ne sont pas reliés** dans les versions Pack (indiqué dans la description des variables).

**Versions Flux**
- **Images** : 12 demandes ComfyUI de 3 images chacune, plus une relance pour le cercle. La première série a donné un **pentagramme** au lieu de l'étoile à six branches demandée ; j'ai refait le cercle sans étoile.
- **Masques** : fond nettoyé, bords à 0, puissance de 2. Le rayon est une bande qui se répète.
- **Systèmes** : construits par script. Chaque couche est un emitter `OmnidirectionalBurst` du moteur, entièrement relié à `User.Color`, `User.Scale` et `User.LifeTime`. Le rayon utilise l'emitter de ruban `StaticBeam`.
- **Effets en boucle** : une particule qui ne meurt pas (3600 s), plutôt que des copies qui se recouvrent.

**Itérations des versions Flux** (2 ou 3 selon le type)
1. Construction.
2. Tailles agrandies (feu, objet, feuilles, soin, rayon), cercle plus lumineux.
3. Portail moins surexposé, feuilles et lucioles plus nombreuses, flammes du feu plus fines. Le rayon est placé à 110 cm de haut, et filmé en plongée.

## Notes et limites par type

- **Feu** : flammes de dessin animé qui montent. En blanc, c'est surtout une masse claire ; il se lit mieux en couleur (voir la glace). Le Pack (`NS_Flame_Single`) est minuscule et disparaît par moments.
- **Soin (Pack)** : croix vertes, spirale et lueur, très lisible. **La couleur ne suit presque pas `User.Color`.** La version Flux (croix blanches qui montent) est plus sobre mais plus pauvre.
- **Bouclier** : bulle à hexagones avec une légère pulsation. C'est un sprite face caméra : il ne fait pas le tour d'un personnage en 3D.
- **Éclair** : 3 éclairs qui clignotent, avec un flash, en 0,5 s. Le Pack (sphère électrique) est réussi, mais il ressemble à une amélioration de personnage plutôt qu'à un coup de foudre.
- **Rayon** : ruban de 10 m × `User.Scale`, avec une lueur à la source et à l'impact. **La texture ne défile pas** ; il faudrait un paramètre de matériau dynamique. La largeur est fixe : la pulsation prévue ne marche pas, car la largeur n'est calculée qu'à la naissance du ruban.
- **Cercle magique** : anneaux et runes abstraites au sol, avec une lente rotation et des particules qui montent. Le Pack (`NS_Free_Spells_Circle`) est très chargé et beaucoup plus grand, avec un nuage qui recouvre ses voisins.
- **Portail** : spirale en rotation avec un cœur qui tourne en sens inverse et des étoiles aspirées. Il est orienté face à -X : il faudra le tourner selon la scène. Le Pack (ovale violet) est classique, mais plus réaliste.
- **Objet à ramasser** : étoile qui tourne et pulse, avec une lueur et des étincelles. Le Pack (colonne de lumière) apparaît par moments seulement.
- **Montée de niveau (Pack)** : flèches dorées, colonne et anneau au sol, très lisible. **La couleur ne suit presque pas `User.Color`.**
- **Poussière** : petits nuages cartoon qui s'étalent au sol, en 0,8 s. Il n'y avait pas de candidat Pack adapté.
- **Eau** : gerbe en couronne, gouttes et onde au sol, en environ 0,7 s visibles. Les candidats Pack étaient vides ou cassés.
- **Ambiance** : feuilles qui tombent en tournant, avec des lucioles, dans un volume d'environ 9 m. C'est l'effet le plus coûteux du lot (environ 85 particules) ; il n'y avait aucun candidat Pack.

## Limites générales

- **Pas testé** : Effect Types en jeu, coût réel, autres échelles ou durées, effets attachés à un personnage, arrêt des boucles.
- **Couleurs** : les versions Flux sont blanches par défaut, comme les 8 premiers templates. La planche récapitulative montre donc surtout des formes blanches ; la ligne glace montre la tenue en couleur.
- **Temps des planches** : estimés à partir du log. Pour les effets courts, 1 tour dure environ 0,12 s pour Flux et glace, et environ 0,07 s pour Pack.
- **Problème de captures** : les premières captures Pack ont été faites hors du studio (fond de ciel) ; elles ont été refaites dans le studio.
- **Contrôle des packs** : aucun fichier modifié hors de `VFXCreator` dans `VFX_Lab\Content`. Les originaux ont été placés dans le niveau pour être filmés, mais jamais modifiés ni enregistrés.

## Prompts (mode texte, 1024 × 1024)

Les 12 prompts complets et leurs seeds sont dans `scripts\deposer_flux_lots34.py`. Le prompt du cercle refait, demande `20261202-000700-cercle-runes`, est dans ce rapport.

| Type | Demande | Image retenue (seed) |
|---|---|---|
| Feu | 20261201-235001-feu-langue | _02 (120802) |
| Soin | 20261201-235002-soin-croix | _02 (120812) |
| Bouclier | 20261201-235003-bouclier-bulle | _03 (120823) |
| Éclair | 20261201-235004-eclair | _02 (120832) |
| Rayon | 20261201-235005-rayon-bande | _03 (120843) |
| Cercle magique | 20261202-000700-cercle-runes | _01 (120951) |
| Portail | 20261201-235007-portail-spirale | _03 (120863) |
| Objet | 20261201-235008-objet-etoile | _01 (120871) |
| Montée de niveau | 20261201-235009-niveau-colonne | _03 (120883) |
| Poussière | 20261201-235010-poussiere-volute | _02 (120892) |
| Eau | 20261201-235011-eau-gerbe | _02 (120902) |
| Feuille | 20261201-235012-ambiance-feuille | _02 (120912) |

Prompt du cercle refait :

> A grayscale image of one single magic circle seen exactly from above, a perfect flat circle centered in a square frame, for an anime video game. It is made only of three thin concentric rings: a bright outer ring, a slightly darker middle ring, and a small inner ring. Between the outer and the middle ring there is a band of small simple abstract rune marks, short straight strokes and tiny dots, evenly spaced all around. Twelve thin straight lines go from the inner ring to the middle ring, like the spokes of a wheel. All lines are thin, clean and pure white or light gray. There is no star, no pentagram, no triangle, no letters, no face and no symbol in the center. The whole image is strictly grayscale. There is a wide empty margin on every side so that nothing touches the edges of the frame. The background is completely flat pure black, with no glow outside the circle, no text, no frame and no watermark.

Les autres images ne sont pas utilisées et restent dans `textures\lot34\sources\`.
