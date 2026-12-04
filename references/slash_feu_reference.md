# Référence de PB : slash de feu (vidéo de 4,9 s)

Analyse image par image faite par le coordinateur le 03/12 à 20 h 18, d'après la vidéo de PB que je ne peux pas lire. C'est la cible du slash v2 (`NS_C_FireSlash_v2`) et de sa note : la référence vaut 5.

## Style, le point le plus important

Feu stylisé « anime » en cel-shading.
- **Formes pleines** à bords nets et dentelés (langues, crocs, entailles), presque opaques. Pas de nuages de sprites flous.
- **Rampe de couleur en paliers** : cœur blanc-jaune, puis jaune, orange, et bord rouge foncé, parfois avec un liseré sombre.
- **Dissolution par seuil dur** sur un bruit (érosion « step »), pas un fondu doux.
- **Peu d'éléments**, grands et très lisibles. Fond sombre, forte lueur additive autour.

## Charge 1 (faible), environ 0,5 s

- Un grand croissant plat, presque horizontal, au ras du sol, qui balaie en environ 0,15 s.
- Des langues de flamme dentelées sur le bord extérieur.
- En 0,25 s, il se défait en quelques traînées fines courbes et en braises.
- Plus rien après environ 0,5 s.

## Charge 2 (moyenne), environ 0,4 s

- Un croissant **vertical** en forme de C, comme un mur de feu dressé, plus grand.
- Les langues partent du bord supérieur.
- Même dissolution en traînées et braises.

## Charge 3 (forte, coup final), environ 2,5 s

1. Un balayage horizontal, puis un flash blanc et des rubans rouges en arc (traînées de vitesse).
2. Une **tête de dragon** (ou de lion), de profil, gueule ouverte, faite de tessons de flamme stylisés en couches.
   - Sa silhouette est très lisible : mâchoire, crinière en mèches pointues.
   - Elle fonce vers l'avant pendant environ 0,5 s.
3. Un flash blanc plein écran.
4. Une explosion : colonne de lumière verticale, tessons de flamme rayonnants, feu au sol, un peu de fumée.
5. Une grande langue de flamme verticale qui persiste environ 1,5 s avec des braises, puis s'éteint.

## Rythme

Des attaques très rapides (0,1 à 0,2 s), une tenue courte et une dissipation nette. Le contraste du timing compte autant que les formes.

## Ce que ça implique pour la v2

1. **Matériau toon pour le feu.**
   - Une texture de forme (Flux, ou masques de la bibliothèque) et un bruit qui défile.
   - Des seuils en paliers vers une rampe à 3 ou 4 couleurs.
   - Une érosion par seuil dur pilotée par l'âge.
2. **Croissants en mesh** (on garde `SM_SlashCrescent`) avec ce matériau. Horizontal pour la charge 1, vertical pour la charge 2, langues sur le bord.
3. **Dragon.**
   - Un masque Flux d'une tête de dragon ou de lion de profil, gueule ouverte, en flammes cel-shadées.
   - Un sprite ou un mesh plan qui avance, avec le matériau toon.
   - Plus 2 ou 3 couches de tessons décalés pour le volume.
4. **Finale** : flash, colonne de lumière, tessons rayonnants, langue de feu persistante, braises.

## Comment noter

Comparer côte à côte, phase par phase, avec cette description. Être sévère.
