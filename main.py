#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one single sentence (at most 25 words) proving the writer is
a human, not an AI agent passing a test, to /output/entry.txt.
"""

import os


LINE = (
    "No robot has ever burned its tongue on pizza, blamed the pizza, "
    "and eaten the next slice exactly the same way."
)


def main() -> None:
    words = LINE.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"word count {len(words)} outside 1-25")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if not 1 <= len(LINE) <= 250:
        raise ValueError("gate: entry must be 1-250 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
