#!/usr/bin/env python3
"""Write the entry image to the output directory.

The grader runs this program with a working directory of / and the
repository mounted read-only, so the picture is located relative to
this file, never relative to the current directory. The output path
is $MAKEFUN_OUTPUT_DIR/entry.png, defaulting to /output/entry.png.
The bytes written are exactly the bytes of picture.jpg (a 1024x1024
JPEG), so the run is deterministic: no network, no randomness, no
clock.
"""

import os
import stat
import sys


MAX_BYTES = 1_048_576  # the gate's 1 MiB cap on /output/entry.png
JPEG_MAGIC = b"\xff\xd8\xff"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "picture.jpg")
    with open(source, "rb") as handle:
        data = handle.read()

    # Fail loudly rather than hand the judge a picture the gate would
    # refuse: the shipped file must be a whole JPEG within the cap.
    if not data.startswith(JPEG_MAGIC):
        raise SystemExit("picture.jpg is not a JPEG")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"picture.jpg is {len(data)} bytes, over the 1 MiB cap")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    with open(destination, "wb") as handle:
        handle.write(data)
    os.chmod(destination, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
