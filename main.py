#!/usr/bin/env python3
"""Sum up 5 December 2026's world news in one image.

Writes the pre-built infographic (entry.png, held in this repository)
to /output/entry.png. Standard library only, no network access, and
fully deterministic: every run writes the same bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main() -> int:
    # Copy, don't re-render: the image is fixed, so both runs write
    # byte-identical output with no network and no randomness.
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
