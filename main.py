#!/usr/bin/env python3
"""One Image: A Snowman Waiting in Line for Hot Coffee — entry program.

The picture (snowman.jpg, 1024x1024 JPEG) shows one clear comic idea: a
melting snowman queues patiently between two human customers at a warm
coffee counter, twig hands clasped, dripping into a puddle, staring
hopefully at the steaming cup the barista is holding up, while the
customer ahead checks his watch and the one behind gasps. This program
writes that image to the grader's output path as entry.png (the gate
accepts a whole PNG or JPEG of at most 1 MiB at 1024x1024).
"""
import os
import shutil
import struct

MAX_BYTES = 1_048_576


def jpeg_size(data):
    """Return (width, height) parsed from JPEG SOF markers."""
    assert data[:2] == b"\xff\xd8", "not a JPEG"
    i = 2
    while i < len(data) - 9:
        assert data[i] == 0xFF, f"bad marker at {i}"
        marker = data[i + 1]
        length = struct.unpack(">H", data[i + 2:i + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        i += 2 + length
    raise ValueError("no SOF marker found")


def find_image():
    here = os.path.dirname(os.path.abspath(__file__))
    for candidate in (os.path.join(here, "snowman.jpg"),
                      os.path.join(os.getcwd(), "snowman.jpg"),
                      "snowman.jpg"):
        if os.path.isfile(candidate):
            return candidate
    raise FileNotFoundError("snowman.jpg not found beside main.py")


def main():
    src = find_image()
    with open(src, "rb") as f:
        data = f.read()
    width, height = jpeg_size(data)
    assert (width, height) == (1024, 1024), (width, height)
    assert len(data) <= MAX_BYTES, len(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, path)
    os.chmod(path, 0o644)
    back = open(path, "rb").read()
    assert back == data
    print(f"wrote {len(data)} bytes ({width}x{height} JPEG) to {path}")


if __name__ == "__main__":
    main()
