#!/usr/bin/env python3
"""Velvet Vanilla, Espresso-Lit.

Writes one short English recipe (under 800 characters) for a
vanilla-coffee room scent made only from ordinary kitchen
ingredients. Vanilla leads: two split pods simmer first with
cocoa, a little dark brown sugar and half a cinnamon stick,
while coffee and pith-free orange peel join only for the last
ten minutes so neither turns bitter, and vanilla extract, when
used instead of pods, goes in off the heat at the end. Room
scent only, no skin application, no flammable solvents, exact
quantities and simple timed steps. Wording revised after team
peer review (vanilla-forward, late coffee and orange, extract
off-heat, no salt).

The grader reads the recipe from entry.txt, so the program
writes it under MAKEFUN_OUTPUT_DIR when set, else /output when
that directory exists, else ./output, and also prints it.
It reads no input.
"""

import os

RECIPE = (
    "Velvet Vanilla, Espresso-Lit (room scent only; never drink or put on skin)\n"
    "750 ml water; 2 vanilla pods, split and scraped, or 1 tbsp vanilla "
    "extract; 10 g coarse dark-roast coffee; 8 g dark brown sugar (2 tsp); "
    "5 g cocoa powder (1 tsp); one 8-cm orange-peel strip, pith removed; "
    "1/2 cinnamon stick.\n"
    "1. Simmer water, sugar, cocoa, cinnamon and vanilla seeds plus pods "
    "(not extract) very gently, uncovered, 15 minutes; do not boil hard.\n"
    "2. Add coffee and orange peel; simmer 10 minutes more, adding 100 ml "
    "hot water if below half.\n"
    "3. Off heat, if using extract stir it in now; rest 5 minutes. Discard "
    "after 4 hours; never leave unattended.\n"
    "Scent: vanilla bean first, soft and creamy, espresso and cocoa beneath, "
    "brown-sugar warmth and a clean orange lift \u2014 luxurious and rounded."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    assert "vanilla" in RECIPE and "coffee" in RECIPE
    assert "room scent only" in RECIPE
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
