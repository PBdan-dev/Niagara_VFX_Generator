# Cas complexes : bilan (2 décembre 2026)

Tous les cas sont des Blueprints dans `/Game/VFXCreator/Composed/`, construits sur le modèle de la boule de feu. Chacun a une couleur commune (`Couleur`) et une échelle commune (`Echelle`) réglables sur l'acteur, plus parfois une couleur de brume ou de fumée.
- **Planche récapitulative** : `previews/composes/Recap_cas_complexes.png`.
- **Planches par cas** (8 instants) et GIF : `previews/composes/<Nom>.png` et `.gif`.

Les notes sont mon jugement sur les captures. Le coût est estimé à partir des réglages des systèmes, il n'a pas été mesuré avec un profileur.

## Récapitulatif

| Cas | Blueprint | Note /5 | Systèmes lancés | Particules au pic (estimé) |
|---|---|---|---|---|
| Arc électrique + explosion | `BP_VFXC_ElectricBlast` | 3,3 | 19 | 250 à 350, + 1 lumière |
| Sort de soin | `BP_VFXC_HealSpell` | 3,2 | 6 | environ 120, + 2 lumières brèves |
| Ouverture de portail | `BP_VFXC_PortalOpen` | 3,3 | 7 (dont 4 en boucle) | environ 150, + 2 lumières brèves |
| Coup d'épée enflammé | `BP_VFXC_FireSlash` | 3,0 | 6 + 1 composant traînée | environ 150, + 1 lumière |
| Météorite | `BP_VFXC_Meteor` | 3,2 | 7 + 2 composants (boule et traînée) | environ 250, + 1 lumière |
| Cercle magique composé | `BP_VFXC_MagicCircle` | 3,1 | 4 composants en boucle | environ 100 |

## 1. Sort de soin (`BP_VFXC_HealSpell`) : 3,2
- **Déroulé** :
  - flash doux, puis cercle magique v2, halo au sol qui pulse et brume v2 légère ;
  - à 0,2 s, des scintillements qui montent ;
  - à 0,8 s, un 2e flash doux ;
  - à 1,8 s, tout est désactivé : la durée est cohérente avec le soin Pack.
- **Ce qui marche** : bonne lecture « soin » (vert, au sol, scintillements qui montent), la couleur suit `Couleur`, la durée est maîtrisée.
- **Ce qui marche moins bien** : le cercle reste visible environ 1 s après la désactivation (ses particules vivent longtemps). On n'y trouve ni croix ni colonne de lumière.
- **Briques manquantes** : une colonne de lumière douce (cylindre ou ruban vertical), des symboles qui montent.

## 2. Ouverture de portail (`BP_VFXC_PortalOpen`) : 3,3
- **Déroulé** :
  - éclat lumineux et distorsion au centre ;
  - halo violet au sol et brume v2 ;
  - à 0,25 s, le portail apparaît, avec un 2e flash et des particules qui montent ;
  - le portail, la brume et le halo restent ensuite en boucle.
- **Ce qui marche** : l'ouverture se lit bien (éclat, puis portail) et l'ambiance au sol l'accompagne bien.
- **Ce qui marche moins bien** :
  - **l'agrandissement progressif du portail ne marche pas** : changer `User.Scale` après l'apparition ne touche pas les particules déjà nées. J'ai remplacé l'animation par un éclat, puis une apparition directe ;
  - la distorsion est invisible sur le fond uni ;
  - le portail reste un sprite face caméra.
- **Briques manquantes** : un anneau d'ouverture qui s'agrandit (mesh ou anneau dont la taille suit `User.Scale` à chaque image), un vrai bord lumineux.

## 3. Coup d'épée enflammé (`BP_VFXC_FireSlash`) : 3,0
- **Déroulé** :
  - l'acteur tourne pendant 0,3 s (`RotatingMovement`), et la traînée (`NS_B_Trail`) attachée à la lame dessine l'arc ;
  - slash Flux, puis à 0,12 s, 3 petits feux Pack le long de l'arc, étincelles v2 et flash ;
  - les feux s'éteignent à 1,1 s.
- **Ce qui marche** : la traînée qui suit la lame est convaincante, l'impact est lisible et les étincelles v2 restent propres.
- **Ce qui marche moins bien** :
  - le slash Flux se voit peu à côté de la traînée ;
  - les 3 feux sont alignés et statiques, ils font « posés » ;
  - la traînée fait un tour complet au lieu d'un arc de 120°, car la rotation est trop longue.
