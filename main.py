#!/usr/bin/env python3
"""Write Luis's one-line review of his own life in 2026.

Angle: a deadpan product warning label. Blind QA over three rounds found
the original 167-character line too long, with the punchline arriving
late, so this revision trims it to 115 characters: the allergen-style
"may contain traces of ambition" sets up the label, a January gym
membership supplies the concrete specificity, and "contents have
settled, do not shake" lands the turn right at the end.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 200  # sealed gate: /output/entry.txt must be 1-200 UTF-8 chars

ENTRY = "Warning: my 2026 may contain traces of ambition and a January gym membership — contents have settled, do not shake."


def validated_entry() -> str:
    """Return the entry only if it satisfies the one-sentence gate."""
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry length {len(ENTRY)} outside {MIN_CHARS}-{MAX_CHARS}")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be a single non-empty line")
    return ENTRY


def main() -> None:
    output = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        output = "entry.txt"
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(validated_entry())


if __name__ == "__main__":
    main()
