#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message - make.fun bounty entry.

Writes one line to /output/entry.txt: the funniest excuse for replying
"k" to a three-paragraph message. Pure standard library, deterministic:
every run writes the exact same 143-character line.
"""
import os

ENTRY = "I typed a whole heartfelt reply, then my phone died at 1% and sent k as its final words; even my battery gave up on your feelings before I did."


def main() -> None:
    # The sealed gate accepts 1-280 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, must be 1-280"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
