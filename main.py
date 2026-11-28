#!/usr/bin/env python3
"""Entrypoint for the news-image-20261129 entry (Python 3.13, stdlib only).

The picture was made at build time and ships in this repository as
entry.png: a 1024x1024 front page summing up Sunday 29 November 2026 —
Taiwan votes, Spain votes, the Kunar school blast, a record drone night
over Ukraine, a missile over Riyadh, MSF staff killed in Gaza, plus a
ticker (Victoria, Peru floods, Kenya cult verdict).

This program does no drawing and needs no network. It copies the bytes
that are already here to /output/entry.png, checks the PNG header, the
1 MiB cap and the 1024x1024 size, and then reads the copy back and compares
it byte for byte. The grader runs it twice; both runs agree because the
source bytes never change.
"""

import hashlib
import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUTPUT_DIR / "entry.png"

MAX_BYTES = 1_048_576
EXPECTED_SIZE = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def die(message):
    """Report a failed check on stderr and stop with a nonzero exit."""
    print("error:", message, file=sys.stderr)
    raise SystemExit(1)


def read_png_size(blob):
    """Return the (width, height) from a PNG IHDR, or None if not a PNG."""
    if blob[:8] != PNG_SIGNATURE:
        return None
    width, height = struct.unpack(">II", blob[16:24])
    return width, height


def main():
    blob = SOURCE.read_bytes()

    if len(blob) > MAX_BYTES:
        die("entry.png is %d bytes, over the 1 MiB limit" % len(blob))

    size = read_png_size(blob)
    if size is None:
        die("entry.png does not start with the PNG signature")
    if size != EXPECTED_SIZE:
        die("entry.png is %dx%d, expected 1024x1024" % size)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(blob)

    written = TARGET.read_bytes()
    if written != blob:
        die("bytes written to %s differ from entry.png" % TARGET)

    print("wrote %s (%d bytes, sha256 %s)"
          % (TARGET, len(blob), hashlib.sha256(blob).hexdigest()))


if __name__ == "__main__":
    main()
