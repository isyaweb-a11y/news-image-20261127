#!/usr/bin/env python3
"""news-image-20261127 entrypoint (Python 3.13, standard library only).

The image was rendered at build time (see draw.py) and committed as
entry.png beside this file. The grader runs this program in a bare
container with no network and no third-party libraries, so all it does
is check the PNG and copy it to the output directory. Copying bytes is
deterministic: two runs write identical files.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def check_png(path):
    """Return (width, height) if path is a whole, in-limits PNG, else fail."""
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        sys.exit(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    if not data.startswith(PNG_MAGIC):
        sys.exit("entry.png does not start with the PNG magic bytes")
    if len(data) < 33 or data[12:16] != b"IHDR":
        sys.exit("entry.png has no IHDR chunk where a PNG must have one")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        sys.exit(f"entry.png is {width}x{height}, over the 1024x1024 limit")
    # A PNG ends with a 12-byte IEND chunk: 4-byte length (0), "IEND", CRC.
    if data[-8:-4] != b"IEND" or struct.unpack(">I", data[-12:-8])[0] != 0:
        sys.exit("entry.png has no valid IEND chunk: not a whole PNG")
    return width, height


def main():
    if not os.path.isfile(SRC):
        sys.exit("entry.png is missing from the repository")
    width, height = check_png(SRC)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    print(f"wrote {dest} ({width}x{height})")


if __name__ == "__main__":
    main()
