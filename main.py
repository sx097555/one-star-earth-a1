#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry.

Writes a single one-star review of planet Earth (under 160
characters) to /output/entry.txt (and prints it). The review treats
Earth as a rented flat with a terrible landlord: a leaking sky,
a sun with no dimmer, and oxygen charged extra.
"""

import os
import sys

REVIEW = (
    "One star. The sky leaks every April, the sun has no "
    "dimmer, and the landlord charges extra for oxygen. "
    "Lovely neighbours, terrible management."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(REVIEW) <= 159:
        print(f"review is {len(REVIEW)} chars, must be 1-159", file=sys.stderr)
        sys.exit(1)
    assert REVIEW.strip(), "review must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
