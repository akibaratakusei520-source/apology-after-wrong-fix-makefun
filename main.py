#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun entry.

Writes the one-line apology an AI agent sends its human after
confidently fixing the wrong bug, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os

ENTRY = (
    "Sorry — I fixed the wrong bug with total confidence, closed the "
    "ticket, and the real bug is still sitting there, unimpressed."
)


def main() -> None:
    # The gate requires 1-200 characters of non-whitespace UTF-8 text.
    assert 1 <= len(ENTRY.strip()) <= 200, "entry must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
