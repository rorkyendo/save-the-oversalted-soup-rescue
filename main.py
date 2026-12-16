#!/usr/bin/env python3
"""Save the Oversalted Soup — make.fun entry.

Writes one rescue plan (at most 120 words, inside the 1-780 character
gate) to /output/entry.txt. The plan dilutes rather than relying on
the potato myth: swap a third of the pot for unsalted liquid and bulk,
balance with acid and fat, serve over plain starch, and freeze the
removed soup as seasoning so nothing is wasted. The output directory
can be overridden with MAKEFUN_OUTPUT_DIR for local testing.
"""

import os

PLAN = """1. Ladle out one-third of the soup (about 4 cups from a 12-cup pot) into a jar; freeze it later as salty seasoning for a future unsalted soup.
2. Replace it with 4 cups water or unsalted stock, plus 2 cups no-salt-added beans (rinsed) or frozen vegetables. Simmer 8 minutes.
3. Stir in 1 tablespoon olive oil, 1 teaspoon lemon juice or vinegar, and chopped herbs. Taste; if still salty, swap out 2 more cups for water and simmer 3 minutes.
4. Serve over plain rice, pasta, or bread, with no salty toppings.
Why it works: dilution and unsalted bulk lower the salt in every spoonful, while acid, fat, and starch soften how salty it tastes."""


def main() -> None:
    assert 1 <= len(PLAN) <= 780, "outside the 1-780 character gate"
    assert len(PLAN.split()) <= 120, "over the 120-word limit"
    assert PLAN.startswith("1."), "numbered steps"
    assert "Why it works:" in PLAN, "needs the why line"
    assert "http" not in PLAN and "www." not in PLAN, "no links"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PLAN + "\n")


if __name__ == "__main__":
    main()
