#!/usr/bin/env python3
"""One-Line Language Roast — make.fun entry.

Writes a single 89-character roast of TypeScript to /output/entry.txt
(the artifact the house gate scores) and prints the same line to stdout.
"""

import os
import sys

LINE = "TypeScript: JavaScript after therapy — still anxious, but now it documents its feelings."


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
