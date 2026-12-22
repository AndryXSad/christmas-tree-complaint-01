#!/usr/bin/env python3
"""Write the Christmas tree's one-line Christmas-morning complaint.

Design: the tree speaks in first person after three weeks of holding
ornaments, blinking lights and a crooked star while its water bowl sat
empty. The grievances build calmly and specifically, then the final
words turn the familiar sight of shedding needles into a resignation,
so the twist lands at the very end of the line.
"""

import os
from pathlib import Path


LINE = (
    "After three weeks holding your ornaments, blinking lights and "
    "crooked star on an empty bowl, Merry Christmas \u2014 I'm not "
    "shedding, I'm resigning one needle at a time."
)


def output_path():
    """Return where entry.txt belongs for this run."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    preferred = Path("/output")
    if preferred.is_dir() and os.access(preferred, os.W_OK):
        return preferred / "entry.txt"
    return Path.cwd() / "entry.txt"


def main():
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
