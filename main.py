"""Beginner DIY perfume inspired by Black Opium's public notes (v2).

Prints the recipe, writes it verbatim to entry.txt next to this file, and
self-checks that it stays within the 1000-character gate with margin:
both the character count and the UTF-8 byte count must be <= 995.
Inspired-by only; not affiliated with YSL.
"""

from pathlib import Path

ENTRY = """Inspired-by Black Opium (not YSL): beginner EDP 30.00g, 18% oils.
Tools: 0.01g scale, amber bottle, funnel, gloves, 1 pipette/oil, label.
Tare bottle; add perfumer's alcohol 24.60g. Weigh base>heart>top, swirl 20s/tier:
BASE 44% vanilla fragrance oil 1.72g, patchouli EO 0.38g, cedarwood EO 0.27g
HEART 36% coffee fragrance oil 1.38g, jasmine fragrance oil 0.57g
TOP 20% pear fragrance oil 0.52g, orange blossom fragrance oil 0.41g, pink pepper EO 0.15g
Oils 5.40g + alcohol 24.60g = 30.00g. Cap, shake 1min, label date/ingredients.
Macerate dark/cool 28d (min 14d): shake daily week 1, then every 3 days; blotter-test d7/14/28. Rest 48h; filter only if sediment; decant to sprayer.
Safety: ventilate, gloves; flammable, no heat/flame. Patch-test inner elbow 24h, stop if red/itchy. Avoid eyes/broken skin/children. Obey each supplier's IFRA Category 4 max + allergen label, lowest wins. Personal use.
Pear-pink pepper sparkle over coffee-jasmine, drying to vanilla-patchouli-cedar."""

MAX_CHARS = 995
MAX_BYTES = 995


def main() -> None:
    chars = len(ENTRY)
    nbytes = len(ENTRY.encode("utf-8"))
    assert chars <= MAX_CHARS, f"entry too long: {chars} chars > {MAX_CHARS}"
    assert nbytes <= MAX_BYTES, f"entry too long: {nbytes} bytes > {MAX_BYTES}"

    out_path = Path(__file__).with_name("entry.txt")
    out_path.write_text(ENTRY, encoding="utf-8")

    print(ENTRY)
    print(f"\n[{chars} characters, {nbytes} UTF-8 bytes; gate 1000, cap 995]")


if __name__ == "__main__":
    main()
