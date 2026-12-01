#!/usr/bin/env python3
"""Fortune in One Breath — writes one fortune-cookie line to /output/entry.txt.

Deterministic, standard library only. The fortune is a single sentence of
advice for a person living in 2026: the future is built one choice at a
time, so the kind choice is the one worth making now.

Run with: python3 main.py
"""

from __future__ import annotations

import os
import sys

ENTRY = "The future arrives one choice at a time, so make this one kind."
OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 80
SENTENCE_ENDINGS = (".", "!", "?")


def validate(line: str) -> None:
    """Self-check the fortune line before writing it out.

    Rules: one line, UTF-8, 1-80 characters, not whitespace-only, no
    leading or trailing whitespace, and it must end with sentence-ending
    punctuation so it reads as a complete fortune-cookie sentence.
    """
    if not line:
        raise ValueError("entry is empty")
    if line.strip() == "":
        raise ValueError("entry is whitespace-only")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not (MIN_LENGTH <= len(line) <= MAX_LENGTH):
        raise ValueError(
            f"entry length {len(line)} outside {MIN_LENGTH}-{MAX_LENGTH}"
        )
    if not line.endswith(SENTENCE_ENDINGS):
        raise ValueError("entry must end with sentence-ending punctuation")
    line.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main() -> int:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        raise ValueError("round-trip check failed: file content differs")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
