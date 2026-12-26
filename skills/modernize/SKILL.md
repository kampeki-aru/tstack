---
name: modernize
description: >-
  For getting old prs up to date. Use when asked to rebase a pr or
  "modernize".
---

# Modernize

Modernize the idea, not just the branch. A clean rebase does not prove the PR
still belongs.

You may rebase and update the PR branch with `--force-with-lease` against the head
SHA from before the rebase. Never merge, close, retarget or expand the PR, and
post no comments unless asked (`leaving-pr-comments`). Use a disposable worktree if
the checkout is dirty or in use.

## Check intent and drift

Fetch the latest base and PR head, and record the head SHA. Read the PR's goal,
reviews and full diff. Then check the commits and PRs that landed on the base
since it split off:

- Was the problem already solved or replaced?
- Did APIs, types, schemas or ownership change?
- Was the touched code deleted, moved or simplified on purpose?
- Would landing this restore old behavior or create two ways to do one thing?

## Choose before pushing

- **MODERNIZE:** the goal and shape still fit. Rebase from the recorded remote
  head, not an older local branch. Resolve conflicts to keep the PR's intent and the
  base's newer rules, check `git range-diff` and the final diff, run focused checks, and push. If a conflict reveals a design clash, choose
  again. If the push is rejected, fetch and reassess.
- **REWORK:** the goal holds but the design no longer fits. Describe the smallest
  rewrite and stop, unless the user asked for the rework.
- **CLOSE:** superseded, obsolete or not worth its cost. Give the evidence and
  stop. Age alone is not evidence.

## Report

Lead with the choice and the reason. Include the PR link, the base changes that
matter, what you pushed, check results, whether approvals were reset, and what
is left or unverified.
