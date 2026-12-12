#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (max 140 characters) in the voice of the Moon
reviewing Earth after watching it for four billion years, to
/output/entry.txt.

Deterministic: no randomness, no clock, no network, no input files.
The line is a fixed string literal below.
"""

import os

MAX_CHARS = 140  # competition gate: the review must fit in one line

ENTRY = (
    "Four billion years pulling your tides, and the moment you finally "
    "looked up, you started charging admission."
)


def validate(entry: str) -> None:
    """Enforce the competition gates before anything is written."""
    assert isinstance(entry, str)
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry == entry.strip(), "entry must not carry edge whitespace"


def main() -> None:
    validate(ENTRY)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
