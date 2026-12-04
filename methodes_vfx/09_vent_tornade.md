# 09 — Vent / tornade

## Composition typique
| Couche | Rôle |
|---|---|
| 2–4 meshes coniques/cylindres emboîtés | silhouette, volume |
| Noyau (cylindre émissif + cylindre à dissolution) | cœur lisible |
| Poussière/sable dense à la base | ancrage |
| Débris en orbite | échelle, vie |
| Traits de vent (ribbons fins) | direction |
| Anneau de poussière au sol | contact |

## Rendu / matériau
- **Torsion dans le shader**, pas dans le mesh : texture qui défile le long de la spirale ; chaque couche à sa vitesse (**externes lentes, internes rapides**).
- Déplacement de vertex par bruit flou défilant (zones claires bougent plus) = mouvement chaotique.
- Érosion par bruit nuageux + paliers → poussière/sable ; dissolution pour isoler le noyau.
- Bords haut/bas fondus (masque V).

## Meshes / textures (nos outils)
- Cône/cylindre Python subdivisé, arêtes régulières, **UV aussi carrées que possible** ; un cône générique sert à plusieurs effets.
- Silhouette **courbée en sinusoïde** (offset latéral selon la hauteur), pas un cône droit (retour SandTornado_v2).

## Réglages Niagara
- Mesh renderer, rotation continue par instance ; débris : Vortex Force + Point Attraction + Drag.
- Dynamic Parameter : vitesse de défilement et seuil d'érosion par couche.

## Pièges
- Cône trop parfait. Une seule vitesse pour toutes les couches = carton qui tourne.
- Torsion modélisée dans le mesh = impossible à régler ensuite.

## Nos acquis
- SandTornado_v2 « très correcte mais trop conique ».

## Sources
- 80.lv — *Creating a Tornado in Unity* (Maxime Catel : cylindres, WPO par bruit, vitesses par couche, noyau à dissolution) : https://80.lv/articles/creating-a-tornado-in-unity/
- Real Time VFX — *How do you make your tornado meshes?* (cône subdivisé, torsion dans le shader, UV carrées, mesh réutilisable) : https://realtimevfx.com/t/how-do-you-make-your-tonado-meshes/20420
- 80.lv — *Stylized Tornado VFX Set Up with Unreal Engine's Niagara* (Gustavo Dresch Rosa : mesh conique, couches, orbites) : https://80.lv/articles/neat-stylized-tornado-vfx-set-up-in-unreal-engine-s-niagara
