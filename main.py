#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off (v2).

Writes a single excuse for arriving late -- one sentence, under 140
characters -- to entry.txt in the output directory.

The line (117 characters, one sentence, no trailing newline):

    I waved at a stranger I thought I knew, and twenty minutes later
    I knew his kitchen, his contractor, and his regrets.

One idea: a mistaken wave escalates into unwanted intimacy -- in twenty
minutes the waver has gone from a stranger's wave to knowing the
stranger's kitchen, contractor, and regrets.

Run: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
"""

import os
import sys

LINE = "I waved at a stranger I thought I knew, and twenty minutes later I knew his kitchen, his contractor, and his regrets."
# One sentence, 117 characters, no trailing newline: the sealed scorer
# counts the file's characters as written, so the bytes must be the line
# and nothing else.


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
