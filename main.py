"""Kitchen Perfumery: an inspired-by Black Opium recipe.

Differentiator versus the generic coffee-vanilla pyramid: a measured
20 g batch whose arithmetic is exact (3.60 g concentrate = 18% of
20.00 g), a stated spray/wear count, a layering order, and a one-swap
fix for a too-sweet drydown that keeps the total unchanged.
"""

import os

# Concentrate, grams. Base first, then heart, then top — the order the
# recipe tells a beginner to weigh them in.
CONCENTRATE = [
    ("patchouli oil", 0.27),
    ("cedarwood oil", 0.27),
    ("vanilla absolute", 0.90),
    ("coffee absolute", 0.90),
    ("jasmine absolute", 0.45),
    ("orange blossom absolute", 0.36),
    ("pear accord", 0.27),
    ("pink pepper oil", 0.18),
]
ALCOHOL_G = 16.40          # perfumer's alcohol
TOTAL_G = 20.00
LIMIT = 1000

ENTRY = (
    "Black Opium-inspired, measured 20g batch (18% fragrance). "
    "Weigh on a 0.01g scale, base first: patchouli oil 0.27g, "
    "cedarwood oil 0.27g, vanilla absolute 0.90g, coffee absolute "
    "0.90g; heart: jasmine absolute 0.45g, orange blossom absolute "
    "0.36g; top: pear accord 0.27g, pink pepper oil 0.18g. "
    "Concentrate totals 3.60g. Add 16.40g perfumer's alcohol "
    "(20.00g total), cap, shake 30 seconds. Macerate and cure 14 "
    "days in a dark cupboard, shaking daily for the first 7; rest "
    "48 hours, then bottle. About 230 sprays at 0.1ml each, so "
    "roughly 115 two-spray wears: cost per wear is simply your "
    "batch cost divided by 115. Too-sweet drydown? Next batch swap "
    "0.10g "
    "vanilla for 0.10g cedarwood - same 3.60g, same 18%. "
    "Patch test first: one spray inside the elbow, wait 24 hours, "
    "stop if it itches or reddens. Check each supplier's maximum "
    "use rate, keep off broken skin and eyes, and away from flame: "
    "the alcohol is flammable."
)


def check_arithmetic() -> None:
    concentrate = round(sum(grams for _, grams in CONCENTRATE), 2)
    assert concentrate == 3.60, concentrate
    assert round(concentrate + ALCOHOL_G, 2) == TOTAL_G
    assert round(concentrate / TOTAL_G * 100) == 18
    # The drydown swap must preserve the concentrate total.
    swapped = concentrate - 0.10 + 0.10
    assert round(swapped, 2) == concentrate


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    for note in ("coffee", "vanilla", "jasmine", "orange blossom",
                 "pear", "pink pepper", "patchouli", "cedar"):
        if note not in text.lower():
            raise ValueError(f"public note missing: {note}")
    return text


def report(text: str) -> str:
    """Diagnostic: length plus the batch arithmetic in one line."""
    concentrate = round(sum(grams for _, grams in CONCENTRATE), 2)
    return (
        f"{len(text)}/{LIMIT} chars; concentrate {concentrate:.2f}g + "
        f"alcohol {ALCOHOL_G:.2f}g = {TOTAL_G:.2f}g "
        f"({concentrate / TOTAL_G * 100:.0f}% fragrance)"
    )


def main() -> None:
    check_arithmetic()
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(report(entry))


if __name__ == "__main__":
    main()
