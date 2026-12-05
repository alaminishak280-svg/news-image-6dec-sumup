#!/usr/bin/env python3
"""Entry point for the make.fun news-image bounty.

Validates the pre-rendered front page (entry.png) and copies it to the
output path the harness reads. Standard library only; no network access;
deterministic: the same input bytes always produce the same output bytes.

The image itself is produced by tools/render_news.py at build time and
ships in this repository as entry.png; this program only validates and
copies it, so the run is fully offline and reproducible.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def parse_png(data):
    """Check PNG structure; return (width, height). Raises ValueError."""
    if len(data) < 8 or data[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file (bad magic)")
    if len(data) > MAX_BYTES:
        raise ValueError("file exceeds 1 MiB: %d bytes" % len(data))
    if len(data) < 33:
        raise ValueError("file too short for a PNG header")
    # First chunk must be IHDR: length 13, type IHDR, width, height.
    ihdr_len = struct.unpack(">I", data[8:12])[0]
    ihdr_type = data[12:16]
    if ihdr_type != b"IHDR" or ihdr_len != 13:
        raise ValueError("first chunk is not a 13-byte IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "image must be 1024x1024, got %dx%d" % (width, height))
    bit_depth = data[24]
    color_type = data[25]
    if bit_depth != 8 or color_type != 2:
        raise ValueError(
            "expected 8-bit RGB PNG, got bit depth %d color type %d"
            % (bit_depth, color_type))
    # Last 12 bytes must be the IEND chunk: length 0, type IEND, CRC.
    if len(data) < 12 or data[-12:-8] != b"\x00\x00\x00\x00" \
            or data[-8:-4] != b"IEND":
        raise ValueError("missing IEND chunk at end of file")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as fh:
        data = fh.read()
    width, height = parse_png(data)
    print("validated entry.png: %dx%d, %d bytes" % (width, height, len(data)))

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "wb") as fh:
        fh.write(data)

    with open(dst, "rb") as fh:
        copied = fh.read()
    if len(copied) != len(data):
        raise ValueError("copied file size mismatch: %d vs %d"
                         % (len(copied), len(data)))
    if copied != data:
        raise ValueError("copied file bytes differ from entry.png")
    parse_png(copied)
    print("wrote %s (%d bytes, verified)" % (dst, len(copied)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
