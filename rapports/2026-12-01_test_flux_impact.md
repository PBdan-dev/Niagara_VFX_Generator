# Test Flux2 → Niagara : impact (2026-12-01)

Travail demandé par l'assistant du projet. Il m'a indiqué que PB valide la couleur et la taille de `NS_Impact_Ice_02`.

## 1. Résultat

**Le pipeline Flux2 → Niagara fonctionne de bout en bout** : génération, préparation, import, Material Instance, effet et captures. Unreal était fermé au début. La génération et la préparation ont été faites en attendant.

| Élément | Chemin |
|---|---|
| Effet retenu | `/Game/VFXCreator/Generated/Flux/NS_Impact_Flux_01` |
| Textures | `/Game/VFXCreator/Textures/Impact/T_Impact_Flux_01`, `_02`, `_03` et `_03_Doux` (utilisée) |
| Material Instances | `/Game/VFXCreator/Materials/MI_Impact_Flux_03_Doux` (utilisée) et `MI_Impact_Flux_03` |
| Copie de test, masque brut | `/Game/VFXCreator/Tests/NS_Test_Impact_Flux_03_Brut` |
| Niveau de capture | `/Game/VFXCreator/Maps/L_VFXStudio` (fond sombre, exposition verrouillée) |
| Planche | `previews\compare_impact\flux_vs_pack.png` |

## 2. Génération avec ComfyUI

Selon le skill utilisé, le modèle est FLUX.2 Klein 9B. Demande en mode `texte`, 1024 x 1024, `count` 3, seed de départ 120101. Résultat : `ok`, aucune erreur, 28,1 s. La demande a attendu plus de 1 min 50 avant d'être traitée.

| Masque | Image dans `Claude_ComfyUI\Output_IMG\` | Seed |
|---|---|---|
| 1 | `20261201-171600-impact-eclat_01.png` | 120101 |
| 2 | `20261201-171600-impact-eclat_02.png` | 120102 |
| 3 | `20261201-171600-impact-eclat_03.png` | 120103 |

Prompt, identique pour les 3 images :

> A single stylized impact burst seen straight from the front, perfectly centered in a square frame. It is a round radial starburst made of about twenty short tapered brush-like strokes that radiate outward from a soft bright glowing center, with slightly uneven lengths, like a classic hand-painted sword hit flash in a video game. The burst is pure white and smooth light gray only, strictly grayscale, and it fades softly at the tips of the strokes. The burst is compact and fills only the middle half of the image, with a wide empty margin on every side, so nothing touches the edges of the frame. The background is completely flat pure black, with no gradient, no smoke, no particles, no stars, no flower, no petals, no text, no frame and no watermark.

Écart avec le prompt : les formes occupent environ 75 à 80 % de la largeur, au lieu de la moitié demandée. Aucune ne touche le cadre. Elles sont plus piquantes que l'éclat du pack, qui est plus rond et plus doux.

## 3. Préparation

Script : `scripts\preparer_masques.py`. Il convertit en niveaux de gris, ramène à 0 les niveaux jusqu'à 10/255, recentre la forme, garde au moins 8 % de marge et réduit à 512 x 512.

Contrôle des 3 masques : niveau maximal de 0 sur les bords (8 pixels), niveaux de 0 à 255.

Fichiers dans `textures\impact\` :
- `T_Impact_Flux_01..03_gris.png` : niveaux de gris
- `T_Impact_Flux_01..03_rgba.png` : masque dans RGB et dans l'alpha, au cas où le matériau lirait l'alpha
- `T_Impact_Flux_vignettes.png` : les 3 masques côte à côte
- `sources\` : copies des images de ComfyUI
- `apercu_brut.png` : aperçu des images avant préparation

**Choix : masque 3**, le plus dense, dans une version au centre adouci : `T_Impact_Flux_03_doux_gris.png` (script `scripts\adoucir_masque.py`). Son centre est assombri, ses bords légèrement floutés et son niveau maximal réduit (201/255). Je n'ai comparé dans l'effet que le masque 3, brut et adouci, pas les masques 1 et 2. Les versions `_rgba` ne sont pas utilisées : le matériau ne lit pas l'alpha.

## 4. Texture d'origine et matériau, lus dans Unreal

- **Emitter** : `Impact_Flare_Purple`, avec `MI_VFX_Flare_10` et la texture **`T_VFX_Flare_10`**.
- **Texture** : 512 x 512, `TC_Default`, DXT1, sans sRGB, sans alpha. Son centre est sombre ; `Impact_Glow` (texture `T_VFX_Glow_2`) apporte le halo.
- **Matériau `M_VFX_VFX_Particle`** : Translucent, Unlit, deux faces. Couleur = couleur de la particule x **RGB** de la texture. Opacité = alpha de la particule x **R** de la texture, avec un fondu de profondeur optionnel.
- **Choix d'import** : image en niveaux de gris, avec les mêmes réglages que la texture d'origine. `TC_Masks` a été évité : il peut être incompatible avec le type de sampler déclaré dans le matériau.
- **Material Instances** : elles ont `MI_VFX_Flare_10` pour parent et ne changent que la texture. Le pack reste donc nécessaire.

## 5. Comparaison

- `NS_Impact_Flux_01` est une copie de `NS_T_Impact`. Seul le matériau d'`Impact_Flare_Purple` change. 0 erreur, 6 avertissements venant du pack, enregistré.
- **Masque brut écarté** : il devient un disque blanc uni et perd ses détails.
- **Masque adouci retenu** : ses traits restent lisibles et son cœur est moins brûlé que celui du masque brut. Il est plus piquant et plus graphique que celui du pack.
- **Captures** : temps calculés pour la première vue de chaque colonne (le pack), soit le nombre d'images du log x 2 ms : 12, 27, 50 et 69 images, donc 0,024 / 0,054 / 0,100 / 0,138 s. La vue Flux est environ 5 ms plus tard. Les étincelles sont aléatoires.

## 6. Problèmes

1. Unreal était fermé au début : la connexion au port 8001 était refusée. Elle est revenue après son ouverture.
2. Une commande qui lisait la ligne de commande de l'éditeur a été refusée. Je ne l'ai pas contournée. J'ai vérifié le projet dans le log, par le serveur MCP du port 8001.
3. L'éditeur avait ouvert au démarrage un niveau sans nom (modèle Open World), marqué comme modifié. Il contenait les mêmes 145 acteurs que la fois précédente, et je n'en ai vu aucun d'ajouté. Je l'ai remplacé par `L_VFXStudio` sans l'enregistrer. Je n'ai pas comparé les réglages de chaque acteur.
4. La durée d'image modifiée pour le ralenti est remise à 0,4 s et enregistrée.
