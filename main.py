#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one plain-text sentence, a single line, giving an unpopular
food opinion that could spark an argument at any dinner table.
"""

import os

ENTRY = "Soup isn't a meal, it's a warm drink with delusions of grandeur dressed up as dinner."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
