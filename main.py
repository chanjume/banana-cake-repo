#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe (1-1000 chars) to
/output/entry.txt: one pound each of flour, butter, sugar, eggs and
very ripe bananas, every amount repeated in grams, mixing + baking
steps with times and temperatures, two variations, three fail-proof
tips (moist crumb, even rise, banana flavour).
"""
import os

ENTRY = """ONE POUND, ONE PERFECT BANANA CAKE
1 lb (454 g) each: plain flour, soft butter, caster sugar, shelled eggs (about 9), very ripe bananas (about 4, skins black). Heat oven to 180C (160C fan). Butter a 23 cm round tin, line the base.
1. Cream butter and sugar 4 minutes until pale and fluffy. 2. Beat in eggs one at a time, then mash in bananas with 1 tsp vanilla. 3. Fold in flour, 2 tsp baking powder, a pinch of salt - 12 strokes, no more. 4. Bake 55-60 minutes until a skewer comes out with moist crumbs, not wet batter. Cool 15 minutes in the tin, then a rack.
Tender buttery crumb, a top that crackles with sugar, banana filling the house.
Variations: (a) Brown-butter walnut - brown butter 5 minutes, add 100 g toasted walnuts. (b) Chocolate swirl - 80 g dark chocolate chips folded through half the batter.
Tips: 1. Moist crumb - weigh bananas; under 450 g dries the cake. 2. Even rise - oven shut for the first 30 minutes. 3. Banana flavour - skins must be black; pale bananas taste of nothing."""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
