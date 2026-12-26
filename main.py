#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse

Enough charge for one thing; you spent it filming lunch in 4K.
"""
import os

TEXT = 'At 12% I had enough for one thing, and you spent it filming your lunch in 4K. I chose dignity.'
assert len(TEXT) + 1 <= 140


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-26 afternoon: re-ran locally, output verified.
