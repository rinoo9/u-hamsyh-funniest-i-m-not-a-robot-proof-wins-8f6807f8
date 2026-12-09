#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes one sentence — proof its writer is a human, not a robot —
to /output/entry.txt. Pure standard library, deterministic, no I/O
besides the single output file.
"""

import os

ENTRY = "Robots don't cry over burnt instant noodles at 2 AM and then eat them anyway \u2014 I did, twice."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate guard: the entry must stay one sentence, 1-250 chars, at most 25 words.
    assert 1 <= len(ENTRY) <= 250 and len(ENTRY.split()) <= 25
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
