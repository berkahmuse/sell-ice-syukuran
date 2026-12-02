#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry for @syukuran.

A one-line sales pitch (at most 199 characters) that sells ice to a
penguin. The program writes the fixed pitch line to /output/entry.txt.

Deterministic by design: no network, no randomness, no environment
input, no clock — the line is a constant, so every run produces
byte-identical output.
"""

import os
import sys

ENTRY = "Look, selling ice to a penguin is the oldest joke in sales \u2014 which is exactly why this cube is already sold out everywhere else. I saved you the last one."

MAX_CHARS = 199


def validate_entry(entry: str) -> None:
    """Enforce the competition gate: one non-blank line, 1-199 chars.

    The gate is checked here as well as by the scorer, so a bad line
    fails fast locally instead of only on the server.
    """
    if not (1 <= len(entry) <= MAX_CHARS):
        raise ValueError(f"entry is {len(entry)} chars, must be 1..{MAX_CHARS}")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry is only whitespace")


def main() -> int:
    try:
        validate_entry(ENTRY)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    # The grader mounts /output; locally OUTPUT_DIR can point elsewhere.
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {entry_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
