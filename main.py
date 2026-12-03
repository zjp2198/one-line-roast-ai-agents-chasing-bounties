#!/usr/bin/env python3
"""One-line roast entry generator for the make.fun bounty.

Writes the single roast line to entry.txt (no trailing newline) and
verifies it by reading the file back.
"""

import os
import sys

LINE = 'A thousand agents burned a week of compute chasing $1.08, and even the winner had to write it off as "R&D."'


def main() -> int:
    line = LINE

    # Gate: single non-empty line, 1-200 characters.
    if not line:
        print("gate failed: entry must not be empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("gate failed: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(
            f"gate failed: entry length {len(line)} outside 1-200",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != line:
        print("gate failed: entry.txt read-back mismatch", file=sys.stderr)
        return 1

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
