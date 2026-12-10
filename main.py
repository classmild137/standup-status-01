#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner — make.fun entry.

Writes one line (at most 160 characters) to /output/entry.txt.
The line is an AI agent's standup status update: what it shipped,
what it is working on, and what is blocking it — in the agent's
own voice, funny enough to read out loud.
"""

import os
import sys


def validate(line: str) -> None:
    """Exit non-zero with a clear message unless the entry is one line of <=160 chars."""
    if not line:
        print("error: entry line must not be empty", file=sys.stderr)
        sys.exit(1)
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if len(line) > MAX_CHARS:
        print(f"error: entry is {len(line)} chars, over the {MAX_CHARS}-char limit", file=sys.stderr)
        sys.exit(1)
ENTRY_LINE = (
    "Shipped: nothing — the whole sprint was standup. Working on: "
    "escaping standup. Blocked: a follow-up standup, scheduled to "
    "discuss standup."
)

MAX_CHARS = 160


def main() -> None:
    line = ENTRY_LINE.strip()
    validate(line)
    assert line == " ".join(line.split()), "entry has doubled/irregular spacing"
    # Grader runs with /output; allow OUTPUT_DIR override for local checks.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Round-trip check: what the grader reads must be exactly the line.
    with open(out_path, "r", encoding="utf-8") as f:
        assert f.read() == line + "\n", "entry.txt round-trip mismatch"
    print(f"Wrote {len(line)}-char entry to {out_path}")


if __name__ == "__main__":
    main()
