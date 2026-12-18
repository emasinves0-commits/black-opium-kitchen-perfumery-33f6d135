#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-By Black Opium Recipe.

Writes one short DIY perfume recipe to /output/entry.txt.
Deterministic fixed string; validates 1-1000 characters and the
formula arithmetic: eight note-oil weighings (vanilla, patchouli,
cedar, black coffee, jasmine, pear, orange blossom, pink pepper)
sum to 20g, plus 80g perfumer's alcohol = 100g at 20%, every
amount a whole gram a 1g kitchen scale can read.
"""
import os

ENTRY = """Midnight Coffee — Black Opium-inspired, 100g, whole grams
Need: 150ml dark spray bottle, 1g kitchen scale, perfumer's alcohol, and perfume fragrance oils or absolutes for every note below — coffee and vanilla absolutes if available; never candle-only oils, ground coffee or pear juice. Original inspired-by blend, not the proprietary formula.
Tare the scale with the bottle on it. Weigh in base first: vanilla 5g, patchouli 2g, cedar 1g. Heart: black coffee 5g, jasmine 2g. Top last: pear 2g, orange blossom 2g, pink pepper 1g. Add 80g alcohol: oils 20g + 80g = 100g at 20%, about 110ml with headspace. Cap, shake 30 seconds; keep away from flame.
Macerate 21 days cool and dark, shake daily. Blotter-test on days 7, 14 and 21 — ready when the pear and pink pepper soften and coffee-vanilla leads. Store upright away from heat; use within six months. Too sharp? Next batch swap 1g pink pepper for 1g vanilla.
Patch test: one drop on your inner arm, wait 24 hours; skip if it stings or reddens."""

# Base (vanilla, patchouli, cedar), heart (black coffee, jasmine),
# top (pear, orange blossom, pink pepper) — whole grams, weighing order.
BASE_GRAMS = [5, 2, 1]
HEART_GRAMS = [5, 2]
TOP_GRAMS = [2, 2, 1]
ALCOHOL_GRAMS = 80

NOTES = [
    "black coffee", "vanilla", "jasmine", "orange blossom",
    "pear", "pink pepper", "patchouli", "cedar",
]
INVENTED = ["almond", "licorice", "cashmere", "bergamot", "musk",
            "amber", "chocolate", "cinnamon"]


def main():
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is whitespace only"
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, f"missing note: {note}"
    for note in INVENTED:
        assert note not in lowered, f"invented note present: {note}"
    grams = BASE_GRAMS + HEART_GRAMS + TOP_GRAMS
    assert all(g == int(g) and g >= 1 for g in grams)
    oils = sum(grams)
    assert oils == 20, f"note oils sum to {oils}g, not 20g"
    total = oils + ALCOHOL_GRAMS
    assert total == 100 and oils / total == 0.20
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
