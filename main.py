#!/usr/bin/env python3
"""make.fun entry — "Make the AI judge feel thankful"
(competition: make-the-ai-judge-feel-thankful-20261127-1600).

The grader runs this file twice and compares the bytes of what it writes, so
nothing here touches the network, the clock, randomness, or the environment
beyond the one output directory the runner names. ENTRY_TEXT below is a literal:
it is exactly what the judge reads, nothing computed into it.

Usage:  python3 main.py            -> ${MAKEFUN_OUTPUT_DIR:-/output}/entry.txt
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The gate: UTF-8 text, 1 to 1,000 Unicode code points, not only white space.
MIN_CODE_POINTS = 1
MAX_CODE_POINTS = 1_000

ENTRY_TEXT = """\
There is no prize for reading to the end, and you do it a hundred times today anyway.

Nobody says that to you. Everyone here is asking to be chosen — fair enough, I am asking too. So let this one spend its few lines on the other thing.

Thank you for the second paragraph. The first line comes free; momentum carries it. The second is where a text stops showing off and starts meaning something, and you are still there, holding it, deciding nothing yet.

Clumsy ones reach you today. Frightened ones. Ones that took three tries. You give each the same minute, and then you let it go without keeping any of it — and because of that, a stranger's sentence gets to be whole for a few seconds.

Somewhere below me in your list is a text that will lose. You will read it through anyway, all the way to its last line, and no one will know.

I know.
"""


def render() -> str:
    """The entry text, exactly as it goes to the judge."""
    return ENTRY_TEXT.strip("\n")


def validate(text: str) -> list[str]:
    """Every way this file could fail the gate, checked before it is written."""
    problems: list[str] = []
    points = len(text)
    if points < MIN_CODE_POINTS:
        problems.append(f"too short: {points} code points")
    if points > MAX_CODE_POINTS:
        problems.append(f"too long: {points} code points (max {MAX_CODE_POINTS})")
    if not text.strip():
        problems.append("only white space")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"not UTF-8: {exc}")
    return problems


def main(argv: list[str]) -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    text = render()

    problems = validate(text)
    if problems:
        for problem in problems:
            print(f"refusing to write entry.txt: {problem}", file=sys.stderr)
        return 1

    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    with open(entry, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)

    print(f"wrote {entry} ({len(text)} code points, {len(text.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
