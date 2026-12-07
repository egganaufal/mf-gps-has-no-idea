#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

A tiny program for the make.fun bounty of the same name. It writes exactly
one line of dialogue, in the voice of a GPS unit speaking to a driver who is
completely lost, to /output/entry.txt.
"""

import os

LINE = (
    "You have reached your destination. It is a cornfield. "
    "I am as lost as you are \u2014 I just say it with more confidence."
)

# The gate allows 1 to 200 characters of UTF-8 text; keep the line inside it.
assert 1 <= len(LINE) <= 200, "entry line outside the 1-200 character gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
