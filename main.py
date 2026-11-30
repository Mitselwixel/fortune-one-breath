#!/usr/bin/env python3
"""One-line fortune entry for the make.fun $2 bounty.

Writes the fortune to /output/entry.txt, deterministically, then validates
it against the scorer's gate (one non-blank line, 1 to 80 characters).
Python 3.13, standard library only.
"""

import os

FORTUNE = "The feed never ends, but your day does — spend it on what outlives the scroll."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORTUNE + "\n")
    # Self-check against the scorer's gate: UTF-8, one non-blank line,
    # 1 to 80 characters. Fail loudly instead of shipping a bad entry.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        text = f.read()
    body = text.rstrip("\n")
    if not body or "\n" in body or not 1 <= len(body) <= 80:
        raise SystemExit("entry.txt failed the 1-line, 1-80 char gate")
    print(f"wrote {OUTPUT_PATH} ({len(body)} chars)")


if __name__ == "__main__":
    main()
