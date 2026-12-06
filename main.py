"""Entry program for make.fun "Sum up 6 December's world news in one image".

Writes the pre-rendered front-page image (entry.png, stored in this
repository) to the output directory as entry.png. Standard library only,
no network access, deterministic: the same bytes are written on every run.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    # Fail loudly instead of writing a corrupt entry: the file must be a
    # whole PNG within the competition's limits (<= 1 MiB, <= 1024x1024).
    with open(source, "rb") as fh:
        header = fh.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if width > 1024 or height > 1024:
        raise ValueError(f"entry.png is {width}x{height}, over the 1024x1024 limit")
    if os.path.getsize(source) > 1048576:
        raise ValueError("entry.png is over the 1 MiB limit")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
