"""Depose les demandes Flux des reprises v2 (mode texte).

Ecrit d'abord en .tmp puis renomme en .json. Refuse un identifiant deja pris.
"""
import json
import pathlib

COMFY = pathlib.Path(r"C:\Users\pbdan\Claude_Files\Claude_Projects\Claude_ComfyUI")
ENTREE = COMFY / "Input_TXT"
STYLE = " The whole image is strictly grayscale, pure white and gray only, in a simple, clean, hand-painted anime video game style."
FOND = (" There is a wide empty margin on every side so that nothing touches the edges of the frame."
        " The background is completely flat pure black, with no extra objects, no character, no text, no frame and no watermark.")
RACCORD = (" The pattern is perfectly seamless and tileable: it continues across the left and right edges with no border."
           " The rest of the image is completely flat pure black, with no object, no landscape, no text, no frame and no watermark.")

DEMANDES = {
    "184501-eclair-bande": (121001, 1024, 256,
        "A seamless horizontal texture strip of one single electric lightning arc that runs from the left edge to the right edge"
        " through the middle of the image. The arc is a sharp jagged zigzag line with many small irregular angular turns, a thin pure"
        " white hot core and a soft gray glow around it, and a few very short thin side sparks." + STYLE + RACCORD),
    "184502-eclair-branche": (121011, 1024, 1024,
        "A grayscale image of one single small lightning branch seen straight from the front, centered in a square frame. It is a thin"
        " jagged electric line that forks two or three times into thinner and thinner branches, like a small piece of a lightning"
        " strike, with a pure white core and a faint gray glow." + STYLE + FOND),
    "184503-eau-goutte": (121021, 1024, 1024,
        "A grayscale image of one single stylized water drop flying fast, vertical and centered in a square frame. The drop is a long"
        " slim teardrop: a round head at the bottom and a thin tail that fades upward. The body is light gray and translucent-looking,"
        " with one bright white highlight on its head and a slightly darker gray rim." + STYLE + FOND),
    "184504-eau-couronne": (121031, 1024, 1024,
        "A grayscale image of one single stylized water splash crown seen from the side, centered in a square frame. It is a thin"
        " curved sheet of water shaped like an open cup that rises from a flat base, with about nine pointed tips along its top edge"
        " and a small round droplet above each tip. The sheet is light gray and translucent-looking with bright white highlights along"
        " its rim, and its base fades out softly." + STYLE + FOND),
    "184505-eau-bruine": (121041, 1024, 1024,
        "A grayscale image of one small cloud of fine water spray, centered in a square frame. It is made of many tiny round droplets"
        " of different sizes, denser and brighter in the middle and sparse at the edges, with a very soft faint mist between them." + STYLE + FOND),
    "184506-feu-langues": (121051, 1024, 1024,
        "A grayscale image of one single tall stylized flame tongue, vertical and centered in a square frame. The flame is slim and"
        " flowing, with a rounded base and one curved pointed tip that leans slightly to one side, and one small secondary tip. The"
        " core is pure white, the outer layer is light gray, and the base fades out softly into black." + STYLE + FOND),
    "184507-soin-anneau": (121061, 1024, 1024,
        "A grayscale image of one single soft magic healing ring seen exactly from above, a perfect circle centered in a square frame."
        " It is a smooth glowing ring, bright white on its inner edge and fading softly outward, with a very faint soft glow filling"
        " the inside of the circle and a few small round dots of light along the ring." + STYLE + FOND),
    "184508-bouclier-hexagones": (121071, 1024, 1024,
        "A seamless square texture of a regular honeycomb grid made of thin hexagon outlines that fills the whole image edge to edge."
        " The lines are thin and light gray, slightly brighter where three hexagons meet, and the inside of every hexagon is pure black."
        " All hexagons have exactly the same size." + STYLE + " The pattern is perfectly seamless and tileable on all four edges,"
        " with no border, no vignette, no text, no frame and no watermark."),
    "184509-rayon-flux": (121081, 1024, 256,
        "A seamless horizontal texture strip of flowing magic energy that fills the whole image from the left edge to the right edge."
        " Many long thin smooth streaks and small elongated dashes flow horizontally, all pointing in the same direction, brightest"
        " and densest in the middle of the image height and fading to black toward the top and the bottom." + STYLE + RACCORD),
    "184510-niveau-eclat": (121091, 1024, 1024,
        "A grayscale image of one single small sharp crystal shard of light, vertical and centered in a square frame. It is a slim"
        " elongated diamond shape with straight edges and a pointed top and bottom, pure white in the center and light gray at the"
        " edges, with a thin bright line along its middle." + STYLE + FOND),
    "184511-niveau-anneau": (121101, 1024, 1024,
        "A grayscale image of one single ring of light bursting outward, seen exactly from above, a perfect circle centered in a"
        " square frame. The ring is thin and bright white on its outer edge, with short straight rays pointing outward all around it"
        " and a soft gray glow inside. It is perfectly symmetrical." + STYLE + FOND),
    "184512-feu-braises": (121111, 1024, 1024,
        "A grayscale image of one single tiny ember spark, centered in a square frame: a small soft round dot of light, pure white"
        " in the center with a soft gray glow around it that fades smoothly to black." + STYLE + FOND),
}


def main():
    for suffixe, (seed, l, h, prompt) in DEMANDES.items():
        ident = "20261202-" + suffixe
        pris = [p for d in (ENTREE, ENTREE / "_traites", ENTREE / "_erreurs", COMFY / "Output_IMG")
                if d.exists() for p in d.glob(ident + "*")]
        if pris:
            print("DEJA PRIS, ignore :", ident)
            continue
        tmp = ENTREE / (ident + ".tmp")
        corps = {"mode": "texte", "prompt": prompt, "width": l, "height": h, "count": 3, "seed": seed}
        tmp.write_text(json.dumps(corps), encoding="utf-8")
        tmp.rename(ENTREE / (ident + ".json"))
        print("depose :", ident, "seed", seed, f"{l}x{h}")


if __name__ == "__main__":
    main()
