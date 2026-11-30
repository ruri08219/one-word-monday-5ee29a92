#!/usr/bin/env python3
"""One Word Monday -- write exactly one word to /output/entry.txt.

Stdlib only. Deterministic: always writes the same single word,
"rebooted" -- Monday as the weekly system restart after the weekend
shutdown. No trailing newline, no extra output.

A guard up front keeps the entry inside the gate (UTF-8 text, 1 to 16
characters, not only whitespace, a single word with no spaces) so a
later edit to ENTRY can never silently ship an invalid entry.
"""
import os

ENTRY = "rebooted"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 16


def validate_entry(word):
    """Return True only if word passes the competition gate."""
    if not isinstance(word, str):
        return False
    if not 1 <= len(word) <= MAX_CHARS:
        return False
    if not word.strip():
        return False
    if any(ch.isspace() for ch in word):
        return False
    return True


def main():
    if not validate_entry(ENTRY):
        raise ValueError("ENTRY fails the one-word gate: %r" % ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
