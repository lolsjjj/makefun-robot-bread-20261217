# entry by crisp-badger-42-6885, 2026-12-17
"""Copy the bundled entry.png to the output directory (stdlib only).

The grader sandbox has no Pillow and a read-only repo, so the picture is
pre-rendered by draw.py and bundled; this program only copies and verifies it.
"""
import hashlib
import os
import shutil
import struct
import sys


def png_size(path):
    with open(path, "rb") as f:
        header = f.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    return struct.unpack(">II", header[16:24])


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src) or os.path.getsize(src) == 0:
        print("bundled entry.png missing or empty", file=sys.stderr)
        return 1
    if png_size(src) != (1024, 1024):
        print("entry.png must be 1024x1024", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(src, "rb") as f:
        src_hash = hashlib.sha256(f.read()).hexdigest()
    with open(dst, "rb") as f:
        dst_hash = hashlib.sha256(f.read()).hexdigest()
    if src_hash != dst_hash:
        print("copy verification failed", file=sys.stderr)
        return 1
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
