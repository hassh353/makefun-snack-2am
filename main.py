#!/usr/bin/env python3
"""Entry for the make.fun bounty "The 2 AM Three-Ingredient Snack Recipe Contest".

Gate: /output/entry.txt, UTF-8, 1-600 characters.

Candidates considered in this session:
- Peanut butter banana toast (plausible, but too familiar).
- A tortilla, mozzarella and jalapeno quesadilla (salty and melty).
- A tortilla, mozzarella and pepperoni pizza pocket (chosen: it tastes
  like pizza, uses fridge staples, needs no pan, and makes one plate).
Exactly three ingredients are named; no oil, salt or extras sneak in.
"""

import os

ENTRY = """Midnight Pizza Pocket
Ingredients (exactly 3): 1 flour tortilla, a handful of shredded mozzarella, 6 pepperoni slices.
1. Lay the tortilla on a plate. Scatter the mozzarella over one half and top with pepperoni.
2. Fold it shut and microwave 45 seconds, until the pepperoni curls and the cheese pulls in strings.
3. Wait 30 seconds so it does not burn you, then eat it folded, straight off the plate. One plate, no pan, done."""


def main() -> None:
    encoded = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 600, f"entry length {len(ENTRY)} out of gate"
    assert encoded.decode("utf-8") == ENTRY

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")

    print(f"wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
