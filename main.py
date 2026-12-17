#!/usr/bin/env python3
"""Write one short, polite, funny apology note to entry.txt.

The note is left after accidentally deleting the production database:
warm and gracious, fully owning the mistake, with the comedy coming
from the gap between the catastrophic blunder and the small polite note.
Stdlib only.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "My sincerest apologies \u2014 with great confidence and terrible aim, "
    "I deleted production while 'just checking one row.' Backups are safe, "
    "tea is made, and I will quietly water everyone's desk plants during "
    "the restore."
)


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must be non-empty")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > 280:
        raise ValueError("entry must be at most 280 characters")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_dir / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
