#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — one funny line.

Writes a single line (at most 140 characters) to entry.txt in the output
directory, on the theme that the GPS has no idea where you are.

The line is a fixed, hand-written sentence: a GPS confidently directs the
driver to turn left into a lake, then recalculates as if the driver is to
blame for not owning a boat.

Deterministic by design: no clock, no randomness, no network, no input.
Run with no arguments; exits 0.
"""

import os
import sys

LINE = (
    "My GPS told me to turn left into a lake, then recalculated like it "
    "was my fault for not owning a boat."
)
# The line is fixed text: 102 characters, inside the 140 cap.
MAX_CHARS = 140


def main() -> int:
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"line exceeds {MAX_CHARS} characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
