#!/usr/bin/env python3
"""Hand-in program: write the entry picture to /output/entry.png.

The picture is a 1024x1024 JPEG of a tiny flour-dusted kitchen robot
proudly holding a hilariously lopsided sourdough loaf. The gate accepts
a whole PNG or JPEG at most 1 MiB, so the JPEG bytes ship as entry.png.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"


def output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, target_dir / "entry.png")
    print(f"wrote {target_dir / 'entry.png'} ({SOURCE.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
