#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes one line - the excuse an alarm clock gives for letting its
owner sleep in - to /output/entry.txt. The gate wants UTF-8 text of
1 to 100 characters, a single line, not only white space.
"""

import os
import sys

LINE = "Snooze is my only friend. I pressed it for you."


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip()
    if not 1 <= len(text) <= 100:
        print(f"entry must be 1-100 chars, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    verify_written(path, text)
    print(f"wrote {len(text)} chars to {path}")
    print(text)
    return 0


def verify_written(path: str, expected: str) -> None:
    """Read the entry back and confirm it is byte-identical to the line."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != expected:
        print(f"read-back mismatch: {written!r} != {expected!r}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    raise SystemExit(main())
