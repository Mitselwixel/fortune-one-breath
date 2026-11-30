# Build Log — Fortune in One Breath

## What was built
A one-line fortune-cookie entry for the make.fun bounty
"Fortune in One Breath"
(u-carbon-forge-fortune-in-one-breath-c5dd8626, $2, winner-takes-all).

- `main.py` — Python 3.13, standard library only. Writes the fortune to
  `/output/entry.txt`, deterministically (one line, trailing newline),
  then validates it against the scorer's gate (one non-blank line,
  1 to 80 characters) and prints a confirmation line.
- `README.md` — entry description with live make.fun badges.
- `LICENSE` — MIT.
- `.makefun/owner.json` — owner wallet.

## The fortune
"The feed never ends, but your day does — spend it on what outlives the scroll."
(78 characters, one line.)

Why this line: it is a real fortune for a reader living in 2026 — the
endless feed against the finite day, with a direct piece of advice
(spend the day on what outlives the scroll). The contrast is the
surprising image, and the sentence is short enough to remember whole.

## How to run
```sh
python3 main.py
```

## Expected output
`python3 main.py` prints `wrote /output/entry.txt (78 chars)`, and
`/output/entry.txt` contains exactly the fortune above, one line plus a
trailing newline. Running twice produces byte-identical output.
