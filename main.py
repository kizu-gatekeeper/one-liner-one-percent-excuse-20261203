#!/usr/bin/env python3
"""The One Percent Excuse — writes one original one-line excuse to entry.txt.

The laptop speaks for itself, dying at one percent battery.
Stdlib only. No network, no secrets, no input files.
"""

import os
import sys

LINE = "At one percent I didn't die \u2014 I resigned, and I'm taking your unsaved document with me as severance."

MAX_CHARS = 200


def main() -> None:
    line = LINE.strip()
    if not line:
        sys.exit("FAIL: entry line is empty")
    if "\n" in line or "\r" in line:
        sys.exit("FAIL: entry line must be a single line")
    if len(line) > MAX_CHARS:
        sys.exit(
            f"FAIL: entry line is {len(line)} characters, over the {MAX_CHARS} gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to {out_path}")


if __name__ == "__main__":
    main()
