"""Unit tests for tools/check_lesson.py. Run: python3 -m unittest discover -s tests -v"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from check_lesson import check_text  # noqa: E402

GOOD = """# Topic

## Metaphor
A kitchen.

## Concept
The real idea.

## Step
Do one small thing.

## Check
Why does this work?

## Source
A textbook.
"""


class TestCheckLesson(unittest.TestCase):
    def test_good_lesson_passes(self):
        self.assertEqual(check_text(GOOD), [])

    def test_missing_section_fails(self):
        bad = GOOD.replace("## Source\nA textbook.\n", "")
        self.assertTrue(any("missing ## Source" in p for p in check_text(bad)))

    def test_out_of_order_fails(self):
        bad = GOOD.replace("## Metaphor", "## TEMP").replace("## Concept", "## Metaphor").replace("## TEMP", "## Concept")
        self.assertTrue(any("out of order" in p for p in check_text(bad)))

    def test_empty_section_fails(self):
        bad = GOOD.replace("A kitchen.\n", "")
        self.assertTrue(any("empty ## Metaphor" in p for p in check_text(bad)))

    def test_check_without_question_fails(self):
        bad = GOOD.replace("Why does this work?", "Tell me about it.")
        self.assertTrue(any("question" in p for p in check_text(bad)))

    def test_duplicate_heading_fails(self):
        bad = GOOD + "\n## Check\nAgain?\n"
        self.assertTrue(any("duplicate" in p for p in check_text(bad)))


if __name__ == "__main__":
    unittest.main()
