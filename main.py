#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to /output/entry.txt.
The joke turns the request around: asked to be more human, the AI picks
up the three most recognisably human habits — leaving messages on read,
blaming the Wi-Fi, and the empty "we should hang out sometime".
The line is at most 280 characters, plain UTF-8 text, one line, no trailing
newline, as the competition gate requires.
"""

import os

ENTRY = (
    "I asked my AI to act more human, so now it leaves me on read, "
    "blames the Wi-Fi, and says we should definitely hang out sometime."
)


def main() -> None:
    # The gate accepts 1 to 280 characters of non-whitespace text.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
