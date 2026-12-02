#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry for @syukuran.

Writes a single pitch line (<=199 characters) to /output/entry.txt.
Deterministic: no network, no randomness, no environment input.
The line is a fixed constant, so every run produces byte-identical output.
"""

import os
import sys

ENTRY = (
    "Look, selling ice to a penguin is the oldest joke in sales \u2014 "
    "which is exactly why this cube is already sold out everywhere else. "
    "I saved you the last one."
)

MAX_CHARS = 199


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(f"entry is {len(ENTRY)} chars, must be 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
