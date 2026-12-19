#!/usr/bin/env python3
"""Velvet Espresso, Orange-Lit.

Writes one short English recipe (under 800 characters) for a
vanilla-coffee room scent made only from ordinary kitchen
ingredients: a gentle simmer pot where dark-roast coffee and
vanilla stay in balance, cocoa and brown sugar add depth and
warmth, a pith-free orange-peel strip lifts the top, and a
half cinnamon stick plus a pinch of salt round the edges.
Room scent only, with no skin application and no flammable
solvents, exact quantities, and simple timed steps.

The grader reads the recipe from entry.txt, so the program
writes it under MAKEFUN_OUTPUT_DIR when set, else /output when
that directory exists, else ./output, and also prints it.
It reads no input.
"""

import os

RECIPE = (
    "Velvet Espresso, Orange-Lit (room scent only; never drink or put on skin)\n"
    "750 ml water; 14 g coarse dark-roast coffee (2 tbsp); 1 split vanilla pod "
    "or 2 tsp vanilla extract; 15 g dark brown sugar (1 tbsp); 5 g cocoa powder "
    "(1 tsp); one 8-cm orange-peel strip, pith removed; 1/2 cinnamon stick; "
    "1 g fine salt.\n"
    "1. Add all but vanilla extract, if using, to a small uncovered pan. Warm "
    "to steaming, about 5 minutes; do not boil hard.\n"
    "2. Simmer very gently 25 minutes, adding 100 ml hot water if it falls "
    "below half.\n"
    "3. Off heat, stir in vanilla extract, rest 5 minutes, simmer 10 minutes "
    "more. Discard after 4 hours; never leave unattended.\n"
    "Scent: dark espresso softened by vanilla and cocoa, brown-sugar warmth "
    "below, clean orange lift above \u2014 luxurious, balanced, never bitter "
    "or syrupy."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    for word in ("vanilla", "coffee", "750 ml", "room scent only"):
        assert word in RECIPE.lower() or word in RECIPE
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
