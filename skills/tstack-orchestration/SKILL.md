---
name: tstack-orchestration
description: Choose models and effort for delegated work, review loops, browser or computer use, and 3D work across projects. Read before selecting a worker or reviewer.
---

# Tstack orchestration

Use this table for new tasks across projects. Follow the user's current explicit
selection first. Project instructions define the work and acceptance criteria.
Older model names in project notes, generated briefs, task titles and previous
runs have no effect on routing. Keep the main session's selected model.

Start every new subagent at `high` effort unless the user's current prompt
specifies another effort for that subagent. A different effort on the main
thread alone does not change this default.

| Role | Provider | Model | Effort |
|---|---|---|---|
| Default reviewer | codex | gpt-6.3-astra | high |
| GPT reviewer | codex | gpt-6.3-astra | high |
| Sol reviewer | codex | latest available Sol | high |
| Browser and computer use | codex | gpt-6.3-astra | high |
| 3D work | codex | gpt-6.3-astra | high |
| General parallel or context-heavy work | claudeAgent | latest available Opus | high |
| Two-provider comparisons | claudeAgent and codex | latest available Opus and the GPT reviewer | high |

## Review selection

For "PR council" on an existing PR, use [pr-council](../pr-council/SKILL.md).
All three modes select the two-provider comparison pair. Keep "PR council
approve" and "PR council watch" in that skill.

For iterative reviews use the [review-loop skill](../review-loop/SKILL.md).
Match requests case insensitively, treating spaces and hyphens alike. Only an explicit
request from the user selects a named reviewer for that loop.

- **Review loop**, unqualified reviews through this skill, and reviews requested
  by another skill use the **default reviewer**.
- **GPT loop** uses the **GPT reviewer** independently of the default reviewer.
- **Sol loop** uses the **Sol reviewer**. Resolve the latest available version
  anew at the start of each loop. Keep the choice for all of its rounds.

A named loop affects only that review. It does not change other roles or later
defaults. When a user explicitly requests a named loop as part of a larger
workflow, its approval covers that same diff. Do not repeat the review just
because another skill checks for approval.

Before filing a PR and before pushing new changes to an open PR, run the
review loop until approved. Include bot fixes, conflict resolutions, test fixes
and regenerated files. A clean rebase alone needs no new round.

## Worker selection

The main thread handles orchestration, taste, naming and decisions. Use workers
when they improve speed or quality. Delegate interactive browser and computer
work, including previews, UI checks and screenshots, to the browser role.
Headless test runs alone do not count as computer use. Use the 3D role for
modeling, rendering, Blender, scene geometry and 3D code such as Three.js.
Specialized roles take priority over general work. Use the comparison pair
only for tasks that explicitly call for two independent providers.

## Resolve and verify

In T3, use the target machine's `orchestrator_capabilities` catalog before
delegating. Search the requested family if the short list is insufficient.
For a latest-family choice, select the highest available numeric version in
that family on the specified provider. A search for a different family says
nothing about availability. Use `delegate_task` with the selected provider
and model. Pass the resolved effort explicitly in
`target.options.reasoningEffort` for Codex or
`target.options.effort` for Claude. Outside T3 use a supported equivalent.
If the selection cannot be honored, report the specific issue without silently
switching models. Name tasks by role and purpose, e.g. "Review R2 · login".
Report the verified model and effort separately from the task name.
