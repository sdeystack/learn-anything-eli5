# Learn Anything ELI5

[![CI](https://github.com/sdeystack/learn-anything-eli5/actions/workflows/ci.yml/badge.svg)](https://github.com/sdeystack/learn-anything-eli5/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/sdeystack/learn-anything-eli5)](https://github.com/sdeystack/learn-anything-eli5/releases)

**Testing on a phone? Start here: [Test this on your phone](docs/test-on-your-phone.md)** — 5 minutes, no install, any AI chat app.

I learn hard things slowly. Long explanations lose me.

What works for me is simple: a small metaphor first, then one step, then a check question. If I cannot answer the check in my own words, we do not move on.

This repo turns that into a repeatable way to learn with an AI agent. It helped me pass a certification and build real projects. I am sharing it so it can help someone else too.

## How it works

1. **Metaphor** — a picture from daily life. No jargon yet.
2. **Concept** — the real idea, in plain words.
3. **Step** — one small thing to do or notice.
4. **Check** — one question. Answer in your own words.
5. **Source** — where the fact came from, so you can verify it.

One topic at a time. No dumping ten topics at once.

## Commands

- `/teach <topic>` — teach me one topic, metaphor first
- `/simplify` — paste dense text, get a plain version of one topic at a time
- `/quiz` — questions only on what we just learned
- `/plan` — a study plan that fits the hours I actually have

## Honest limits

- This does not do your graded work for you. It teaches, then checks.
- If a fact is uncertain, it says so. It does not invent.
- Simple words, yes. Simplified ideas, no. The real idea stays.

## Try it

**On your phone?** No install needed — see [Test this on your phone](docs/test-on-your-phone.md) (5 minutes, any AI chat app).

**30-second start, any AI chat:** paste the contents of `skills/learn-anything/SKILL.md` into your chat, then ask:

```
teach me percentage increase
```

**With Claude Code:** open this folder and run:

```
/teach percentage increase
```

Either way you get a metaphor, a concept, a step, and one check question. Answer it in your own words. That is the whole method.

**Write your own lesson:** copy `templates/lesson-template.md`, fill the five sections, then run:

```
python3 tools/check_lesson.py your-lesson.md
```

No installs needed. Python standard library only.

## Lessons

| Lesson | Topic | Time | Level |
|---|---|---|---|
| [Percentages — my first real lesson](lessons/01-percentages-my-first-lesson.md) | Maths | 5 min | Beginner |
| [Average speed — why 60 and 40 do not make 50](lessons/02-average-speed.md) | Maths | 5 min | Beginner |
| [Percentage points vs percent](lessons/03-percentage-points-vs-percent.md) | Maths / finance | 5 min | Beginner |
| [Why we see lightning before we hear thunder](lessons/04-lightning-before-thunder.md) | Science | 5 min | Beginner |

Lessons 02–04 use publicly available textbook cases. Lessons include optional one-line Bengali and Hindi glosses after the concept.

## Examples (short versions)

- [Percentage increase](examples/01-percent-increase.md)
- [Averages](examples/02-averages.md)
- [How RAG works — the librarian](examples/03-rag-librarian.md)

## Evals

Want to test whether a tutor actually checks instead of dumping? See [evals/](evals/README.md) — 10 questions, a simple rubric, 10 minutes, no software. First run: [7/7 pass, 2026-12-06](evals/results-2026-12-06.md).

## License

MIT. Use it, fork it, make it yours.
