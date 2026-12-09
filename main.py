#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes exactly one believable-but-absurd excuse line to
/output/entry.txt — no trailing newline, UTF-8, stdlib only.
The lift, after all, was only being polite.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late — the lift stopped at every floor, "
    "politely letting my excuses out before me."
)
EXPECTED_LENGTH = 92
MAX_LENGTH = 140
DESTINATION = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Reject anything that is not one clean, correctly sized line."""
    if not text:
        raise ValueError("excuse must not be empty")
    if text != text.strip():
        raise ValueError("excuse must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must fit on a single line")
    if "—" not in text:
        raise ValueError("excuse must keep its em dash")
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            f"excuse must be exactly {EXPECTED_LENGTH} characters, "
            f"got {len(text)}"
        )
    if len(text) >= MAX_LENGTH:
        raise ValueError(f"excuse must stay under {MAX_LENGTH} characters")


def main() -> None:
    validate(EXCUSE)

    DESTINATION.parent.mkdir(parents=True, exist_ok=True)

    # Write via a sibling temp file, then swap it into place so a
    # half-written entry can never be read back.
    staging = DESTINATION.with_name(DESTINATION.name + ".tmp")
    with staging.open("w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    staging.replace(DESTINATION)

    with DESTINATION.open("r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != EXCUSE:
        raise RuntimeError("entry.txt does not match the intended excuse")
    validate(written)


if __name__ == "__main__":
    main()
