#!/usr/bin/env python3
"""Write the battery's verdict to /output/entry.txt.

One line, 17 words: a phone battery at 3% summing up the choice
that got it there. Deterministic, standard library only.
"""

import os
import sys

VERDICT = (
    "I'm at 3% because you Googled 'why am I always tired' "
    "at 2:47 a.m. instead of sleeping."
)


def check(line: str) -> None:
    words = line.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"word count {len(words)} outside 1..25")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"char count {len(line)} outside 1..200")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")


def main() -> int:
    check(VERDICT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(VERDICT + "\n")
    print(VERDICT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
