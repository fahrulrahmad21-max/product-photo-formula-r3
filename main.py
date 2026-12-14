"""Entry for "The Product Photo Prompt Formula".

One reusable image-prompt formula for studio-quality e-commerce
photos of small products: a fill-in template with four bracketed
slots, one filled example (a candle jar), and the rule for reuse.
Every photographic decision that is not a slot — light direction,
shadow, colour fidelity, label sharpness, reflection, headline
space, aspect ratio — stays locked, so a whole shop grid matches.
The text is assembled from those named parts and written to
/output/entry.txt; the gate accepts 1 to 780 characters and the
brief asks for under 120 words.
"""

import os

WORD_LIMIT = 120
LIGHT = "soft window light from the left, gentle shadow to the right"
FINISH = (
    "true colours, crisp label, subtle reflection, "
    "negative space top-left for a headline, photorealistic, 4:5"
)

TEMPLATE = (
    "FORMULA: Studio product photo of [PRODUCT] on [SURFACE], [ANGLE], "
    f"{LIGHT}, [BACKGROUND] seamless backdrop, {FINISH}."
)

EXAMPLE = (
    "EXAMPLE: Studio product photo of a matte amber candle jar on pale "
    f"oak, three-quarter view, {LIGHT}, warm cream seamless backdrop, "
    f"{FINISH}."
)

REUSE_RULE = (
    "Swap only the bracketed slots; keep light, colour and framing "
    "locked for a consistent shop grid."
)

LINE = f"{TEMPLATE} {EXAMPLE} {REUSE_RULE}"


def main() -> None:
    assert 1 <= len(LINE) <= 780, f"entry must be 1-780 chars, got {len(LINE)}"
    assert len(LINE.split()) < WORD_LIMIT, f"entry must be <{WORD_LIMIT} words, got {len(LINE.split())}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
