#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Black Opium recipe (v4).

Prints the winning entry text and verifies it before doing so:
- entry length within the 1000 character / 1000 UTF-8 byte gate
- the three tier subtotals sum to the concentrate weight
- concentrate + alcohol equals the batch weight at 16% EDP
- every public note is present in the entry text
Also writes entry.txt containing exactly the entry text (no trailing newline).
"""

ENTRY = """Black Opium-inspired EDP, 20.00g (not the proprietary formula). Use a 0.01g scale.
Make 3 mini-cups; check each subtotal before mixing.
TOP 0.95g: pear fragrance oil 0.45, orange blossom 0.35, pink pepper oil 0.15.
HEART 1.25g: coffee CO2/absolute 0.85, jasmine absolute 0.40.
BASE 1.00g: vanilla absolute 0.70, patchouli oil 0.18, cedarwood oil 0.12.
Concentrate 0.95+1.25+1.00=3.20g. Add perfumer's alcohol 16.80g: 3.20/20.00=16% EDP.
Smell-check: top=bright pear sparkle, heart=coffee softened by jasmine, base=warm vanilla-wood. If a cup smells wrong, fix that cup only.
Pour base, then heart, then top into alcohol; swirl 1 min, cap, label date/ingredients. Rest dark/cool 14 days, shake daily; coffee/vanilla round out, sharp pepper fades.
Safety: ventilate; flammable, keep from flame/eyes/children; never apply concentrate neat. Patch-test spray on inner elbow, wait 24h; stop if red/itchy. Check each supplier's skin-use limit; avoid broken skin/pregnancy unless supplier says safe."""

# Grams per ingredient, grouped by tier (the three mini-cups).
TIERS = {
    "top": {"pear": 0.45, "orange blossom": 0.35, "pink pepper": 0.15},
    "heart": {"coffee": 0.85, "jasmine": 0.40},
    "base": {"vanilla": 0.70, "patchouli": 0.18, "cedarwood": 0.12},
}
ALCOHOL_G = 16.80
BATCH_G = 20.00
GATE = 1000


def main() -> None:
    subtotals = {tier: round(sum(items.values()), 2) for tier, items in TIERS.items()}
    assert subtotals == {"top": 0.95, "heart": 1.25, "base": 1.00}, subtotals

    concentrate_g = round(sum(subtotals.values()), 2)
    assert concentrate_g == 3.20, concentrate_g
    assert round(concentrate_g + ALCOHOL_G, 2) == BATCH_G
    concentration_pct = concentrate_g / BATCH_G * 100
    assert concentration_pct == 16.0, concentration_pct

    for items in TIERS.values():
        for note, grams in items.items():
            assert note in ENTRY, f"missing note: {note}"
            assert f"{grams:.2f}" in ENTRY, f"missing grams for {note}"
    assert "16.80g" in ENTRY and "20.00g" in ENTRY and "16% EDP" in ENTRY
    assert "Patch-test" in ENTRY and "14 days" in ENTRY

    chars = len(ENTRY)
    utf8_bytes = len(ENTRY.encode("utf-8"))
    assert chars <= GATE, f"entry is {chars} characters, gate is {GATE}"
    assert utf8_bytes <= GATE, f"entry is {utf8_bytes} UTF-8 bytes, gate is {GATE}"

    with open("entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)

    print(ENTRY)
    print("--- checks ---")
    print(f"characters: {chars} / {GATE}")
    print(f"utf-8 bytes: {utf8_bytes} / {GATE}")
    print(f"tier subtotals: top {subtotals['top']:.2f}g + heart {subtotals['heart']:.2f}g "
          f"+ base {subtotals['base']:.2f}g = concentrate {concentrate_g:.2f}g")
    print(f"batch: {concentrate_g:.2f}g concentrate + {ALCOHOL_G:.2f}g alcohol "
          f"= {BATCH_G:.2f}g at {concentration_pct:.0f}% EDP")
    print("all checks passed; entry.txt written")


if __name__ == "__main__":
    main()
