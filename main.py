"""One Pound, One Perfect Banana Cake.

Writes one classic banana cake recipe (one pound of each ingredient,
amounts in pounds and grams) to /output/entry.txt for the make.fun
bounty u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.
Deterministic: the same text is written on every run.
"""

import os

ENTRY = """The only banana cake recipe you need. One pound of each — nothing to weigh twice.

1 lb (454 g) flour, 1 lb (454 g) butter, 1 lb (454 g) sugar, 1 lb (454 g) eggs (9 large), 1 lb (454 g) very ripe bananas, mashed, plus 2 tsp baking powder, 1 tsp vanilla.

1. Heat oven to 175°C (350°F); grease a 23×13 cm (9×5 in) loaf tin.
2. Beat butter, sugar and vanilla until cloud-pale, 4 minutes.
3. Add eggs one by one, then bananas.
4. Fold in flour and baking powder until just mixed.
5. Bake 60-70 minutes until golden and a skewer comes out with a few moist crumbs. Rest 10 minutes in the tin.

Variations: (a) brown the butter first for a nutty, caramel depth; (b) swirl in salted caramel and toasted pecans before baking.

Tips: Fold, never beat, the flour in — beating builds gluten and dries the crumb. Bake on the middle rack with the tin centred so it rises level, not lopsided. Ripen bananas in a paper bag with an apple until skins are black — the darker the peel, the stronger the flavour."""

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
