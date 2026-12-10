#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line — the Moon's review of Earth after four billion
years of watching — to /output/entry.txt.

The line is baked into the program: no network, no input files, no
arguments. The harness runs `python3 main.py` and reads /output/entry.txt.
The joke lands because the Moon never missed a shift — and got souvenirs in return.
"""

import os

ENTRY = (
    "Four billion years pulling your tides, and your thank-you was a flag, "
    "a footprint, and two golf balls."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