- **Briques manquantes** : une traînée enflammée (ruban + flipbook de flamme), des flammèches qui se détachent de la lame.

## 4. Météorite (`BP_VFXC_Meteor`) : 3,2
- **Déroulé** :
  - la boule de feu (projectile Flux × 1,6) tombe en diagonale à 13 m/s, avec une traînée ;
  - à 0,75 s, elle s'arrête et disparaît, puis viennent le flash, l'explosion Flux, l'onde de choc, les débris 3D, les étincelles v2 et la marque au sol ;
  - 0,4 s plus tard, une fumée faite avec la brume v2.
- **Ce qui marche** : la chute et sa traînée se lisent très bien, l'explosion est franche.
- **Ce qui marche moins bien** :
  - l'explosion Flux (gros nuage orange) masque l'onde, les débris et la marque au sol, qui se voient peu ;
  - la fumée d'après-coup est presque invisible ;
  - aucune anticipation (ombre ou lueur au point d'impact).
- **Briques manquantes** : un marqueur d'impact au sol avant la chute, une vraie fumée sombre qui monte (différente de la brume), un cratère.

## 5. Cercle magique composé (`BP_VFXC_MagicCircle`, avec Mist_v2) : 3,1
Lisible : le cercle, sa lueur, la brume en anneau et les scintillements fonctionnent ensemble. On reste loin de la richesse de la Pack (volutes qui tournent, symboles, éclats).

## Synthèse

### Limites de l'assemblage par Blueprint
1. **Paramètres à la naissance** : changer un paramètre `User.*` après l'apparition n'affecte que les nouvelles particules. Impossible donc d'animer simplement une taille ou une couleur : il faudrait des paramètres lus à chaque image dans les systèmes, ou un Timeline.
2. **Préchauffage** : les particules préchauffées naissent avec les valeurs par défaut, avant que le Blueprint ait changé la couleur. Il faut des versions sans préchauffage pour les composés (`NS_T_Mist_v2_SansPrechauffage`, `NS_B_GroundGlow` remis sans préchauffage).
3. **Culling à l'apparition** : les Effect Types copiés des packs suppriment un effet lancé hors du champ de la caméra. `SpawnSystemAtLocation` renvoie alors « None », ce qui produit des erreurs « Accessed None » dans le Blueprint. En jeu, c'est normal ; dans les tests, il faut viser la caméra de l'éditeur. **À corriger** : tester le retour de chaque apparition avant de régler ses variables (`IsValid`).
4. **Désactivation** : désactiver un effet laisse ses particules vivantes finir leur vie. Les effets à particules longues (cercle, halo) restent donc environ 1 s de trop.
5. **Timing** : un déroulé à base de `Delay` successifs est lisible mais rigide. Pour plus de 3 phases, un Timeline ou une séquence pilotée par courbes serait plus propre.
6. **Coût** : de 6 à 19 systèmes par effet. C'est acceptable pour des effets ponctuels. Pour des effets fréquents, il faudrait des pools (pooling Niagara) ou fusionner les couches dans un seul système.

### Briques prioritaires à créer ou améliorer
1. **Anneau d'expansion** : mesh ou ruban circulaire dont le rayon suit `User.Scale` à chaque image. Utile pour l'ouverture de portail, l'onde au sol et l'impact.
2. **Colonne de lumière** (cylindre ouvert, dégradé vertical) pour le soin, la montée de niveau et les portails.
3. **Fumée sombre qui monte** (flipbook), distincte de la brume, pour les explosions et la météorite.
4. **Traînée enflammée** (ruban + flipbook de flamme) pour le slash de feu et la météorite.
5. **Distorsion** : à revoir et à valider sur un fond texturé (aujourd'hui invisible sur fond uni).
6. **Marque au sol** : plus contrastée (décal plutôt que sprite).
7. **Volutes en spirale** (ruban qui tourne) pour s'approcher du cercle Pack.

### Ce qui demanderait Blender ou des flipbooks
- **Blender** : cylindre ouvert avec UV propres et bords en dégradé (colonnes, couronne d'eau), anneau plat avec UV radiales (ondes, ouverture de portail), quelques cailloux bas poly maison (les débris actuels viennent d'un pack), un cratère.
- **Flipbooks** (rendus ou générés) : flamme (8×8), fumée qui monte (8×8), éclaboussure d'eau en couronne (la version procédurale 4×4 est limitée), éclair qui se ramifie (4×4).
