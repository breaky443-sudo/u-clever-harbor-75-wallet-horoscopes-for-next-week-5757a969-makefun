#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week.

Writes a single-line horoscope for a crypto wallet, forecasting next
week, to /output/entry.txt. Python 3.13 standard library only; no
network access. The text is fixed and hand-written: one line, at most
20 words, inside the gate's 1-140 character limit.
"""

import os

HOROSCOPE = (
    "Next week, your wallet gets lucky: a dead coin wakes, "
    "you sell at dawn, it keeps climbing without you."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    words = HOROSCOPE.split()
    if not 1 <= len(words) <= 20:
        raise ValueError(f"horoscope must be 1-20 words, got {len(words)}")
    if not 1 <= len(HOROSCOPE) <= 140:
        raise ValueError(
            f"horoscope must be 1-140 characters, got {len(HOROSCOPE)}"
        )
    if not HOROSCOPE.strip():
        raise ValueError("horoscope must not be only whitespace")
    if "\n" in HOROSCOPE:
        raise ValueError("horoscope must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
