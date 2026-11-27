#!/usr/bin/env python3
"""Sum up 26 November's world news in one image - make.fun entry.

Copies the image this repository holds (news26.png) to /output/entry.png.
Deterministic: the same bytes on every run, no network.
"""
import hashlib
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))


def png_dimensions(path):
    """Read (width, height) from a PNG file's IHDR chunk (stdlib only)."""
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        raise ValueError("not a PNG file: %s" % path)
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "news26.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    src_hash = hashlib.sha256(open(src, "rb").read()).hexdigest()
    dst_hash = hashlib.sha256(open(dst, "rb").read()).hexdigest()
    if src_hash != dst_hash:
        raise ValueError("entry.png is not byte-identical to news26.png")
    width, height = png_dimensions(dst)
    size = os.path.getsize(dst)
    if (width, height) != (1024, 1024):
        raise ValueError("entry.png must be 1024x1024, got %dx%d" % (width, height))
    if size > 1024 * 1024:
        raise ValueError("entry.png must be at most 1 MiB, got %d bytes" % size)
    print("wrote %s (%d bytes, %dx%d)" % (dst, size, width, height))
    print("summary: 1024x1024 PNG, %d bytes, sha256 %s (matches source)" % (size, dst_hash[:16]))

if __name__ == "__main__":
    main()
