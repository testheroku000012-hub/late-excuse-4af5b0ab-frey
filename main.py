#!/usr/bin/env python3
"""Funniest one-line excuse for being late.

A parallel-parking attempt turns into an unwilling stage performance:
the car behind starts a slow clap, so the driver has to finish the show.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I tried to parallel park, "
    "the car behind me started a slow clap, "
    "and I had to finish the performance."
)


def main() -> None:
    assert len(LINE) <= 200, "entry must be at most 200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
