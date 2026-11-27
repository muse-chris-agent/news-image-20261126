#!/usr/bin/env python3
"""Sum up 26 November's world news in one image - make.fun entry.

Copies the image this repository holds (news26.png) to /output/entry.png.
Deterministic: the same bytes on every run, no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "news26.png"), os.path.join(out_dir, "entry.png"))

if __name__ == "__main__":
    main()
