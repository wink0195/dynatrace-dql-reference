#!/usr/bin/env python3
"""Markdown sanity checks for the scraped pages and the assembled reference.

Checks per file:
  - code fences are balanced
  - every table has a consistent column count and a header separator
  - no mojibake or replacement characters
  - no leftover site furniture

Usage:
    python qa.py pages/*.md
    python qa.py DQL_REFERENCE.md
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

MOJIBAKE = re.compile(r"[\u00c2\u00c3\u00e2][\u0080-\u00bf]+|\ufffd")
CELL_SPLIT = re.compile(r"(?<!\\)\|")
FURNITURE = ("Was this page helpful", "On this page", "Updated on ", "Copy to clipboard")


def table_blocks(lines: list[str]) -> list[list[str]]:
    blocks, current, in_fence = [], [], False
    for line in lines:
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.strip().startswith("|"):
            current.append(line.strip())
        elif current:
            blocks.append(current)
            current = []
    if current:
        blocks.append(current)
    return blocks


def check(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    problems: list[str] = []

    fences = [i for i, l in enumerate(lines, 1) if l.lstrip().startswith("```")]
    if len(fences) % 2:
        problems.append(f"unbalanced code fences ({len(fences)}), last at line {fences[-1]}")

    for block in table_blocks(lines):
        widths = {len(CELL_SPLIT.split(row)) for row in block}
        if len(widths) > 1:
            problems.append(f"ragged table near {block[0][:70]!r} (column counts {sorted(widths)})")
        if len(block) >= 2 and not re.fullmatch(r"\|[\s:|-]+\|", block[1]):
            problems.append(f"table without header separator near {block[0][:70]!r}")

    for match in set(MOJIBAKE.findall(text)):
        problems.append(f"mojibake {match!r}")
    for item in FURNITURE:
        if item in text:
            problems.append(f"leftover site furniture: {item!r}")
    if not text.strip():
        problems.append("empty file")
    return problems


def main(argv: list[str]) -> int:
    paths = [Path(a) for a in argv]
    if not paths:
        paths = sorted(Path("pages").glob("*.md"))
    total = 0
    for path in paths:
        problems = check(path)
        total += len(problems)
        status = "ok" if not problems else f"{len(problems)} issue(s)"
        print(f"{path.name[:70]:72s} {len(path.read_text(encoding='utf-8')):7d} chars  {status}")
        for problem in problems:
            print(f"    - {problem}")
    print(f"\n{len(paths)} file(s), {total} issue(s)")
    return 1 if total else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
