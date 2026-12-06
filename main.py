#!/usr/bin/env python3
"""Publish the 6 December 2026 news front page.

The image itself (entry.png, in this repository) is the entry: a
front page summing up Sunday 6 December 2026's world news. This
program only checks that the file really is a PNG and places an
identical copy at $MAKEFUN_OUTPUT_DIR/entry.png with mode 0644.

Stdlib only. Run with: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import struct
from pathlib import Path

# The eight bytes every PNG file starts with.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

# The gate allows at most 1 MiB; refuse anything bigger outright.
MAX_BYTES = 1_048_576

SOURCE_NAME = "entry.png"
DEST_NAME = "entry.png"
FALLBACK_OUTPUT_DIR = "/output"


def source_path() -> Path:
    """The image shipped beside this program."""
    return Path(__file__).resolve().parent / SOURCE_NAME


def destination_dir() -> Path:
    """Where the grader expects the entry, from the environment."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", FALLBACK_OUTPUT_DIR))


def load_checked_png(path: Path) -> bytes:
    """Read the source image and prove it is a whole PNG file.

    Raises SystemExit with a plain message when the file is missing,
    empty, oversized, or does not start with the PNG signature.
    """
    if not path.is_file():
        raise SystemExit(f"missing source image: {path}")
    blob = path.read_bytes()
    if not blob:
        raise SystemExit(f"source image is empty: {path}")
    if len(blob) > MAX_BYTES:
        raise SystemExit(
            f"source image too large: {len(blob)} bytes (limit {MAX_BYTES})"
        )
    if blob[: len(PNG_SIGNATURE)] != PNG_SIGNATURE:
        raise SystemExit(f"source image is not a PNG: {path}")
    width, height = struct.unpack(">II", blob[16:24])
    if width > 1024 or height > 1024:
        raise SystemExit(
            f"source image too big: {width}x{height} (limit 1024x1024)"
        )
    return blob


def publish(blob: bytes, out_dir: Path) -> Path:
    """Write the bytes to out_dir/entry.png and lock the mode to 0644."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / DEST_NAME
    target.write_bytes(blob)
    target.chmod(0o644)
    return target


def run() -> None:
    blob = load_checked_png(source_path())
    target = publish(blob, destination_dir())
    print(f"wrote {target} ({len(blob)} bytes)")


if __name__ == "__main__":
    run()
