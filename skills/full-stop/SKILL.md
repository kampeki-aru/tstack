---
name: full-stop
description: Trigger this if the user says 'full stop' or 'half send', even as a closing "Full stop." that reads like emphasis.
---

# Full Stop

Do the same work as `full-send`, but stop with the PR ready for the user to merge.
Never merge it.

Read [full-send](../full-send/SKILL.md) and follow its workflow, proof rules,
review, and babysitting steps. Inherit its default `review-loop` selection.
An explicit "full stop" or "half send" request authorizes that
work without a separate "full send" request. That includes full-send's
testing permission. A "full stop" or "half send" request is the permission for the test
methods Proof needs, even when a project file says to ask first, for
example before computer use. Use those methods directly. Its merge
permission does not apply. The overrides below take precedence.

## No merging

You may commit, push, rebase, fix conflicts, and use `--force-with-lease` on
this task's branch. Never merge, enable auto-merge, enter a merge queue, push
to the default branch, bypass branch protection, or delegate those actions.

Disable existing auto-merge and remove the PR from any merge queue before
work begins; check again before each push. Report these changes. If you
cannot prevent automatic merging, report the blocker before proceeding.

## Draft on pushback

If the PR is open and the user objects to it, reports a problem or asks for
changes, mark it as a draft before you investigate or edit, so nobody merges it
meanwhile. A plain question about the diff does not count.

1. Read the live PR. If it is already merged or closed, stop and report that.
2. Put `WIP: ` in front of the title and convert the PR to a draft:
   - **GitHub:** `pull_request_update` with `ready: false` in T3 Code, otherwise
     `gh pr ready <n> --undo`.
   - **Bitbucket:** T3 Code cannot change the draft state there. Send
     `{"title": "WIP: ...", "draft": true}` with
     `bb-api PUT .../pullrequests/<n>`, then read `.draft` back.
3. Confirm that auto-merge is off and the PR is not in a merge queue.
4. If the PR did not become a draft, keep the `WIP: ` title and warn the user
   that it can still be merged.

Once the changes are pushed and the objection is resolved, restore the title and
mark the PR ready the same way, so CI and review bots run on the new head before
you stop at the gate. If you hand back with it unresolved, leave the PR as a
draft. Report each change of state.

## Stop at the gate

Use full-send's merge gate as the readiness check. Replace its merge,
post-merge, and final report steps with a handoff. Proof and review must cover the final diff;
recheck behavior changes and meaningful conflict fixes before handoff.

Fetch the target branch and check the live PR's head, base, checks, reviews,
and mergeability. Confirm it is open, not a draft unless pushback is
unresolved, and not set to merge without the user. If someone else merged it, report that instead.

- **Ready to merge:** the merge gate passes and the title has no `WIP: `. Leave the PR open and unmerged.
- **Waiting for required approval:** only human approval remains. Confirm
  that this is the actual blocker.
- **Blocked:** explain what prevents readiness, what you tried, and what is
  needed. Follow full-send's rules for asking the user. A PR with unresolved
  pushback stays a draft.

Before the handoff or a question, stop your watcher: call `unwatch_pull_request`
in T3 Code, or stop `pr-wait` or `bb-pr-wait` if you used a script.
Report the PR link, final head, verdict, proof, reviewer outcome, and remaining
risks. State whether the PR is still open and unmerged, and whether it is a
draft.
