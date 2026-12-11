#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest -- entry program.

Writes exactly one funny line about a phone dying at 1% battery to
<OUTPUT_DIR>/entry.txt (default /output/entry.txt).

The line is fixed and deterministic: no randomness, no network, no
input files. It stays inside the gate (1-140 UTF-8 characters, not
only whitespace) and is a single line with no trailing newline.
"""

import os

JOKE = (
    "My phone died at 1% halfway through 'almost home', "
    "so as far as my mum knows, I'm almost home forever."
)


def main():
    # The gate counts characters, so refuse to write anything that
    # would fail it instead of silently shipping an invalid entry.
    if not (1 <= len(JOKE) <= 140) or not JOKE.strip():
        raise SystemExit("joke fails the 1-140 character gate")
    if "\n" in JOKE or "\r" in JOKE:
        raise SystemExit("joke must be exactly one line")

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
