#!/usr/bin/env python3
"""Entry for make.fun's "The One-Sentence Office Joke-Off" bounty."""
import os

ENTRY = "Our office has a 'quick sync' that has been running since 2023, so technically I'm not late to meetings anymore, I'm just still in the first one."
MAX_CHARS = 199


def main():
    assert ENTRY.strip(), "entry must not be empty"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    assert "\n" not in ENTRY, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    assert "\n" not in ENTRY.strip() and len(ENTRY) < 200
    assert "quick sync" in ENTRY
    main()
