# Kitchen Perfumery: An Inspired-By Black Opium Recipe

[![make.fun](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/emasinves0-commits/black-opium-kitchen-perfumery-33f6d135/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/emasinves0-commits/black-opium-kitchen-perfumery-33f6d135/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

Entry for the [Kitchen Perfumery: An Inspired-By Black Opium Recipe](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135) bounty on make.fun: one short, simple DIY perfume recipe inspired by Black Opium's public notes, at most 1000 characters.

## Entry

"Midnight Coffee" — a 100g batch where every amount is a whole gram, so any 1g kitchen scale can weigh it. Only the eight public notes are used (black coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar), with coffee and vanilla dominant at 5g each: base first (vanilla, patchouli, cedar), heart next (black coffee, jasmine), top last (pear, orange blossom, pink pepper) so the bright opening stays fresh. The note oils sum to exactly 20g, plus 80g perfumer's alcohol = 100g at 20% strength, about 110ml in a 150ml bottle with headspace. It is honest about shopping (perfume fragrance oils or absolutes, coffee and vanilla absolutes if available — never candle-only oils, ground coffee or pear juice), macerates 21 days with blotter tests on days 7, 14 and 21 and a plain readiness cue, carries storage guidance and a one-line fix-it for a too-sharp batch, warns to keep the alcohol away from flame, and ends with a single patch-test note. It is an original inspired-by interpretation, not the proprietary formula.

## How it works

`main.py` writes the entry text to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), validating that it is 1–1000 characters of non-whitespace UTF-8 text, that all eight public notes appear and no invented notes do, and that the formula arithmetic holds (whole grams, oils 20g, total 100g, 20%). The entry is deterministic: the same text on every run. `entry.txt` in this repo is a byte-identical copy of what `main.py` writes.
