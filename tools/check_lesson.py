#!/usr/bin/env python3
"""Check that a lesson file follows the ELI5 loop.

Every lesson must have: Metaphor, Concept, Step, Check, Source.
Usage: python3 tools/check_lesson.py examples/*.md
Exit code 1 if any lesson is missing a section.
"""
import sys
from pathlib import Path

REQUIRED = ["## Metaphor", "## Concept", "## Step", "## Check", "## Source"]


def check(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    return [s for s in REQUIRED if s not in text]


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: check_lesson.py <lesson.md> [...]")
        return 2
    failed = False
    for name in sys.argv[1:]:
        missing = check(Path(name))
        if missing:
            failed = True
            print(f"FAIL {name}: missing {', '.join(missing)}")
        else:
            print(f"OK   {name}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
