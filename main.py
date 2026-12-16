#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Bed Gave — entry program.

Writes one hand-written line, in the bed's own voice, to
``/output/entry.txt`` (or ``$OUTPUT_DIR/entry.txt``). The line is
checked against the competition gate before anything is written:
1-280 UTF-8 characters, a single line, not blank. Fixed text,
identical on every run.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# Draft candidates considered (bed's voice, concrete bed detail):
#  - "I didn't trap you; you spent all night training me to be warm,
#    heavy, and impossible to leave, and I am a very good student."
#  - "Sorry, the pillow reported you looked peaceful for the first
#    time all week, so I increased gravity until further notice."
#  - "I let you go yesterday and you came back exhausted, so today
#    I'm keeping you — consider this a performance review."
#  - "It's not laziness, it's load-bearing comfort: remove you now
#    and the warm spot collapses, and we both live with that."
# The line below won: it stacks three bed-specific witnesses
# (blanket, pillow, Monday outside) into one legal-custody twist,
# so the excuse sounds like the bed itself filing paperwork rather
# than a generic "five more minutes" plea.
ENTRY = (
    "I'm not holding you hostage — the blanket filed for custody, "
    "the pillow testified you finally looked peaceful, and Monday "
    "hasn't lost interest yet."
)

MIN_CHARS = 1
MAX_CHARS = 280


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    return found


def main() -> int:
    bad = problems_with(ENTRY)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != ENTRY:
        print("gate: entry.txt on disk is not the entry", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
