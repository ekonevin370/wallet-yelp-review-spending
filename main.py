#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes a single-line, at most 199-character Yelp-style review from a
tired wallet rating its owner, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
from pathlib import Path

ENTRY = (
    "★★☆☆☆ Sat on all day, fed lint and expired coupons, then dragged out "
    "at 1:47am for 'limited' LED toilet lights and a gym subscription he "
    "last used in March. Would not be owned again."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry must be 1-199 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip() and "★" in ENTRY, "entry needs clean star-rating energy"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
