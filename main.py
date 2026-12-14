"""A fill-in prompt formula for studio product photos.

Every photographic decision is a locked slot: product, surface,
angle, lens, key light, background hex, style and crop, plus one
scale prop so buyers can judge size. The filled example is a
250 g matte-black coffee bag on scratched walnut. Under 120 words.
"""

from pathlib import Path

FORMULA = (
    "FORMULA: [PRODUCT] on [SURFACE], [ANGLE: 45° three-quarter | "
    "flat-lay | eye-level], 85mm f/8, [KEY LIGHT: softbox left | "
    "window light] + white bounce right + faint rim, seamless "
    "[BACKGROUND #hex], [STYLE: crisp catalogue | warm lifestyle], "
    "4:5 crop, one [SCALE PROP] beside it for size, true colour, "
    "legible label, soft shadow, no hands, no added text. "
    "EXAMPLE: 250 g matte-black coffee bag on scratched walnut, "
    "eye-level, 85mm f/8, window light left + bounce right, "
    "seamless #EDE6DA, warm catalogue, 4:5 crop, a short row of "
    "roasted beans for scale, legible label, soft shadow, no "
    "hands, no added text."
)
LIMIT = 780
MAX_WORDS = 119
SPOT = Path("/output/entry.txt")


def check_formula(text):
    """Hold the formula to the bounty's character and word limits."""
    if not text:
        raise ValueError("formula is empty")
    if len(text) > LIMIT:
        raise ValueError(f"formula runs {len(text)} chars, limit {LIMIT}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"formula runs {len(text.split())} words, limit {MAX_WORDS}")
    if text.strip() != text:
        raise ValueError("formula carries edge padding")
    if any(mark in text for mark in "\n\r\t"):
        raise ValueError("formula must fit on one line")


def shoot():
    check_formula(FORMULA)
    SPOT.parent.mkdir(parents=True, exist_ok=True)
    SPOT.write_text(FORMULA, encoding="utf-8")
    if SPOT.read_text(encoding="utf-8") != FORMULA:
        raise OSError("formula on disk differs from the source")
    spare = LIMIT - len(FORMULA)
    print(f"photo formula written: {len(FORMULA)} chars, {len(FORMULA.split())} words, {spare} spare")


if __name__ == "__main__":
    shoot()
