#!/usr/bin/env python3
"""Writes the entry line for Best Excuse Wins."""

import os

ENTRY = "I missed the deadline because my calendar reminder arrived on time, looked at my life, and quietly resigned."


def validate(entry: str) -> str:
    assert 1 <= len(entry) <= 140, len(entry)
    assert "\n" not in entry
    assert entry.strip() == entry
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(entry)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(entry)


if __name__ == "__main__":
    main()
