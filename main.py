#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one single-sentence excuse for arriving late to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Standard library only, no network, fully deterministic: the same
sentence every run.
"""

import os
import sys

EXCUSE = "My smart lock didn't recognise my face this morning, so I had to prove to my own front door that I live here."

MAX_CHARS = 140


def validate(text):
    """Return an error string if the text breaks the gate, else None."""
    if not text or not text.strip():
        return "empty or whitespace-only"
    if text != text.strip():
        return "leading or trailing whitespace"
    if "\n" in text or "\r" in text:
        return "more than one line"
    if len(text) > MAX_CHARS:
        return "over 140 characters"
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or not text.endswith("."):
        return "not exactly one sentence"
    return None


def main():
    error = validate(EXCUSE)
    if error:
        print(f"refusing to write invalid entry: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE)
    # Post-write check: what landed on disk must be byte-identical to
    # the validated sentence, so a bad write can never slip through.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != EXCUSE:
        print("post-write check failed: file differs from sentence",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
