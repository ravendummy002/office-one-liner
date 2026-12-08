#!/usr/bin/env python3
"""The Office One-Liner Open — one original joke about office life.

Writes a single line of UTF-8 text to /output/entry.txt. No network,
no extra files, no input read: the joke is fixed text, written by hand.
"""

import os

JOKE = (
    "Mark replied \"noted\" to my three-page email, which I have learned "
    "is corporate for \"I read the first sentence, had a feeling about "
    "it, and chose to simply never think about it again.\""
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
