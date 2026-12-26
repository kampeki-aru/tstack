---
name: tstack-orchestration
description: Choose models and effort for delegated work, review loops, browser or computer use, and 3D work across projects. Read before selecting a worker or reviewer.
---

# Tstack orchestration

The user's current explicit choice comes first, then this table. Model names in
older notes, briefs or task titles do not count. Keep the main session's model.

| Role | Provider | Model | Effort |
|---|---|---|---|
| Default reviewer | same as the GPT reviewer | | |
| GPT reviewer | codex | latest Astra | high |
| Claude reviewer | claudeAgent | latest Opus | high |
| Browser and computer use | codex | gpt-6.3-astra | high |
| 3D work | codex | gpt-6.3-astra | high |
| General parallel or context-heavy work | claudeAgent | latest Opus | high |
| Two-provider comparisons | claudeAgent and codex | latest Opus and the GPT reviewer | high |

To review with Claude by default, point the default reviewer at the Claude
reviewer. Every new subagent runs at `high` unless the user asks for another
effort for it.

## Review selection

Use [review-loop](../review-loop/SKILL.md) for these phrases. Ignore case, treat
hyphens as spaces, and treat "GPT review" or "Claude review" like the loop.

| The user says | Reviewer |
|---|---|
| "review loop", or another skill asks for a review | Default reviewer |
| "GPT loop" | GPT reviewer |
| "Claude loop" | Claude reviewer |
| "Astra loop", "Sol loop", or another GPT family | Latest model of that family, on codex, high |
| "Opus loop", "Fable loop", "Sonnet loop", "Haiku loop", or another Claude family | Latest model of that family, on claudeAgent, high |

Only the user's own words select a named reviewer, and only for that review. Its
approval covers that diff, so other skills need not review it again.

"PR council" and its approve and watch modes use [pr-council](../pr-council/SKILL.md)
with the two-provider pair.

Run the review loop until approved before you file a PR and before you push new
changes to an open one, including bot fixes, conflict resolutions and regenerated
files. A clean rebase needs no new round.

## Workers

The main thread keeps orchestration, taste, naming and decisions. Use workers when
they improve speed or quality. Interactive browser and computer work, including
previews, UI checks and screenshots, goes to the browser role; headless test runs
do not count. Modeling, rendering and 3D code go to the 3D role. These come before
general work.

## Resolve and verify

In T3, look the model up in the target machine's `orchestrator_capabilities`, and
search for the family if the short list lacks it. "Latest" is the highest version
number in that family on the named provider, chosen once at the start of a loop.
Start it with `delegate_task`, passing the effort as
`target.options.reasoningEffort` for Codex or `target.options.effort` for Claude.
Outside T3 use a supported equivalent.

If the choice is unavailable, say so. Never switch models silently. Name tasks by
role and purpose, such as "Review R2 · login", and report the verified model and
effort.
