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


MAX_CHARS = 280

# Stock phrases the judge brief names as tired; the line must avoid them.
BANNED = ("per my last email", "circling back", "thinking outside the box")


def validate(line: str) -> str | None:
    """Return an error message when the joke breaks the gate, else None."""
    if not 1 <= len(line) <= MAX_CHARS:
        return f"line is {len(line)} characters, must be 1-{MAX_CHARS}"
    if line != line.strip() or not line.strip():
        return "line must not be only whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    lowered = line.lower()
    for phrase in BANNED:
        if phrase in lowered:
            return f"line uses a stock phrase the brief bans: {phrase}"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(error, file=sys.stderr)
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
