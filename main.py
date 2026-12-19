"""Beginner DIY perfume inspired by Black Opium's public notes (v3).

Prints the recipe and writes it verbatim to /output/entry.txt (creating
the directory if needed) plus entry.txt next to this file. Self-checks:
the entry stays within the 1000-character gate with margin (both the
character count and the UTF-8 byte count must be <= 995), and the oil
deltas sum exactly to 5.40g on top of 24.60g alcohol = 30.00g.
Inspired-by only; not affiliated with YSL.
"""

from decimal import Decimal
from pathlib import Path

ENTRY = """Inspired-by Black Opium (not YSL): beginner EDP 30.00g, 18% oils.
0.01g scale, amber bottle, 1 pipette/oil; IFRA-documented skin-safe fragrance oils (FO).
Tare bottle; 96% perfumer's alcohol to 24.60g. No re-tare: cumulative targets, swirl 20s/tier:
BASE vanilla FO 26.35 (+1.75g), patchouli EO 26.69 (+0.34g), cedarwood EO 26.94 (+0.25g)
HEART coffee FO 28.40 (+1.46g), jasmine FO 28.96 (+0.56g)
TOP pear FO 29.50 (+0.54g), orange-blossom FO 29.88 (+0.38g), pink-pepper EO 30.00 (+0.12g)
Oils 5.40+alcohol 24.60=30.00g. Cap, shake 1min, label date/ingredients.
Macerate dark/cool/upright 28d (min 14d): shake gently daily wk1, then q3d; blotter d7/14/28. Rest 48h; filter only if sediment; decant.
Safety: ventilate, gloves; flammable, no flame/heat. Patch-test inner elbow 24-48h, stop if red/itchy. Avoid eyes/broken skin/children. Obey supplier IFRA Cat.4 max; if lower, cut that oil, top alcohol to 30.00g. Not for sale.
Pear/pink pepper, coffee/jasmine, then vanilla/patchouli/cedar."""

MAX_CHARS = 995
MAX_BYTES = 995

ALCOHOL_G = Decimal("24.60")
# (ingredient, delta grams) in weighing order: base -> heart -> top.
OILS = [
    ("vanilla FO", Decimal("1.75")),
    ("patchouli EO", Decimal("0.34")),
    ("cedarwood EO", Decimal("0.25")),
    ("coffee FO", Decimal("1.46")),
    ("jasmine FO", Decimal("0.56")),
    ("pear FO", Decimal("0.54")),
    ("orange-blossom FO", Decimal("0.38")),
    ("pink-pepper EO", Decimal("0.12")),
]


def main() -> None:
    chars = len(ENTRY)
    nbytes = len(ENTRY.encode("utf-8"))
    assert ENTRY.isascii(), "entry must be ASCII-only"
    assert chars <= MAX_CHARS, f"entry too long: {chars} chars > {MAX_CHARS}"
    assert nbytes <= MAX_BYTES, f"entry too long: {nbytes} bytes > {MAX_BYTES}"

    oils_g = sum(delta for _, delta in OILS)
    total_g = ALCOHOL_G + oils_g
    assert oils_g == Decimal("5.40"), f"oils sum {oils_g}g != 5.40g"
    assert total_g == Decimal("30.00"), f"total {total_g}g != 30.00g"

    # Audit the cumulative scale ladder printed in the entry: each running
    # total must match the target a beginner reads off the scale, and each
    # target must literally appear in the entry text.
    expected_cumulative = [
        Decimal(x)
        for x in ("26.35", "26.69", "26.94", "28.40",
                  "28.96", "29.50", "29.88", "30.00")
    ]
    running = ALCOHOL_G
    for (name, delta), expected in zip(OILS, expected_cumulative):
        running += delta
        assert running == expected, (
            f"{name}: cumulative {running}g != printed target {expected}g"
        )
        assert f"{expected} (+{delta}g)" in ENTRY, (
            f"{name}: target {expected} (+{delta}g) missing from entry text"
        )

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    Path(__file__).with_name("entry.txt").write_text(ENTRY, encoding="utf-8")

    print(ENTRY)
    print(f"\n[{chars} characters, {nbytes} UTF-8 bytes; gate 1000, cap 995]")
    print(f"[oils {oils_g}g + alcohol {ALCOHOL_G}g = {total_g}g]")


if __name__ == "__main__":
    main()
