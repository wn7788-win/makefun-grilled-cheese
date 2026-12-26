#!/usr/bin/env python3
"""One-line recipe for the perfect grilled cheese sandwich.

Recipe choices: thick sourdough for structure and tang; a cheddar/Gruyere
blend for flavour plus melt, grated and spread edge to edge so it
liquefies evenly with no bare corners; Parmesan mayo on the outside as
the memorable trick, browning more evenly than butter into a crisp,
savoury crust; and low heat in a dry lidded skillet, timed per side, so
the centre melts before the crust scorches.
"""

import os
from pathlib import Path

ENTRY = (
    "Spread Parmesan mayo outside two thick sourdough slices, fill edge "
    "to edge with grated cheddar and Gruyère, and cook low in a dry "
    "lidded skillet 3 minutes per side until mahogany, crisp, and molten."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
