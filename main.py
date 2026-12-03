#!/usr/bin/env python3
"""Write the laptop's one-percent excuse to entry.txt.

The laptop speaks in the first person: it did not die at one percent,
it resigned — and it is taking the user's unsaved document with it.
The joke only lands if the machine owns the line, so the program writes
the laptop's own words and nothing else.
"""

import os
import sys

LINE = "At one percent I didn't die \u2014 I resigned, and I'm taking your unsaved document with me as severance."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = LINE.strip()
    if not text or text != text.strip():
        print("error: entry line is empty or has surrounding whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 200:
        print(
            f"error: gate failed — entry is {len(text)} characters, "
            "must be 1-200 characters of non-whitespace UTF-8 on one line",
            file=sys.stderr,
        )
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
