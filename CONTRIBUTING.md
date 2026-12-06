# Contributing

Welcome. The best contribution is a lesson that helped a real learner.

1. Copy `templates/lesson-template.md` to a new file under `examples/` (short) or `lessons/` (full, from real learning), with all five sections: Metaphor, Concept, Step, Check, Source — in that order.
2. Run `python3 tools/check_lesson.py your-lesson.md` and `python3 -m unittest discover -s tests -v` — both must pass.
3. Keep words simple and the idea true. One topic per lesson.
4. No personal data, no copied textbook text. Your own words, your own metaphor.
5. Open a pull request. Say who the lesson helped and what confused them before.
