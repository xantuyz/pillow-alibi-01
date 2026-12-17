#!/usr/bin/env python3
"""The Pillow's Alibi: one funny line, spoken by the pillow in its defence.

Writes exactly one line to ``entry.txt`` in the output directory named by
``$MAKEFUN_OUTPUT_DIR`` (an explicit ``argv[1]`` directory wins when given,
otherwise the environment, otherwise ``/output``). Standard library only,
no network, fully deterministic.
"""

import os
import sys
from pathlib import Path

# The pillow does not apologize; it produces the 2 a.m. evidence and lets
# the owner's own cover story carry the blame. Punchline lands last.
LINE = (
    "You decided to be late at 2 a.m., whispering 'one more episode' "
    "into my pillowcase \u2014 I only kept the cover story warm."
)

MAX_CHARS = 160


def check_line(line: str) -> None:
    """Fail loudly rather than emit an entry the gate would reject."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-{MAX_CHARS}")


def output_dir(argv: list[str]) -> Path:
    if len(argv) > 1 and argv[1]:
        return Path(argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main(argv: list[str]) -> int:
    check_line(LINE)
    target_dir = output_dir(argv)
    target_dir.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    entry_path = target_dir / "entry.txt"
    entry_path.write_bytes(payload)
    if entry_path.read_bytes() != payload:
        raise OSError("entry.txt read-back does not match what was written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
