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
Verify in a textbook chapter on topics.
"""


class TestCheckLesson(unittest.TestCase):
    def test_good_lesson_passes(self):
        self.assertEqual(check_text(GOOD), [])

    def test_missing_section_fails(self):
        bad = GOOD.replace("## Source\nVerify in a textbook chapter on topics.\n", "")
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

    def test_empty_file_fails(self):
        self.assertTrue(check_text(""))

    def test_whitespace_only_section_fails(self):
        bad = GOOD.replace("A kitchen.\n", "   \n")
        self.assertTrue(any("empty ## Metaphor" in p for p in check_text(bad)))

    def test_question_in_source_only_fails(self):
        bad = GOOD.replace("Why does this work?", "Tell me about it.").replace(
            "Verify in a textbook chapter on topics.", "Verify in a textbook chapter on topics. Really?"
        )
        self.assertTrue(any("question" in p for p in check_text(bad)))

    def test_unicode_bengali_hindi_passes(self):
        good = GOOD.replace(
            "The real idea.",
            "The real idea.\n\nBengali gloss: গড় গতি মানে মোট দূরত্ব ভাগ মোট সময়।\nHindi gloss: औसत गति का मतलब है कुल दूरी भाग कुल समय।",
        )
        self.assertEqual(check_text(good), [])

    def test_crlf_line_endings_pass(self):
        self.assertEqual(check_text(GOOD.replace("\n", "\r\n")), [])

    def test_extra_intro_before_first_heading_passes(self):
        good = "# Title\n\nSome intro text.\n\n" + GOOD.split("\n", 2)[-1]
        self.assertEqual(check_text(good), [])

    def test_lowercase_heading_fails(self):
        bad = GOOD.replace("## Metaphor", "## metaphor")
        self.assertTrue(any("missing ## Metaphor" in p for p in check_text(bad)))

    def test_two_check_questions_fails(self):
        bad = GOOD.replace("Why does this work?", "Why does this work? And when?")
        self.assertTrue(any("exactly one question" in p for p in check_text(bad)))

    def test_do_you_understand_fails(self):
        bad = GOOD.replace("Why does this work?", "Do you understand?")
        self.assertTrue(any("do you understand" in p for p in check_text(bad)))

    def test_overlong_step_fails(self):
        bad = GOOD.replace("Do one small thing.", " ".join(["word"] * 81))
        self.assertTrue(any("too long" in p for p in check_text(bad)))

    def test_source_without_verify_fails(self):
        bad = GOOD.replace("Verify in a textbook chapter on topics.", "Trust me.")
        self.assertTrue(any("where to verify" in p for p in check_text(bad)))

    def test_missing_file_reports_cleanly(self):
        from check_lesson import check

        problems = check(Path("/nonexistent/lesson.md"))
        self.assertTrue(any("cannot read" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
