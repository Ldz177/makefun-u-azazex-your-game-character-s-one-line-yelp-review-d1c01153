#!/usr/bin/env python3
"""One-line Yelp review, written by the character about the player."""

import os

LINE = (
    '★☆☆☆☆ He hoards 312 healing potions, uses none, and watched me die '
    'at 4 HP "for later" — sir, later was my funeral. '
    'Would not die here again.'
)


def main() -> None:
    # Spec guardrails: exactly one line, at most 199 characters.
    assert "\n" not in LINE and len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
