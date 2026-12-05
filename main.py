#!/usr/bin/env python3
"""News-image entry: copy the poster shipped in this repository to the
output directory. The poster sums up the world news of Friday 4 December
2026 (Bitcoin crash, AI releases, post-quantum warnings).

Standard library only. The output directory is MAKEFUN_OUTPUT_DIR, or
/output in the grader. Prints the gate's picture limits to stderr when
entry.png is past them, so a local run shows it before submission.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Width and height from a PNG's IHDR, or None when it is not a PNG."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(src)
    dims = png_size(src)
    problems = []
    if size > MAX_BYTES:
        problems.append(
            f"picture cap: entry.png is {size:,} bytes (max {MAX_BYTES:,})")
    if dims is None:
        problems.append("picture: entry.png is not a PNG")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append(
            f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels "
            f"(max {MAX_SIDE}x{MAX_SIDE})")
    if problems:
        print(f"main.py: copied entry.png ({size:,} bytes), but the gate "
              "refuses it:", file=sys.stderr)
        for problem in problems:
            print(f"  {problem}", file=sys.stderr)
    else:
        print(f"main.py: copied entry.png "
              f"({size:,} bytes, {dims[0]}x{dims[1]} pixels)")


if __name__ == "__main__":
    main()
