"""Depose les 12 demandes Flux des lots 3 et 4 (mode texte, 3 images chacune).

Ecrit d'abord en .tmp puis renomme en .json. Refuse un identifiant deja pris.
"""
import json
import pathlib

COMFY = pathlib.Path(r"C:\Users\pbdan\Claude_Files\Claude_Projects\Claude_ComfyUI")
ENTREE = COMFY / "Input_TXT"

FIN = (
    " The whole image is strictly grayscale, pure white and gray only, in a simple, clean, "
    "hand-painted anime video game style. There is a wide empty margin on every side so that "
    "nothing touches the edges of the frame. The background is completely flat pure black, with "
)
FIN_STD = FIN + "no glow outside the shape, no extra objects, no character, no text, no frame and no watermark."

DEMANDES = {
    "235001-feu-langue": (120801,
        "A grayscale image of one single stylized cartoon fire flame, seen straight from the front, "
        "vertical and centered in a square frame. The flame is wide and full, with a broad rounded "
        "bottom and five pointed tongues of different heights that curve upward. The core is pure "
        "white, the middle layer is light gray and the outer layer is darker gray, and the bottom "
        "fades out softly into black." + FIN_STD),
    "235002-soin-croix": (120811,
        "A grayscale image of one single simple healing symbol: a bold plus sign with four equal, "
        "thick arms and rounded corners, seen straight from the front and perfectly centered in a "
        "square frame. The plus sign is solid pure white with a soft thin gray edge." + FIN_STD),
    "235003-bouclier-bulle": (120821,
        "A grayscale image of one single round magic energy shield bubble, seen straight from the "
        "front as a perfect circle centered in a square frame. The outer rim is a bright white glowing "
        "ring that fades softly inward. Inside the circle there is a clean, regular honeycomb pattern "
        "of thin gray hexagon lines, brighter near the rim and nearly invisible in the dark middle." + FIN_STD),
    "235004-eclair": (120831,
        "A grayscale image of one single stylized lightning bolt, vertical and centered in a square "
        "frame, running from the top to the bottom. It is one main jagged zigzag line with sharp "
        "angular corners, thick and pure white, with three short thin side branches, and a soft thin "
        "gray edge around the white core." + FIN_STD),
    "235005-rayon-bande": (120841,
        "A seamless horizontal texture strip that fills the whole image from the left edge to the "
        "right edge, showing a straight magic energy beam. A thick, perfectly straight, pure white "
        "band runs horizontally through the exact middle, and several long, thin, gently waving gray "
        "energy strands run along it above and below. Everything flows horizontally. The strands fade "
        "to black well before the top and bottom edges. The image is strictly grayscale in a simple, "
        "clean anime video game style. The rest is completely flat pure black, with no circle, no "
        "object, no landscape, no text, no frame and no watermark."),
    "235006-cercle-magique": (120851,
        "A grayscale image of one single magic circle, seen exactly from above as a perfect flat "
        "circle centered in a square frame. It has two thin concentric outer rings with small simple "
        "abstract geometric marks between them, and one large six-pointed star made of thin straight "
        "lines inside, with a small ring in the center. All lines are pure white, thin, clean and "
        "evenly spaced. It is perfectly symmetrical." + FIN_STD),
    "235007-portail-spirale": (120861,
        "A grayscale image of one single round magic portal, seen straight from the front as a "
        "perfect circle centered in a square frame. It is a swirling vortex made of smooth curved "
        "spiral arms that turn inward, bright white and thick at the outer rim, and fading smoothly "
        "through gray to a completely black hole in the center." + FIN_STD),
    "235008-objet-etoile": (120871,
        "A grayscale image of one single simple sparkle for a collectible item in a video game: a "
        "four-pointed star with a small round pure white center and four long, slim, tapered points "
        "going up, down, left and right. The points fade softly to gray at their tips. It is perfectly "
        "symmetrical, seen straight from the front and centered in a square frame." + FIN_STD),
    "235009-niveau-colonne": (120881,
        "A grayscale image of one single vertical column of magic light rising upward, seen straight "
        "from the front and centered in a square frame. The column is made of about nine straight, "
        "slim vertical light streaks of different heights. The streaks are bright white at the bottom, "
        "and become thinner and fade softly to black toward the top. The bottom also fades out softly, "
        "with no hard edge." + FIN_STD),
    "235010-poussiere-volute": (120891,
        "A grayscale height map of one single small stylized cartoon dust puff, seen from the side and "
        "centered in a square frame. The puff is low and wide, like a small ground dust cloud kicked up "
        "by a footstep, made of five smooth, round, overlapping lobes. Each lobe is bright white at its "
        "center and fades smoothly to nearly black at its outer rim, with clear dark creases between "
        "the lobes." + FIN_STD),
    "235011-eau-gerbe": (120901,
        "A grayscale image of one single stylized cartoon water splash, seen from the side and centered "
        "in a square frame. The splash is a low crown shape that opens upward, with seven smooth, "
        "pointed, curved tongues of water of different heights and a few round droplets just above the "
        "tips. The shape is light gray with bright white highlights along its edges, and its bottom "
        "fades out softly." + FIN_STD),
    "235012-ambiance-feuille": (120911,
        "A grayscale image of one single simple stylized leaf, seen straight from above, vertical and "
        "centered in a square frame. The leaf has a smooth pointed oval shape, a short thin stem at the "
        "bottom, one thin dark central vein and a few thin side veins. Half of the leaf is white and "
        "the other half is light gray, with clean edges." + FIN_STD),
}


def main():
    for suffixe, (seed, prompt) in DEMANDES.items():
        ident = "20261201-" + suffixe
        pris = [p for d in (ENTREE, ENTREE / "_traites", ENTREE / "_erreurs", COMFY / "Output_IMG")
                if d.exists() for p in d.glob(ident + "*")]
        if pris:
            print("DEJA PRIS, ignore :", ident)
            continue
        tmp = ENTREE / (ident + ".tmp")
        corps = {"mode": "texte", "prompt": prompt, "width": 1024, "height": 1024, "count": 3, "seed": seed}
        tmp.write_text(json.dumps(corps), encoding="utf-8")
        tmp.rename(ENTREE / (ident + ".json"))
        print("depose :", ident, "seed", seed)


if __name__ == "__main__":
    main()
