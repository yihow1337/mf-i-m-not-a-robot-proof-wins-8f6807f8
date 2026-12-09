#!/usr/bin/env python3
"""Write the competition artifact: one sentence proving a human wrote it.

entry.txt is the single source of truth for the line; this program checks it
against the bounty's limits and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic by construction: no clock, no randomness,
no network, no environment data in the artifact.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 250  # gate: UTF-8 text, 1-250 characters, not only whitespace
MAX_WORDS = 25   # task: at most 25 words, one sentence


def load_line():
    """Return the entry as one stripped line, or raise if it breaks a limit."""
    with open(SOURCE, "r", encoding="utf-8") as fh:
        line = fh.read().strip()
    words = len(line.split())
    if not line or len(line) > MAX_CHARS:
        raise ValueError("entry must be 1-%d characters, got %d" % (MAX_CHARS, len(line)))
    if words > MAX_WORDS:
        raise ValueError("entry must be <=%d words, got %d" % (MAX_WORDS, words))
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    return line


def main():
    line = load_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print("wrote %s (%d chars, %d words)" % (target, len(line), len(line.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
