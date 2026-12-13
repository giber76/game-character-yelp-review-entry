#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review — make.fun entry.

Writes one Yelp-style review, from a game character rating the player
who controls them, to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output, where the grader reads it). Stdlib only; imports nothing
local, so it runs cleanly under `python3 -P -s`.
"""

import os

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 He packs 214 wheels of cheese for every "
    "dragon fight, then feeds me raw cabbage while a dragon chews my leg "
    "\u2014 cheese is \"for later.\" Greg, I'm the entr\u00e9e."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"entry is {len(LINE)} chars, must be 1-199"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
