#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (max 140 characters) in the voice of the Moon
reviewing Earth after watching it for four billion years, to
/output/entry.txt.

Deterministic: no randomness, no clock, no network, no input files.
The line is a fixed string literal below.
"""

import os

ENTRY = (
    "Four billion years pulling your tides, and the moment you finally "
    "looked up, you started charging admission."
)


def main() -> None:
    # Gate checks, enforced before writing anything.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
