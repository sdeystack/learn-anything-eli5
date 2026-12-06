#!/usr/bin/env python3
"""Check that a lesson file follows the ELI5 loop.

Every lesson must have, in this order, with real content in each:
Metaphor, Concept, Step, Check, Source.
The Check section must contain exactly one question (one '?' character)
and must not ask "do you understand".
Step and Concept sections have word limits so one topic stays one topic.
The Source section must say where to verify.

Usage: python3 tools/check_lesson.py examples/*.md lessons/*.md
Exit codes: 0 = all pass, 1 = a lesson failed, 2 = usage error.
Standard library only. No dependencies.
"""
import sys
from pathlib import Path

REQUIRED = ["## Metaphor", "## Concept", "## Step", "## Check", "## Source"]


def check_text(text: str) -> list[str]:
    """Return a list of problems with one lesson's text (empty = pass)."""
    problems: list[str] = []
    positions: dict[str, int] = {}

    for heading in REQUIRED:
        count = text.count(heading)
        if count == 0:
            problems.append(f"missing {heading}")
        elif count > 1:
            problems.append(f"duplicate {heading}")
        else:
            positions[heading] = text.index(heading)

    if problems:
        return problems

    # Order must match the teaching loop.
    ordered = [positions[h] for h in REQUIRED]
    if ordered != sorted(ordered):
        problems.append("sections out of order (want Metaphor, Concept, Step, Check, Source)")
        return problems

    # Every section must have real content before the next heading.
    word_limits = {"## Concept": 90, "## Step": 80, "## Check": 40}
    for i, heading in enumerate(REQUIRED):
        start = positions[heading] + len(heading)
        end = positions[REQUIRED[i + 1]] if i + 1 < len(REQUIRED) else len(text)
        body = text[start:end].strip()
        if not body:
            problems.append(f"empty {heading} section")
            continue
        limit = word_limits.get(heading)
        if limit is not None and len(body.split()) > limit:
            problems.append(f"{heading} section too long ({len(body.split())} words, max {limit}) — one topic only")
        if heading == "## Check":
            if body.count("?") != 1:
                problems.append("Check section must contain exactly one question (one ?)")
            if "do you understand" in body.lower():
                problems.append('Check must not ask "do you understand" — ask for the idea in their own words')
        if heading == "## Source" and "verify" not in body.lower() and "http" not in body.lower():
            problems.append("Source section must say where to verify (name a specific place)")

    return problems


def check(path: Path) -> list[str]:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        return [f"cannot read file: {exc.strerror or exc}"]
    return check_text(text)


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("usage: check_lesson.py <lesson.md> [...]")
        return 2
    failed = False
    for name in argv[1:]:
        problems = check(Path(name))
        if problems:
            failed = True
            print(f"FAIL {name}: {'; '.join(problems)}")
        else:
            print(f"OK   {name}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
