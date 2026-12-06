#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes a single original tagline for Nightshift to /output/entry.txt.
"""

import os

TAGLINE = "Nightshift measures every x402 payment on-chain \u2014 and corrects the record when it's wrong."

# Why this line: it names Nightshift and what it measures (the real x402
# agent-payments economy, on-chain), makes a concrete claim (measures every
# payment), and carries the honesty angle (corrects the record when wrong)
# in a phrase a developer could repeat.
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The contest requires a single line of under fifteen words.
    words = TAGLINE.split()
    assert 1 <= len(words) < 15, f"tagline must be under 15 words, got {len(words)}"
    assert 1 <= len(TAGLINE) <= 100, "tagline must be 1 to 100 characters"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
