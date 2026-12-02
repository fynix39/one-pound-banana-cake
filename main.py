"""One Pound, One Perfect Banana Cake.

Writes one classic banana cake recipe (one pound of each ingredient,
amounts in pounds and grams) to /output/entry.txt for the make.fun
bounty u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.
Deterministic: the same text is written on every run.
"""

import os

ENTRY = """One Pound Banana Cake — moist, tall, deeply banana.

1 lb (454 g) plain flour, 1 lb (454 g) soft butter, 1 lb (454 g) sugar, 1 lb (454 g) eggs (9 large), 1 lb (454 g) very ripe bananas, mashed, plus 1 tsp baking powder and a pinch of salt.

1. Heat oven to 175°C (350°F). Butter and line a 23×13 cm (9×5 in) loaf tin.
2. Beat butter and sugar until pale and fluffy, about 4 minutes.
3. Add eggs one at a time, then the banana.
4. Fold in flour, baking powder and salt until just combined.
5. Bake 60-70 minutes until a skewer comes out clean and the top springs back.

Variations: (a) fold in dark chocolate chips and walnuts; (b) dust cinnamon sugar on top before baking for a crisp crust.

Tips: Don't overmix — it makes a tough, dry crumb; stop when the flour just disappears. Use room-temperature eggs and butter so it rises evenly, not sunk in the middle. Use nearly black bananas — underripe fruit bakes bland; spotted ones taste intensely of banana."""

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
