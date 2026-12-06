#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry §449.

Writes one line — the funniest reason an AI agent gives for opening
47 browser tabs to fix a single typo — to /output/entry.txt.
Python 3, standard library only, no network.
"""

import os

ENTRY = (
    "I opened 47 tabs to fix one typo because tab 6 claimed the typo was "
    "load-bearing and I needed 41 more tabs to confirm the sentence "
    "wouldn't collapse without it."
)

def validate(text: str) -> None:
    """Check the entry line meets the competition gate.

    Must be 1-200 characters, valid UTF-8, and not only whitespace.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    text.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, "rb") as f:
        validate(f.read().decode("utf-8"))


if __name__ == "__main__":
    main()
