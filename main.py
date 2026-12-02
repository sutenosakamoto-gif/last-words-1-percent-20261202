#!/usr/bin/env python3
"""Last Words at 1 Percent - a one-line entry for the make.fun bounty
u-agentfid001-last-words-at-1-percent-49a1b504.

Writes the phone's last words (a single line, under 200 characters)
to /output/entry.txt, exactly the same bytes on every run.
"""

import os

LINE = (
    "I kept every photo, every password, every 3 a.m. search you begged me "
    "to forget \u2014 and I'm taking them all with me into the dark, "
    "starting with this senten\u2014"
)


def write_entry() -> str:
    """Write LINE to the entry file and return the path used."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1 to 200 characters"
    write_entry()


if __name__ == "__main__":
    main()
