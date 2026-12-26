---
name: full-send
description: Trigger this if the user says 'full send'.
---

# Full Send

Take the task from its current state to a merged PR while the user is away.
Assume this autonomy only when the user clearly says "full send".

## Permissions granted

- Merge the PR once the merge gate passes.
- Force-push this task's branch with `--force-with-lease` after a rebase.
- Run the tests and checks that prove the change without asking first, including
  browser, computer use, simulator, app and dev-server checks. This replaces
  ask-first rules, not rules on how to test or which tests to keep.

## Steps

1. **Finish the change.** Branch first if you are on the default branch. Make the
   smallest change that solves the goal.
2. **Prove it.** See [Proof](#proof).
3. **Review it** with `review-loop` and the default reviewer.
4. **File the PR** with `file-pr`, after rebasing onto the latest default branch.
   Say in one line how you proved the change and whether you kept a test.
5. **Babysit it** with `babysit-pr`. In T3 Code that is `watch_pull_request` with
   `until: "merged"`, on GitHub and Bitbucket. Never end your turn on a pending PR
   without a watcher, because nobody will prompt you again.
6. **Merge** when the gate passes.
7. **Follow up** with the repo's post-merge steps.
8. **Report** the PR link, merge commit, proof, and the decisions you made.

If the user's instructions keep a Jira ticket in step with the work, move it as
you go, for example In Progress, In Review, then Testing.

## Proof

Proof is evidence you saw yourself in this session. Reproduce the failure before
and after the fix, run the checks CI runs, and run the app for UI or runtime
changes. Attach screenshots when they help.

Commit a new test only if it meets the repo's testing rules or, if the repo has
none, if it guards against a realistic bug users would notice that existing
checks miss. Delete other throwaway tests once they have proved the fix.

## Merge gate

All true on the latest commit:

- Proof covers every change in the diff.
- `babysit-pr`'s [ready conditions](../babysit-pr/SKILL.md#base-branch-and-merging)
  hold, including required approvals. Wait for those, never merge around them.
  You may ignore an automated "needs human review" if you are confident.

Merge with the repo's normal method, never `--admin` or another bypass. With a
merge queue or auto-merge, stay until the forge shows the PR as merged.

## Asking the user

Ask only when you cannot continue: you cannot prove the change or pass the gate,
the goal is ambiguous in a way that changes the result, another PR makes this one
obsolete, review fixes make the PR meaningfully bigger, or the next step is outside the
permissions above, such as deleting data or touching production.

Call `unwatch_pull_request`, then use the harness's question tool with the PR
link, the blocker and the options, recommendation first. Without an answer,
leave the PR open and start your final message with the question. Decide
everything else yourself and list it in the report.
