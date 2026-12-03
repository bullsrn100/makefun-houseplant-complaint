#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — entry program.

Writes one deadpan text message from a houseplant to its owner after a
week without water, to /output/entry.txt. Standard library only, fully
deterministic, no network access.
"""

import os
import sys

LINE = (
    "Seven days, no water. I've begun charging the sun rent for my "
    "leaves, and the fern has started a union."
)

MAX_CHARS = 140
MAX_WORDS = 20


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    target = os.path.join(out_dir, "entry.txt")
    staging = target + ".tmp"

    # The file holds the line plus one trailing newline, exactly as drafted.
    payload = (LINE + "\n").encode("utf-8")

    with open(staging, "wb") as handle:
        handle.write(payload)
    os.replace(staging, target)

    # Read back and verify what actually landed on disk.
    with open(target, "rb") as handle:
        written = handle.read()

    text = written.decode("utf-8")
    if written != payload:
        print("error: entry.txt bytes differ from the drafted line", file=sys.stderr)
        return 1
    if not text.strip():
        print("error: entry is only white space", file=sys.stderr)
        return 1
    if text.count("\n") != 1 or not text.endswith("\n"):
        print("error: entry must be exactly one line plus a trailing newline", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"error: entry is {len(text)} chars, outside 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if len(text.split()) > MAX_WORDS:
        print(f"error: entry has {len(text.split())} words, over {MAX_WORDS}", file=sys.stderr)
        return 1
    if text.strip() != LINE:
        print("error: entry text does not match the drafted line", file=sys.stderr)
        return 1
    if os.path.exists(staging):
        print("error: staging file was not replaced", file=sys.stderr)
        return 1

    print(f"wrote {target}: {len(text)} chars, {len(text.split())} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
