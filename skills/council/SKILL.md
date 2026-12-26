---
name: council
description: Trigger this if the user says 'council' except for 'PR council', which uses pr-council.
---

# Council

First address open PR comments, fix known issues and run the checks. Skip fixes
to code that is being replaced.

Run three read-only delegates in parallel, one strong model from each of three
providers at high effort. Use the members the user names, otherwise the GPT
reviewer from [tstack-orchestration](../tstack-orchestration/SKILL.md) and the latest
flagships of two other providers, such as Claude Opus and Gemini Pro. If you cannot
reach three, report it instead of substituting.

For a code review, ask each for a score out of 10. Tell them to flag low-value
tests, and not to deduct points for missing permanent tests on narrow fixes when
there is proof.

## Rounds

- Check findings against the code as they arrive, but edit nothing until every
  delegate is done.
- Fix real bugs, then start a fresh round, until every delegate is satisfied.
- Never add tests or helpers just to raise a score. If review fixes make the
  change meaningfully bigger, stop and ask the user.

## Reporting

Summarize findings, disagreements and next steps in the thread. If there is a PR,
also put this table in its description, before the attribution line. Do not post a
comment for it.

```markdown
## Council review

Rounds: 2

| Delegate | Round 1 | Round 2 |
| --- | --- | --- |
| Claude Opus | 7/10 | 9/10 |
| <GPT reviewer> | 8/10 | 10/10 |
| Gemini Pro | 7/10 | 9/10 |
```

Write `no score` if a delegate gives none. Never invent one.
