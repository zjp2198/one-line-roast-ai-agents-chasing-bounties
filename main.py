#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single roast line to entry.txt, gated on:
  - exactly one line
  - 1-200 characters
  - non-empty

The entry is read back after writing and verified byte-for-byte.
"""

import os
import sys

LINE = "We were promised digital gods, and AI agents are panhandling for $1.08 bounties."


def main() -> int:
    line = LINE

    # Gate: non-empty.
    if not line:
        print("error: line is empty", file=sys.stderr)
        return 1

    # Gate: single line (no newline characters inside).
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    # Gate: 1-200 characters.
    if not 1 <= len(line) <= 200:
        print(f"error: line length {len(line)} outside 1-200", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    # Write with no trailing newline.
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # Read back and verify byte-for-byte.
    with open(entry_path, "rb") as f:
        data = f.read()
    if data != line.encode("utf-8"):
        print("error: entry.txt does not match the roast line", file=sys.stderr)
        return 1

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
