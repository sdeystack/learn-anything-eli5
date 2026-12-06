# Changelog

## 0.4.0 — 2026-12-06
- Hindi gloss added alongside Bengali: skill rule generalized, Hindi line in every lesson.
- Eval run completed: 7 questions, 7/7 pass (`evals/results-2026-12-06.md`), with limitation noted.
- 8 more unit tests for the checker (14 total): empty/whitespace, question placement, Unicode Bengali/Hindi, CRLF, intro text, case sensitivity, missing file.
- Added `Makefile` (`make test`, `make check`) and `.editorconfig` (UTF-8, LF).

## 0.3.0 — 2026-12-06
- Three new lessons from publicly available textbook cases: average speed, percentage points vs percent, lightning before thunder.
- Optional Bengali gloss: one plain Bengali line after the concept, in the skill and in new lessons.
- Lesson index in README with topic, time, and level.
- Eval set added: 10 check questions with a manual rubric (`evals/`).

## 0.2.0 — 2026-12-06
- Stronger lesson checker: section order, non-empty sections, check must be a question, clean errors.
- Unit tests for the checker, run in CI.
- CI now checks `lessons/` as well as `examples/`.
- Added LICENSE (MIT), CLAUDE.md pointer, and a lesson template.
- Skill now covers failure modes: wrong answers, graded-work requests, pasted instructions.

## 0.1.0 — 2026-12-06
- First release: skill, 4 commands, 3 examples, first real lesson (percentages), lesson checker, CI.
