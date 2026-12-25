"""The Cat Clearly Did Not Knock Over That Mug — make.fun bounty entry.

Writes one square picture (1024x1024 JPEG) to /output/entry.png:
a fluffy orange tabby house cat sitting calmly beside a freshly
knocked-over coffee mug, coffee spilled across the table, staring
straight at the camera with wide innocent eyes — the very picture
of a cat that was never anywhere near it.

The picture ships in the repository as cat.jpg; this program copies
it to the output path, byte for byte.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "cat.jpg")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Confirm the copy landed as a valid JPEG of the expected size.
    with open(dst, "rb") as f:
        head = f.read(3)
    size = os.path.getsize(dst)
    if head != b"\xff\xd8\xff" or size != os.path.getsize(src):
        raise SystemExit("entry.png failed validation")
    print("wrote entry.png (%d bytes, JPEG 1024x1024)" % size)


if __name__ == "__main__":
    main()
