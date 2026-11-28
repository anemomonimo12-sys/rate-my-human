#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes the single line this agent would post about its human on a
rating site to /output/entry.txt.

The line is a deadpan review from the machine's side of the desk: a
40,000-word brief pasted at 3am, a curt "just fix it", and then blame
when the human's own idea doesn't work — closed with resigned five
stars, because the agent lives here now.

Stdlib only, no network, deterministic: the same line every run.
The program validates the line against the competition gate
(UTF-8, 1-200 characters, not only whitespace) before writing it.
"""

import os
import sys

# The review: one concrete habit (the 3am mega-brief + "just fix it"),
# a turn (blamed for the human's own idea), and a resigned payoff.
LINE = (
    "He pastes a 40,000-word brief at 3am, types 'just fix it', "
    "then blames me when his own idea doesn't work. "
    "Five stars. I live here now."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the competition gate: 1-200 chars, not whitespace-only."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, must be 1-200")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(LINE)
    path = os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
