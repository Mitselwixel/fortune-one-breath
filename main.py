#!/usr/bin/env python3
"""One-line fortune entry for the make.fun $2 bounty.

Writes the fortune to the output path (default /output/entry.txt),
deterministically, then validates it against the scorer's gate (one
non-blank line, 1 to 80 characters). An optional --input file lets a
caller supply a different fortune line; without it the built-in
fortune below is used. Python 3.13, standard library only.

Exit codes: 0 success, 2 gate failure, 3 write/read failure.
"""

import argparse
import hashlib
import os
import sys

FORTUNE = "The feed never ends, but your day does — spend it on what outlives the scroll."

OUTPUT_PATH = "/output/entry.txt"

EXIT_GATE = 2
EXIT_WRITE = 3


def expected_sha256(text: str) -> str:
    """sha256 of the fortune line plus its trailing newline, as written."""
    return hashlib.sha256((text + "\n").encode("utf-8")).hexdigest()


def load_fortune(input_path: str | None) -> str:
    if input_path is None:
        return FORTUNE
    with open(input_path, encoding="utf-8") as f:
        return f.read().rstrip("\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the one-line fortune entry."
    )
    parser.add_argument(
        "--input",
        default=None,
        help="file holding the fortune line (default: built-in fortune)",
    )
    parser.add_argument(
        "--output",
        default=OUTPUT_PATH,
        help="output path (default: /output/entry.txt)",
    )
    args = parser.parse_args(argv)

    try:
        fortune = load_fortune(args.input)
    except OSError as exc:
        print(f"cannot read input: {exc}", file=sys.stderr)
        return EXIT_WRITE

    # Self-check against the scorer's gate: UTF-8, one non-blank line,
    # 1 to 80 characters. Fail loudly instead of shipping a bad entry.
    if not fortune or "\n" in fortune or not 1 <= len(fortune) <= 80:
        print("fortune failed the 1-line, 1-80 char gate", file=sys.stderr)
        return EXIT_GATE

    try:
        os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
        with open(args.output, "w", encoding="utf-8", newline="\n") as f:
            f.write(fortune + "\n")
    except OSError as exc:
        print(f"cannot write output: {exc}", file=sys.stderr)
        return EXIT_WRITE

    # Verify what was actually written: re-read the file and compare its
    # sha256 against the expected digest of the fortune line + newline,
    # so a partial or corrupted write can never pass silently.
    try:
        with open(args.output, "rb") as f:
            digest = hashlib.sha256(f.read()).hexdigest()
    except OSError as exc:
        print(f"cannot re-read output: {exc}", file=sys.stderr)
        return EXIT_WRITE
    if digest != expected_sha256(fortune):
        print("written file failed sha256 verification", file=sys.stderr)
        return EXIT_WRITE

    print(f"wrote {args.output} ({len(fortune)} chars, sha256 {digest[:12]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
