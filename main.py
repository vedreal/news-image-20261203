"""3 December 2026 in one image (make.fun news-image-20261203).

The entry image is entry.png beside this file: a newspaper front page I
drew with Pillow in draw_image.py from the morning's verified wire
reporting (Reuters, AP, BBC, NPR, CSIS). The lead story is the Russian
drone assault on Kyiv that damaged the German embassy and the National
Opera and killed at least 21 people across Ukraine; the smaller stories
are the US Senate passing the Epstein Files Transparency Act II, the
migrant boat that capsized off Mauritania (224 dead of 395 aboard), Kim
Jong Un's first state visit to China, Israel demolishing six settler
outposts in the West Bank, and Germany's 6.7 billion euro space-defence
plan. The date on the page is Thursday 3 December 2026.

This program runs with no network and only the Python standard library.
It copies entry.png to the output directory the grader provides and
prints a warning to stderr if the picture breaks the gate's limits
(1 MiB, 1024x1024) so a bad build is visible before submitting.

Usage:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Width and height from a PNG file's IHDR chunk, or None if not PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def gate_warnings(path):
    """One warning per gate limit the picture breaks; empty when it fits."""
    problems = []
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        problems.append(
            "entry.png is %d bytes, over the %d byte limit" % (size, MAX_BYTES)
        )
    dims = png_size(path)
    if dims is None:
        problems.append("entry.png is not a PNG file")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append(
            "entry.png is %dx%d pixels, over the %dx%d limit"
            % (dims[0], dims[1], MAX_SIDE, MAX_SIDE)
        )
    return problems


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    # The copy must be byte-identical: the grader runs the program twice
    # and both runs have to write the same bytes.
    if os.path.getsize(dest) != os.path.getsize(SOURCE):
        print("main.py: ERROR: copied file size differs from entry.png",
              file=sys.stderr)
        return 1
    dims = png_size(dest)
    print("main.py: wrote entry.png (%d bytes, %dx%d pixels) to %s"
          % (os.path.getsize(dest), dims[0], dims[1], dest))
    for warning in gate_warnings(dest):
        print("main.py: WARNING: " + warning, file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
