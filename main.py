#!/usr/bin/env python3
"""Write the Black Opium-inspired DIY perfume recipe to entry.txt.

Gate (from the competition kit RULES.txt): /output/entry.txt must be
UTF-8 text of 1 to 1000 characters. This script self-checks both the
character count and the byte count, verifies that the ingredient grams
sum exactly to the stated concentrate and batch totals, and verifies
the concentrate percentage before writing anything.
"""

import os
from pathlib import Path

# Ingredient grams for the concentrate. Coffee and vanilla form the
# 9:7 axis of the recipe; the other six public notes support them.
INGREDIENTS_G = {
    "coffee absolute": 1.35,
    "vanilla absolute": 1.05,
    "jasmine absolute": 0.60,
    "orange blossom absolute": 0.45,
    "pear accord": 0.45,
    "pink pepper oil": 0.30,
    "patchouli oil": 0.60,
    "cedarwood oil": 0.60,
}
ALCOHOL_G = 24.60
EXPECTED_CONCENTRATE_G = 5.40
EXPECTED_TOTAL_G = 30.00
EXPECTED_CONCENTRATION_PCT = 18.0
GATE_MAX_CHARS = 1000
MIN_MARGIN = 5

ENTRY = """30.00g EDP (18%) inspired by Black Opium; coffee:vanilla axis 9:7.
Weigh on 0.01g scale. Absolutes: coffee 1.35g, vanilla 1.05g, jasmine 0.60g, orange blossom 0.45g. Pear accord 0.45g. Oils: pink pepper 0.30g, patchouli 0.60g, cedarwood 0.60g. Concentrate 5.40g + perfumer's alcohol 24.60g.
Add least-volatile first: vanilla, patchouli, cedar, coffee, jasmine, orange blossom, pear, pink pepper last. Stir 2min, add alcohol, stir, amber-bottle, label/date.
Macerate dark/cool 14d, shake daily d1-7. Smell checks on blotter, not skin. D3 harsh alcohol=normal, wait. D7: coffee bitter/ashtray over vanilla -> stir in +0.05g vanilla; flowers soapy -> +0.05g cedar. D14: pear/pepper gone -> +0.05g pear, rest 48h; else done. Cure 7d more before wearing.
Safety: gloves, ventilate, no flame. Obey each supplier's IFRA Cat.4 limit (pink pepper irritates, jasmine can sensitize); never use concentrate neat. Patch-test 1 spray, inner elbow, 48h; stop if red/itchy. Avoid eyes/broken skin/children."""


def self_check(entry: str) -> dict:
    """Verify gate length, gram sums, and concentration. Raise on failure."""
    chars = len(entry)
    nbytes = len(entry.encode("utf-8"))
    assert entry.strip(), "entry must not be only white space"
    assert 1 <= chars <= GATE_MAX_CHARS, f"char count {chars} outside gate"
    assert chars <= GATE_MAX_CHARS - MIN_MARGIN, (
        f"char count {chars} leaves less than {MIN_MARGIN} margin"
    )
    assert nbytes <= GATE_MAX_CHARS - MIN_MARGIN, (
        f"byte count {nbytes} leaves less than {MIN_MARGIN} margin"
    )

    concentrate = round(sum(INGREDIENTS_G.values()), 2)
    total = round(concentrate + ALCOHOL_G, 2)
    concentration = round(concentrate / total * 100, 2)
    assert concentrate == EXPECTED_CONCENTRATE_G, concentrate
    assert total == EXPECTED_TOTAL_G, total
    assert concentration == EXPECTED_CONCENTRATION_PCT, concentration

    # Every gram figure printed in the text must match the table above.
    for grams in INGREDIENTS_G.values():
        assert f"{grams:.2f}g" in entry, f"{grams:.2f}g missing from entry"
    assert f"{ALCOHOL_G:.2f}g" in entry
    assert f"{EXPECTED_CONCENTRATE_G:.2f}g" in entry
    assert f"{EXPECTED_TOTAL_G:.2f}g" in entry

    return {
        "chars": chars,
        "bytes": nbytes,
        "margin": GATE_MAX_CHARS - max(chars, nbytes),
        "concentrate_g": concentrate,
        "total_g": total,
        "concentration_pct": concentration,
    }


def main() -> None:
    stats = self_check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out_path}")
    print(
        "chars={chars} bytes={bytes} margin={margin} "
        "concentrate={concentrate_g:.2f}g total={total_g:.2f}g "
        "concentration={concentration_pct:.1f}%".format(**stats)
    )


if __name__ == "__main__":
    main()
