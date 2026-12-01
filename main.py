#!/usr/bin/env python3
"""Dinner-table argument line: soup is not a meal.

Assembles the one-liner from its parts and writes it as a single line
to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to ./entry.txt when the
variable is unset). Standard library only.
"""

import os

SUBJECT = "Soup"
CLAIM = "isn't a meal, it's a warm drink with delusions of grandeur"
CLOSER = "dressed up as dinner."
SEPARATOR = " "
TERMINATOR = "\n"


def build_line():
    """Join the three parts of the argument into one sentence."""
    return SEPARATOR.join([SUBJECT, CLAIM, CLOSER])


def resolve_output_path():
    """Return the entry.txt path honouring $MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    return os.path.join(out_dir, "entry.txt")


def main():
    path = resolve_output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(build_line() + TERMINATOR)


if __name__ == "__main__":
    main()
