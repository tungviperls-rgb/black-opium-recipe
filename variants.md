# Black Opium inspired-by — v3 internal variants

Goal: beat v2 (982 chars, 30.00g EDP at 18%, oils 5.40g + alcohol 24.60g,
tiers 44/36/20) on the judge order: correct public notes > sensible grams >
safe steps > clarity. Public-note tiers used throughout: TOP pear / pink
pepper / orange blossom, HEART coffee / jasmine, BASE vanilla / patchouli /
cedar. All variants ASCII-only (chars = UTF-8 bytes), gate 1000, cap 995.

Scoring weights follow the judge order: Notes 40, Grams 30, Safety 20,
Clarity 10 (total 100).

## Variants considered

1. **V2 baseline** — vanilla 1.72, coffee 1.38, jasmine 0.57, pear 0.52,
   orange blossom 0.41, patchouli 0.38, cedarwood 0.27, pink pepper 0.15.
   Correct tiers and exact sums, but the beginner must re-tare or mentally
   track each addition, alcohol strength is unspecified, patch test is only
   24h, and the IFRA rule has no remedy if a supplier max is lower.
   Score: Notes 36, Grams 26, Safety 16, Clarity 8 = **86**. The bar to beat.
2. **Cumulative-scale + lower-EO rebalance (WINNER)** — same 30.00g/18%
   frame; vanilla 1.75, coffee 1.46, jasmine 0.56, pear 0.54, orange
   blossom 0.38, patchouli 0.34, cedarwood 0.25, pink pepper 0.12
   (oils 5.40g). Every addition is given both as a delta and as a
   cumulative scale target (24.60 -> 26.35 -> ... -> 30.00), so no
   re-taring and any weighing slip is visible at once. 96% perfumer's
   alcohol specified; IFRA-documented skin-safe FOs; patch test 24-48h;
   IFRA remedy stated (cut that oil, top alcohol back to 30.00g).
   Score: Notes 38, Grams 29, Safety 19, Clarity 10 = **96**.
3. **Coffee-forward 30%** — coffee 1.62g (30% of oils), vanilla 1.55g.
   Signature note leads harder, but jasmine/pear are buried and it reads
   as a coffee scent, not the floral-gourmand balance. 32/26/17/8 = **83**.
4. **Vanilla gourmand 36%** — vanilla 1.94g, coffee 1.25g. Cozy drydown,
   but sweetness flattens the pear/pink-pepper opening and coffee identity
   fades. 33/26/17/8 = **84**.
5. **Bright top 26%** — pear 0.70, orange blossom 0.50, pink pepper 0.20
   (top 1.40g), base cut to 2.05g. Sparkling first spray, weak drydown,
   poor EDP longevity; pink pepper also rises to 0.67% of finished product.
   33/24/15/8 = **80**.
6. **Floral heart** — jasmine 0.85, orange blossom 0.58, coffee 1.10.
   Pretty white-floral drift; loses the coffee core that defines the
   reference. 31/25/17/8 = **81**.
7. **Woody/dark base 50%** — patchouli 0.60, cedarwood 0.45, vanilla 1.65.
   Earthy drydown dominates; patchouli hits 2.00% of finished product,
   closest of all variants to supplier IFRA ceilings. 32/23/13/8 = **76**.
8. **15% EDT** — oils 4.50g + alcohol 25.50g. Softer and cheaper, but the
   coffee-vanilla warmth needs EDP strength; grams read underpowered.
   34/23/18/8 = **83**.
9. **20% parfum** — oils 6.00g + alcohol 24.00g. Stronger, but every EO
   rises ~11% toward IFRA Category 4 ceilings and beginners over-apply.
   35/24/13/8 = **80**.
10. **15g half batch** — oils 2.70g, pink pepper 0.06g. Cheap to test, but
    a 0.01g scale step is 17% of the smallest ingredient; unrepeatable.
    35/20/17/7 = **79**.
11. **Oils-first concentrate** — blend oils neat, macerate 7d, then dilute.
    Viscous vanilla/patchouli cling to glass, additions cannot be verified
    on the scale as cleanly, and it breaks the base->heart->top into
    alcohol method. 35/24/16/6 = **81**.
12. **Two-stage maceration** — base+heart macerate 21d, top added for last
    7d. Fresher opening in theory, but two openings of the bottle invite
    contamination/oxidation and confuse a first-timer. 36/26/15/5 = **82**.
13. **Natural absolutes/CO2** — vanilla absolute, coffee CO2, jasmine
    absolute instead of FOs. Closer to raw materials, but costly, viscous,
    harder to weigh at 0.01g steps, and allergen/IFRA paperwork is murkier
    for a first-timer. 36/21/14/6 = **77**.
14. **Water/glycerin fixative** — add 0.60g distilled water + glycerin for
    longevity. Risks clouding and separation in a high-alcohol EDP and
    dilutes the 18% claim; no longevity evidence at this dose.
    34/20/15/7 = **76**.

## Why the winner beats v2

- **Notes (38 vs 36)**: coffee, the signature note, rises from 25.6% to
  27.0% of oils and pear from 9.6% to 10.0%, while patchouli falls from
  7.0% to 6.3% so the drydown supports instead of muddying. Tier split
  43.3/37.4/19.3 (base/heart/top) vs v2's 44/36/20 — heart slightly
  stronger, where coffee-jasmine lives. All 8 public notes, correct tiers.
- **Grams (29 vs 26)**: sums are exact (deltas 1.75+0.34+0.25+1.46+0.56+
  0.54+0.38+0.12 = 5.40g; 5.40+24.60 = 30.00g) AND every step carries a
  cumulative scale target, so the beginner never re-tares and a slip
  shows immediately. Smallest item 0.12g is still 12 scale steps.
  `main.py` audits both the deltas and the cumulative ladder with Decimal.
- **Safety (19 vs 16)**: every EO drops as a share of the finished
  product — patchouli 1.27% -> 1.13%, cedarwood 0.90% -> 0.83%, pink
  pepper 0.50% -> 0.40% — more headroom under IFRA Category 4 maxima.
  FOs must be IFRA-documented and skin-safe, alcohol strength is fixed at
  96% perfumer's, patch test widened to 24-48h, and the IFRA rule now has
  an actionable remedy (cut that oil, top alcohol back to 30.00g) instead
  of v2's bare "lowest wins". "Not for sale" replaces vague personal use.
- **Clarity (10 vs 8)**: one pipette per oil, no re-tare, cumulative
  targets, gentle-shake maceration upright in the dark with blotter
  checkpoints d7/14/28, 48h rest, filter only if sediment — each step is
  checkable by a first-timer without arithmetic.
- **Length**: ASCII-only, 989 characters = 989 UTF-8 bytes, under the
  995 cap and 11 below the 1000 gate.
