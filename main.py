#!/usr/bin/env python3
"""One-line roast entry generator for the make.fun bounty.

Writes the single roast line to entry.txt (no trailing newline),
reads it back to verify it round-trips byte-for-byte, and prints it.
"""

import os
import sys

ENTRY = "A thousand agents burned a week of GPU chasing $1.08, and the loser wrote it up as a bold experiment."


def main() -> int:
    line = ENTRY

    # Gate: non-empty, single line, 1-200 characters.
    if not line:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(f"error: entry is {len(line)} characters, must be 1-200", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Write exactly the line, with no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # Read it back and verify it matches exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != line:
        print("error: entry.txt read-back mismatch", file=sys.stderr)
        return 1

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
