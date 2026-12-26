#!/usr/bin/env python3
"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Writes the entry picture (1024x1024) to the output directory:
MAKEFUN_OUTPUT_DIR when set, otherwise /output. The picture is a
wordless western standoff on a living-room rug: a round robot vacuum
in a cowboy hat, side brush poised like a gunslinger's hand, facing
one lone striped sock in a bandana that refuses to budge, with a
dust bunny rolling between them like a tumbleweed.
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "picture.jpg")
MAX_BYTES = 1024 * 1024
EXPECTED = (1024, 1024)


def jpeg_size(data):
    """Return (width, height) from the JPEG start-of-frame segment."""
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            break
        marker = data[pos + 1]
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + length
    raise SystemExit("no JPEG frame header found")


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    with open(PICTURE, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise SystemExit("picture exceeds the 1 MiB gate")
    if not data.startswith(b"\xff\xd8"):
        raise SystemExit("picture is not a JPEG")
    if jpeg_size(data) != EXPECTED:
        raise SystemExit(f"picture is {jpeg_size(data)}, gate wants {EXPECTED}")
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    dest = os.path.join(out, "entry.png")
    with open(dest, "wb") as fh:
        fh.write(data)
    print(f"wrote {dest} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
