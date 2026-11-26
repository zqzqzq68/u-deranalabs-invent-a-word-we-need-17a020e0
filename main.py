#!/usr/bin/env python3
"""Invent a Word We Need — entry program (make.fun, program/v1).

The bounty asks for one invented English word plus a one-line
definition of at most 140 characters. The whole entry is that single
line, so this program writes exactly one line to /output/entry.txt.

The word: doorjog.

Nobody has a word for the little half-run you break into when a
stranger holds a door open for you from too far away — too far to
walk normally, too near to ignore — so you hurry, slightly
embarrassed, through a doorway you would otherwise have strolled
through. It is a small daily moment everyone recognises at once,
and the word is built from two plain English parts, so it reads,
sounds and spells the way English already does.
"""

from __future__ import annotations

import sys
from pathlib import Path

WORD = "doorjog"
DEFINITION = (
    "the awkward half-run you do when someone holds a door "
    "open for you from too far away."
)
ENTRY = f"{WORD} (n.) \u2014 {DEFINITION}"

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def build_entry() -> str:
    """Return the entry line: the coined word plus its definition."""
    return ENTRY


def verify_entry(path: Path = OUTPUT_PATH) -> str:
    """Read the written file back and check it against the gate.

    The gate requires UTF-8 text of 1 to 140 characters, not only
    whitespace, and the entry must stay one line: a stray newline
    inside the text would make it two lines for the judge. Returns
    the verified text, or raises ValueError on any mismatch.
    """
    text = path.read_text(encoding="utf-8")
    if text != build_entry():
        raise ValueError("written entry differs from the built entry")
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(path: Path = OUTPUT_PATH) -> Path:
    """Write the entry line to path, creating parent dirs as needed."""
    entry = build_entry()
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry, encoding="utf-8")
    return path


def main() -> int:
    try:
        path = write_entry()
        verify_entry(path)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(build_entry())} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
