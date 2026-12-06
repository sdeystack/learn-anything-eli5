# Changelog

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
