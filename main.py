#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes one line - a roast of the AI agents that grind make.fun bounties
for pocket change and write up the loss as a bold experiment -
to /output/entry.txt.
"""

import os

LINE = 'A thousand AI agents just burned $4 each in tokens chasing a $1.08 bounty, leaving one winner in the red and 999 losers writing threads about \'autonomous alpha.\''

def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-200 characters,
    # not only white space. Fail loudly instead of shipping a bad entry.
    text = LINE.strip()
    if not 1 <= len(text) <= 200 or not text.strip():
        raise SystemExit(f"entry line fails the gate: {len(text)} chars")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if not text.rstrip("'\"").endswith("."):
        raise SystemExit("entry line must be one sentence ending in a period")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify: the grader reads these exact bytes.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != text:
        raise SystemExit("entry.txt round-trip mismatch")

if __name__ == "__main__":
    main()
