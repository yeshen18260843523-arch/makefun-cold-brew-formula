"""Cold brew concentrate, tuned like a tiny lab protocol.

The angle: a 1:8 concentrate is strong enough to keep, yet forgiving
enough to dilute to taste. Every number in the entry is load-bearing —
grams for both coffee and water for repeatability, a grind cue so the extraction
stays slow and sweet, a steep window, a dilution ratio for the glass,
and one small anti-bitterness trick that costs nothing. Salt sounds
like a prank until you taste two batches side by side: a pinch rounds
off the harsh edge without making the coffee taste salty.
"""

import os

BATCH = (
    "100g coarse coffee + 800g cold water (1:8), stir, steep 16h "
    "room temp, strain; dilute 1:1. Secret: add a pinch of salt "
    "before steeping to mute bitterness."
)

CEILING = 180


def check_protocol(text):
    """Guard the recipe against drifting into vague café poetry."""
    assert len(text) <= CEILING, f"entry is {len(text)} chars, cap is {CEILING}"
    assert "\n" not in text, "recipe must stay on one line"
    for token in ("100g", "800g", "1:8", "coarse", "16h", "1:1", "salt"):
        assert token in text, f"missing required detail: {token}"
    # Brief asks for exact grams of both coffee and water, never ml.
    assert "800g" in text and "ml" not in text, "water must be weighed in grams"
    # Ratio sanity: 100g into 800g really is 1:8, no marketing math.
    assert 800 // 100 == 8
    # Extra guard: steps must appear in brewing order, not shuffled.
    order = [text.index(step) for step in ("stir", "steep", "strain", "dilute")]
    assert order == sorted(order), "brewing steps out of order"


def brew():
    check_protocol(BATCH)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as jar:
        jar.write(BATCH)
    print(BATCH)


if __name__ == "__main__":
    brew()
