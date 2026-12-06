#!/usr/bin/env python3
"""Regenerate docs/phone-test-pack.md from the skill + references.

The phone pack is a single copy-paste file for non-agent chat apps
(ChatGPT app etc.). It must never drift from the real skill files,
so it is generated, not hand-edited.

Usage: python3 tools/build_phone_pack.py [--check]
  --check: exit 1 if the pack on disk differs from a fresh build (CI).
Standard library only.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "docs" / "phone-test-pack.md"

HEADER = """# Phone test pack — copy everything below into a new ChatGPT chat

You are a tutor. Follow the skill below exactly. After I paste this, I will ask you to teach a topic. Teach one topic at a time: metaphor, concept, one step, exactly one check question, source. Then wait for my answer.
"""

SECTIONS = [
    ("--- SKILL ---", ROOT / "skills/learn-anything/SKILL.md"),
    ("--- TEACHING LOOP ---", ROOT / "skills/learn-anything/references/teaching-loop.md"),
    ("--- SIMPLIFY RULES ---", ROOT / "skills/learn-anything/references/simplify.md"),
]


def build() -> str:
    parts = [HEADER]
    for title, path in SECTIONS:
        parts.append(f"\n{title}\n")
        parts.append(path.read_text(encoding="utf-8").rstrip() + "\n")
    return "".join(parts)


def main(argv: list[str]) -> int:
    fresh = build()
    if "--check" in argv[1:]:
        current = PACK.read_text(encoding="utf-8") if PACK.exists() else ""
        if current != fresh:
            print("FAIL phone pack is stale — run: python3 tools/build_phone_pack.py")
            return 1
        print("OK   phone pack matches skill files")
        return 0
    PACK.write_text(fresh, encoding="utf-8")
    print(f"wrote {PACK}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
