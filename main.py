"""Write the 4 December 2026 world-news picture to /output/entry.png.

The picture itself is drawn by draw.py (Pillow) and shipped in this
repository as entry.png; this entrypoint copies it to the output
directory using only the standard library, so it runs in the grading
sandbox with no network and nothing installed. The copy is byte for
byte identical on every run.
"""

import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def check_png(path):
    """Refuse anything that is not a whole PNG inside the gate limits."""
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"entry.png is {width}x{height}, over the 1024 cap")
    return len(data), width, height


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = HERE / "entry.png"
    size, width, height = check_png(src)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({size} bytes, {width}x{height})")


if __name__ == "__main__":
    main()
