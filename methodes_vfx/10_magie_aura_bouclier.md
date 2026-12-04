# 10 — Magie / aura / bouclier

## Composition typique
**Aura (boucle)** : cercle au sol (décal/mesh plat) + colonne/cylindre ouvert à panner + particules qui montent + lumière douce.
**Bouclier** : sphère/dôme mesh (Fresnel) + motif (hexagones, runes) + ligne d'intersection avec le sol/objets + impacts (onde locale) + apparition/disparition par érosion.

## Rendu / matériau
- **Fresnel** pour le contour du dôme ; intérieur presque transparent.
- **Intersection** : DepthFade inversé (ou SceneDepth − PixelDepth) → liseré lumineux où le dôme touche la géométrie.
- Motif : texture de masque animée sur un axe × texture ; bruit principal masqué par la hauteur pour l'émission.
- « Respiration » : sinus du temps sur la position des vertex (WPO) ou l'intensité.
- Impacts : impulsion courte (1 → 0) ; l'onde apparaît, culmine et s'éteint seule.
- Two Sided si on peut voir l'intérieur.

## Meshes / textures (nos outils)
- Sphère/dôme Python à UV propres (pôles soignés) ; cylindre ouvert pour les auras.
- Motifs hexagones/runes : Python (procédural) ou Flux (runes dessinées).

## Réglages Niagara
- Mesh renderer, 1 particule persistante (bouclier) ; User params : rayon, couleur, intensité.
- Hexagones réactifs avancés : Niagara Grid2D (coûteux, réserver si nécessaire).

## Pièges
- Billboard pour un bouclier = s'écrase. Toujours un mesh.
- Fresnel seul = « bulle de savon » : ajouter motif + intersection.
- Additif sur fond clair : prévoir une version alpha-blend.

## Nos acquis
- **Sphère bouclier 3D manquante** (audit 04/12). Teleport_v2 « bien, propre ».

## Sources
- Game Developer — *How we made our Shield FX for Jurassic Snap with Unity Shader Graph* (masque d'intersection par SceneDepth, masque animé, respiration par sinus) : https://gamedeveloper.com/production/how-we-made-our-shield-fx-for-jurassic-snap-with-unity-shader-graph
- 80.lv — *Dynamic Hexagon Shield Effect* (Vitalii Lupul, Unreal : Grid2D Niagara, impulsion d'impact 1→0) : https://80.lv/articles/you-will-want-this-cool-dynamic-hexagon-shield-effect-in-your-game
- 80.lv — *Creating League of Legends-Inspired Explosion VFX with UE5* (cercles et étoiles d'inspiration armillaire, Fresnel) : https://80.lv/articles/creating-league-of-legends-inspired-explosion-vfx-with-ue5
