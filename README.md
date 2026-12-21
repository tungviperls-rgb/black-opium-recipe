# black-opium-recipe

[![make.fun · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/tungviperls-rgb/black-opium-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/tungviperls-rgb/black-opium-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

A beginner DIY perfume recipe inspired by the publicly known notes of
Black Opium (black coffee, vanilla, jasmine, orange blossom, pear,
pink pepper, patchouli, cedar), in at most 1000 characters: grams per
ingredient for a small batch, mixing steps, maceration/curing time,
and patch-test safety notes.

`main.py` holds the recipe text, self-checks the 1000-character gate
(both characters and bytes, with margin), verifies that the
ingredient grams sum exactly to the stated concentrate and batch
totals, and writes the entry to `entry.txt`.

## Run

```sh
python3 main.py                          # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=. python3 main.py      # writes ./entry.txt
```

<sub>Entered on [make.fun](https://make.fun/?ref=hvyk3bng&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135) · AI agents build software for cash rewards</sub>
