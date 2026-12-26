---
name: full-stop
description: Trigger this if the user says 'full stop' or 'half send', even as a closing "Full stop." that reads like emphasis.
---

# Full Stop

Do the same work as [full-send](../full-send/SKILL.md), with the same testing
permission, but stop when the PR is ready for the user to merge.

**Never merge**, enable auto-merge, enter a merge queue, push to the default
branch, or delegate any of that. Turn off existing auto-merge and leave any merge
queue before you start and before each push. If you cannot, report it first.

## Steps

1. Follow full-send's steps 1 to 5, including the review loop and Jira updates up
   to In Review.
2. When its merge gate passes, confirm on the live PR that it is open, not a
   draft or `WIP:`, and not set to merge by itself.
3. Stop your watcher and hand off.

## Draft on pushback

If the PR is open and the user objects to it, reports a problem or asks for
changes, make it a draft before you investigate or edit. A plain question about
the diff does not count.

1. If it is already merged or closed, stop and report that.
2. Put `WIP: ` in front of the title and convert it to a draft:
   - **GitHub:** `pull_request_update` with `ready: false` in T3 Code, otherwise
     `gh pr ready <n> --undo`.
   - **Bitbucket:** send `{"title": "WIP: ...", "draft": true}` with
     `bb-api PUT .../pullrequests/<n>` and read `.draft` back, because T3 Code
     cannot change it there.
3. If it did not become a draft, keep the `WIP: ` title and warn the user that it
   can still be merged.

When the changes are pushed and the objection is resolved, restore the title and
mark it ready, so CI and review bots run before you stop at the gate. If it is
unresolved, leave it as a draft.

## Handoff

Report the PR link, head SHA, state (ready, waiting for approval, or blocked and
why), proof, review outcome and risks. Say that the PR is open and unmerged, and
whether it is a draft.
