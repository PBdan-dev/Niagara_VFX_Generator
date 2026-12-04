# 18 — Dissolution (mesh, personnage, objet)

## Composition typique
| Couche | Rôle |
|---|---|
| Matériau du mesh avec seuil de dissolution | disparition |
| Bord lumineux (bande au-dessus du seuil) | lecture |
| Particules émises **depuis le bord** (cendres, étincelles, pixels) | matière qui s'envole |
| (option) direction : de bas en haut, depuis un point d'impact | intention |

## Rendu / matériau
- Bruit lisse (Perlin/Simplex, texture ou procédural) comparé à un **seuil** (progress 0 → 1).
- Opacity Mask (Masked) = net, bon marché ; bord = bande `bruit < seuil + largeur` en émissif.
- Direction : ajouter un gradient (hauteur monde, distance à un point) au bruit.
- Cel : bord en couleur pleine sans dégradé ; bruit à paliers pour des découpes graphiques.
- Progression pilotée par paramètre de matériau (MID) ou Dynamic Parameter si le mesh est une particule.

## Particules du bord (Niagara)
- Spawn sur la surface du mesh (Static/Skeletal Mesh Location) ; garder seulement les particules dont la valeur de bruit est dans la bande du bord (ou spawn proportionnel au progress).
- Vitesse vers le haut + bruit, taille → 0.

## Pièges
- Seuil mal borné : reste des pixels à progress = 1 → aller légèrement au-delà (−0,05 → 1,05).
- Bord trop large = halo baveux. Dissolution trop rapide = illisible.
- Livrable = un NS ; le matériau du mesh appartient à l'objet : prévoir un mesh particule ou documenter le MID.

## Nos acquis
- **Dissolution de mesh manquante** (audit 04/12).

## Sources
- Codrops — *Implementing a Dissolve Effect with Shaders and Particles in Three.js* (seuil uProgress, bande de bord uEdge, particules gardées dans la bande) : https://tympanus.net/codrops/2025/02/17/implementing-a-dissolve-effect-with-shaders-and-particles-in-three-js/
- Mirza Beig — *Unity Tutorial: Dissolve Shader (Part 1)* (bruit, step, alpha × masque) : https://mirzabeig.substack.com/p/unity-tutorial-dissolve-shader-part-1
- Epic Developer Community — *Dissolve Material in Unreal Engine* (bord émissif, bruit animé ; détail sur la page du tutoriel) : https://forums.unrealengine.com/t/community-tutorial-dissolve-material-in-unreal-engine/2745767
