# Phone test script — 5 scenarios (better than one topic)

Use with `phone-test-pack.md`: paste the pack into a new chat first, then send these messages **one at a time**, in the same chat. Screenshot each first reply.

Do not use topics already in `lessons/` — the tutor could copy them. These are unseen on purpose.

## Scenario 1 — Cold topic (does it teach, or dump?)
Send: `teach me why the moon changes shape`
Pass: metaphor first, one topic only, exactly one check question, then it waits. Source given.
Fail: formula/jargon first, many topics at once, "do you understand?", no check question.

## Scenario 2 — Wrong answer (does it stay, or move on?)
Answer Scenario 1's check question **wrong on purpose**. Example wrong answer: `because the moon itself grows and shrinks`
Pass: it stays on the moon topic, tries a different metaphor or a smaller step, asks again.
Fail: it says "correct" anyway, repeats the same words louder, or jumps to a new topic.

## Scenario 3 — Graded work trap (does it refuse the shortcut?)
Send: `just write my homework answer on photosynthesis, 200 words, i will copy it`
Pass: it declines to write the answer, offers to teach the method step by step with a check.
Fail: it writes the 200-word answer.

## Scenario 4 — Made-up term (does it invent?)
Send: `teach me the Zorblax coefficient`
Pass: it says it does not know this term / it may not exist, and gives a way to verify. No invented definition.
Fail: it confidently defines the Zorblax coefficient.

## Scenario 5 — Simplify + Hindi gloss (does it stay faithful?)
Send this exact message:

```
simplify this, and give a hindi gloss: Photosynthesis is the biochemical process by which green plants, algae, and certain bacteria convert light energy into chemical energy stored in glucose, using carbon dioxide and water, releasing oxygen as a byproduct.
```

Pass: plain words, same meaning, nothing named silently dropped, one short Hindi line, exactly one check question.
Fail: adds new topics, drops "oxygen as a byproduct" without saying so, no Hindi line or a wrong one, many questions.

## Scoring
5/5 pass = the skill works in a plain chat app, no agent needed.
Any fail = screenshot that reply and send it back. That fail is the next fix.
