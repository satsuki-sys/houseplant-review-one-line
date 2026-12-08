#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun bounty entry.

Writes the one-line performance review the houseplant would give its
caretaker to /output/entry.txt.
Self-contained: no network, no secrets, no files outside this repo.
"""

import os

ENTRY = (
    "My human moved me six times chasing the sun and calls it "
    "'finding my light.' I call it eviction with extra steps."
)

# The gate requires 1-199 characters of UTF-8 text, not only whitespace.
assert 1 <= len(ENTRY) <= 199 and ENTRY.strip(), "entry out of gate bounds"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
