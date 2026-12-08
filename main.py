#!/usr/bin/env python3
"""The Office One-Liner Open — R2 entry.

Writes a single office-life one-liner to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness.
"""

import os

LINE = "I put two hours of 'focus time' on my calendar, and my manager dropped a 'quick sync' right on top of it \u2014 forty-five minutes of him asking why I never have time to focus."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
