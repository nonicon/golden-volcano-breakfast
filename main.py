#!/usr/bin/env python3
"""The Golden Volcano -- one egg, one legendary breakfast.

Entry program for the make.fun competition
"One Egg, One Legendary Breakfast"
(u-mfnakmal-one-egg-one-legendary-breakfast-92906f22).

The program writes one image to /output/entry.png: a photograph of the
finished dish -- a single sunny-side-up egg crowning a crispy golden
potato rosti nest, its yolk cascading over caramelised onions, bacon
shards and chilli oil, with sourdough soldiers and black coffee.

The photograph is rendered ahead of time and bundled with this repository as
assets/entry.jpg. Relying only on the Python standard library, this program
copies those bytes into the output directory and checks, using its own JPEG
parser, that the file is a complete JPEG, no larger than 1 MiB and no bigger
than 1024 by 1024 pixels -- the limit the competition's scorer enforces.

It reads the output directory from MAKEFUN_OUTPUT_DIR (set to /output
by the grader) and falls back to /output. It never removes the output
directory itself (on the grader /output is a mount point) and it makes
no network requests.

Usage (as the grader runs it):
    python3 -P -s main.py
"""

import os
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024

ASSET_NAME = "entry.jpg"
OUTPUT_NAME = "entry.png"


def parse_jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Return (width, height) of a JPEG, parsed from its SOF marker.

    Raises ValueError if the data is not a well-formed JPEG or no
    start-of-frame marker is found.
    """
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: missing SOI marker (FFD8)")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("not a whole JPEG: missing EOI marker (FFD9)")

    pos = 2
    while pos + 1 < len(data):
        if data[pos] != 0xFF:
            raise ValueError(f"corrupt JPEG marker at offset {pos}")
        marker = data[pos + 1]
        # Standalone markers carry no length field.
        if marker in (0x01, 0xD0, 0xD1, 0xD2, 0xD3, 0xD4, 0xD5, 0xD6,
                      0xD7, 0xD8, 0xD9):
            pos += 2
            continue
        if pos + 4 > len(data):
            raise ValueError("truncated JPEG segment header")
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if length < 2 or pos + 2 + length > len(data):
            raise ValueError("truncated JPEG segment")
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0, SOF1, SOF2
            if length < 7:
                raise ValueError("truncated JPEG frame header")
            height = struct.unpack(">H", data[pos + 5:pos + 7])[0]
            width = struct.unpack(">H", data[pos + 7:pos + 9])[0]
            return width, height
        pos += 2 + length
    raise ValueError("no JPEG start-of-frame marker found")


def verify_image(data: bytes) -> tuple[int, int]:
    """Check the gate: whole JPEG, size and dimension caps."""
    if len(data) > MAX_BYTES:
        raise ValueError(
            f"image is {len(data)} bytes, over the {MAX_BYTES} byte cap")
    width, height = parse_jpeg_dimensions(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(
            f"image is {width}x{height}, over the "
            f"{MAX_DIMENSION}x{MAX_DIMENSION} cap")
    if width < 1 or height < 1:
        raise ValueError("image has a zero dimension")
    return width, height


def main() -> int:
    here = Path(__file__).resolve().parent
    asset = here / "assets" / ASSET_NAME
    if not asset.is_file():
        print(f"error: shipped image not found: {asset}", file=sys.stderr)
        return 1

    data = asset.read_bytes()
    try:
        width, height = verify_image(data)
    except ValueError as exc:
        print(f"error: shipped image failed the gate: {exc}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / OUTPUT_NAME
    output_path.write_bytes(data)

    # Re-read what was written and verify it again, so a partial or
    # corrupted write can never pass silently.
    written = output_path.read_bytes()
    if written != data:
        print("error: written bytes differ from the shipped image",
              file=sys.stderr)
        return 1
    verify_image(written)

    print(f"wrote {output_path} ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
