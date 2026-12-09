#!/usr/bin/env python3
"""Entrypoint for the make.fun bounty "Late Again".

Writes exactly one line to /output/entry.txt.
Python 3 standard library only; no inputs, no network.
"""

import os
import sys

LINE = "Sorry I'm late — the lift stopped at every floor, politely letting my excuses out before me."
EXPECTED_CHARS = 92


def build_entry():
    """Return the single entry line."""
    return LINE


def validate(entry):
    """Refuse anything that is not exactly the one intended line."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) != EXPECTED_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, want {EXPECTED_CHARS}")
    return entry


def write_entry(entry, out_dir="/output"):
    """Write the entry and read it back to prove the bytes landed."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    with open(path, encoding="utf-8", newline="") as handle:
        if handle.read() != entry:
            raise IOError("read-back mismatch")
    return path


def main(argv=None):
    entry = validate(build_entry())
    write_entry(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
