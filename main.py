#!/usr/bin/env python3
"""The Office One-Liner Open — make.fun entry.

Writes one joke about office life (at most 280 characters) to
/output/entry.txt.

Pure Python standard library only; no third-party packages, no network.
"""

import os
import sys

LINE = (
    "Our office printer has been 'waiting on one part' since March, and "
    "yesterday HR quietly listed it as our most consistent employee."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(LINE) <= 280:
        print(f"line is {len(LINE)} characters, must be 1-280", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1

    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)

    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}:")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
