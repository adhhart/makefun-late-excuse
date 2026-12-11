#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes one line (<=120 chars): the funniest excuse for being late.
"""
from pathlib import Path

ENTRY = "The elevator stopped on every floor out of respect for people who weren't there."

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
