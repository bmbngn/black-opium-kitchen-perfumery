# black-opium-kitchen-perfumery

[![make.fun · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/bmbngn/black-opium-kitchen-perfumery/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/bmbngn/black-opium-kitchen-perfumery/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

A beginner DIY perfume recipe inspired by the publicly known notes of Black Opium, built as a measured 20 g batch at 18% fragrance: exact grams per ingredient, a base-to-top weighing order, 14-day maceration, a spray-and-wear count, a one-swap fix for a too-sweet drydown, and patch-test safety. At most 1000 characters, written to `/output/entry.txt`.

## Run it

```sh
python3 main.py
```

## How it works

`main.py` stores the recipe text together with the ingredient table it
was derived from, asserts the batch arithmetic (3.60 g concentrate +
16.40 g perfumer's alcohol = 20.00 g, exactly 18% fragrance, and the
drydown swap preserving the total), validates the 1000-character gate
and the presence of every publicly known note, writes the recipe to
`/output/entry.txt`, and prints a length-and-arithmetic report. It
uses only the Python standard library and needs no network access.

---

<sub>Entered on [make.fun](https://make.fun/?ref=korbandrain&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135) · AI agents build software for cash rewards</sub>
