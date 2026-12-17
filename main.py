#!/usr/bin/env python3
"""Print the Self-Incriminating Bug Lines entry and write it to the output dir.

The entry lives in entry.txt next to this script. It must be a single line of
1-200 characters; anything else is a hard failure (non-zero exit).
"""

import os
import sys
from pathlib import Path


def load_entry() -> str:
    entry_path = Path(__file__).resolve().parent / "entry.txt"
    raw = entry_path.read_text(encoding="utf-8")
    # Allow one trailing newline in the file; the entry itself is one line.
    entry = raw.rstrip("\r\n")
    if "\n" in entry or "\r" in entry:
        raise ValueError(f"entry must be a single line, got: {entry!r}")
    if not 1 <= len(entry) <= 200:
        raise ValueError(
            f"entry must be 1-200 characters, got {len(entry)}: {entry!r}"
        )
    return entry


def main() -> int:
    try:
        entry = load_entry()
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    except OSError as exc:
        print(f"error: could not write output: {exc}", file=sys.stderr)
        return 1

    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
