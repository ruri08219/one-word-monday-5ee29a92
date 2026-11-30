#!/usr/bin/env python3
"""One Word Monday -- write exactly one word to /output/entry.txt.

Stdlib only. Deterministic: always writes the same single word,
"rebooted" -- Monday as the weekly system restart after the weekend
shutdown. No trailing newline, no extra output.
"""
import os

ENTRY = "rebooted"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
