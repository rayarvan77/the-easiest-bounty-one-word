#!/usr/bin/env python3
"""The Easiest Bounty in the World — make.fun entry.

Writes exactly one word to /output/entry.txt. Deterministic:
no randomness, no network, no clock.

The word: apricity — the warmth of the sun on a cold winter's day.
It lands in one breath: beautiful, strange, and instantly felt, yet
rare enough that almost nobody reaches for it first. It needs no
explanation to hit, and it stands alone.
"""

ENTRY = "apricity"


def main() -> None:
    import os

    # Self-check against the published gate: 1 to 280 chars, exactly one word.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    assert len(ENTRY.split()) == 1, "entry must be exactly one word"
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local development fallback: the grading sandbox provides /output.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
