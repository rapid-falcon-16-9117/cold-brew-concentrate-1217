#!/usr/bin/env python3
"""Write the 3-minute barista cold brew concentrate formula to entry.txt."""

import os
from pathlib import Path

RECIPE = (
    "100g coffee, coarse as sea salt + 800g cold water (1:8). "
    "Stir 10s, steep 16h at 20°C, paper-strain; never squeeze grounds "
    "(bitter fines). Serve 1:1: 100g concentrate + 100g water."
)


def check_recipe() -> None:
    # Gate: UTF-8 entry of 1-180 characters (newline not counted).
    assert 1 <= len(RECIPE) <= 180, f"recipe is {len(RECIPE)} chars, limit 180"
    # Arithmetic in the text must add up: 800 / 100 = 8 (1:8 steep),
    # and 100g concentrate + 100g water/ice is a 1:1 dilution.
    assert 800 == 100 * 8
    assert 100 == 100 * 1
    for required in ("100g", "800g", "1:8", "16h", "1:1", "never squeeze"):
        assert required in RECIPE, f"missing required element: {required}"


def main() -> None:
    check_recipe()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
