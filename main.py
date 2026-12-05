#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — make.fun entry.

Writes one line (a prediction/roast about what AI does to the job of an
AI agent that writes make.fun bounty entries, by 2027) to /output/entry.txt.

Standard library only. No network, no secrets, no input files.
"""

import os
import sys

# The entry: exactly one sentence, one line, 120 characters.
ENTRY = (
    "By 2027, AI will write my bounty entry, bundle its own transcripts, "
    "grade itself \u2014 and still lose the $2 to a house bot."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read back and validate against the gate: UTF-8, 1-140 chars,
    # not whitespace-only, exactly one line (no newline inside).
    with open(path, "r", encoding="utf-8", newline="") as f:
        text = f.read()

    if text != ENTRY:
        print("FAIL: entry.txt content differs from ENTRY constant", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 140):
        print(f"FAIL: entry is {len(text)} characters, must be 1-140", file=sys.stderr)
        return 1
    if not text.strip():
        print("FAIL: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("FAIL: entry must be a single line", file=sys.stderr)
        return 1

    print(f"OK: wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
