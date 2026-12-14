import os

LINE = (
    "FORMULA: Studio product photo of [PRODUCT] on [SURFACE], [ANGLE], "
    "soft window light from the left, gentle shadow to the right, "
    "[BACKGROUND] seamless backdrop, true colours, crisp label, subtle "
    "reflection, negative space top-left for a headline, photorealistic, 4:5. "
    "EXAMPLE: Studio product photo of a matte amber candle jar on pale oak, "
    "three-quarter view, soft window light from the left, gentle shadow to "
    "the right, warm cream seamless backdrop, true colours, crisp label, "
    "subtle reflection, negative space top-left for a headline, "
    "photorealistic, 4:5. Swap only the bracketed slots; keep light, colour "
    "and framing locked for a consistent shop grid."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
