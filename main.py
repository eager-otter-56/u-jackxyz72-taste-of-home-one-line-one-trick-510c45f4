#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — Dad Claimed He Burnt It.

Writes the single home recipe line to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

ENTRY = (
    "For cast-iron mac and cheese, stir in a spoonful of sharp mustard "
    "and let the cheddar broil until charred; Dad claimed he burnt it, "
    "but we always fought over the salty, bubbling crust."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    # Pin permissions so the grader can read entry.txt regardless of umask.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
