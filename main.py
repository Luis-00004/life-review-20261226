#!/usr/bin/env python3
"""Write Luis's one-line review of his own life in 2026.

Angle: a deadpan product warning label. The allergen-style "may contain
traces of ambition" sets up the label, concrete bills and a broken gym
resolution supply the specificity, and "contents have settled" lands the
turn in the final clause.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 200  # sealed gate: /output/entry.txt must be 1-200 UTF-8 chars

ENTRY = "Warning label for my 2026: may contain traces of ambition, three unpaid subscriptions, and a gym membership last seen in January — do not shake, contents have settled."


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
