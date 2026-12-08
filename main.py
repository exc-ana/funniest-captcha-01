#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single one-liner, spoken by a CAPTCHA challenge to the human
trying to prove they are not a robot, to /output/entry.txt.

Deterministic: the same line on every run, no randomness, no network,
no input read.
"""

import os

LINE = (
    "Select every image containing a bus. "
    "We'll know you're human by how long you stare "
    "at the one that's clearly a van."
)

# Bounty gate: the one-liner must be 1-200 UTF-8 characters, not blank.
MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError("one-liner must be 1-200 non-blank characters")
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
