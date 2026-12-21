# Kitchen Perfumery v5 — internal variant competition

Gate confirmed from the kit `RULES.txt`: `/output/entry.txt`, UTF-8,
1–1000 characters. All variants were drafted to ≤995 characters and
≤995 bytes (ASCII only, so bytes = characters), with grams summed by
script before scoring.

Prior angles deliberately NOT reused: v1 plain 30g/18% note list,
v2 layer percentages, v3 cumulative no-re-tare scale marks,
v4 three mini top/heart/base cups.

Judge criteria, in order: (1) accuracy to the public notes
(black coffee, vanilla, jasmine, orange blossom, pear, pink pepper,
patchouli, cedar), (2) sensible grams, (3) safe beginner steps,
(4) clarity. Each scored /10; weighted total = 4·notes + 3·grams +
2·safety + 1·clarity (max 100), reflecting the judge's stated order.

| # | Variant angle | Batch / scheme | Notes | Grams | Safety | Clarity | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | Classic pyramid list, top→base order | 20g, 15%, 8 notes by layer | 8 | 8 | 6 | 8 | 76 |
| 2 | Coffee-forward espresso shot | 25g, coffee 40% of concentrate | 7 | 7 | 6 | 8 | 69 |
| 3 | Vanilla gourmand, dessert-leaning | 30g, vanilla > coffee | 6 | 8 | 7 | 8 | 70 |
| 4 | White-flower forward, jasmine-led | 30g, jasmine+orange blossom 45% | 6 | 7 | 5 | 7 | 62 |
| 5 | All materials as 10% DPG dilutions | 50g, beginner-proof weighing | 7 | 6 | 9 | 5 | 69 |
| 6 | Oil roll-on, no alcohol | 10g in fractionated coconut oil | 6 | 7 | 8 | 8 | 69 |
| 7 | 10g mini trial batch | 10g, 18%, 0.01g scale critical | 8 | 5 | 6 | 7 | 66 |
| 8 | Drops + grams hybrid | 30g, drops for potent oils | 8 | 4 | 6 | 6 | 62 |
| 9 | Two-stage alcohol split (half now, half day 7) | 30g, 18% | 8 | 8 | 7 | 6 | 76 |
| 10 | DPG pre-blend of absolutes, then alcohol | 30g, absolutes pre-dissolved | 8 | 7 | 7 | 6 | 73 |
| 11 | Sparkling pear/pink-pepper opening | 30g, top notes doubled | 6 | 6 | 5 | 8 | 60 |
| 12 | **Volatility-order addition + dated smell checkpoints with fixed 0.05g corrections** | **30.00g, 18%, coffee:vanilla 9:7 axis** | **9** | **9** | **9** | **9** | **90** |

## Why #12 wins

- **Notes (9):** all 8 public notes present, with coffee (1.35g) and
  vanilla (1.05g) as the named 9:7 axis — the signature pairing —
  white flowers next (0.60g + 0.45g), pear/pink pepper as the
  smaller opening (0.45g + 0.30g), patchouli/cedar as base
  (0.60g + 0.60g). Variants 2–4 and 11 each distort one axis.
- **Grams (9):** concentrate sums exactly: 1.35+1.05+0.60+0.45+
  0.45+0.30+0.60+0.60 = 5.40g; +24.60g alcohol = 30.00g = 18.0%.
  Every figure is weighable on a 0.01g scale; no drops (#8) and no
  sub-0.05g quantities (#7). Dilutions (#5) are safer to weigh but
  bury the true note proportions the judge scores first.
- **Safety (9):** per-material risk named (pink pepper irritates,
  jasmine can sensitize), supplier IFRA Cat.4 limit as the hard
  ceiling, no neat concentrate on skin, blotter-only smell checks
  during maceration, 48h inner-elbow patch test with a stop rule.
  #5/#6 are gentler still but lose on note accuracy.
- **Clarity (9):** one new, memorable mechanic — add least-volatile
  first, pink pepper last — plus D3/D7/D14 checkpoints each with a
  concrete trigger and a fixed +0.05g correction (bitter coffee →
  vanilla; soapy flowers → cedar; vanished pear/pepper → pear +
  48h rest), so a beginner knows exactly what to do and when.
  #1/#9 tie for second but give no way to rescue a batch that
  macerates off-balance.

Final entry: 990 characters / 990 bytes (margin 10 under the
1000 gate), verified by `main.py` self-check on every run.
