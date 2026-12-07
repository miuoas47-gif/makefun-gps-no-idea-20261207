"""One-liner entry for make.fun: "The GPS Has No Idea Where You Are".

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). No arguments, no network, stdlib only,
and the output is fully deterministic: the same line every run.
"""

import os
import sys

LINE = (
    "Your GPS just announced 'You have arrived' \u2014 you're in a cornfield, "
    "forty miles from the place you actually wanted."
)

MAX_CHARS = 140


def main() -> int:
    if len(sys.argv) > 1:
        print("error: this entry takes no arguments", file=sys.stderr)
        return 2
    line = LINE.strip()
    if not line or len(line) > MAX_CHARS or "\n" in line or "\r" in line:
        print("error: line must be a single line of 1-140 characters",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
