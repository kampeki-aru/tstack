---
name: catch-up
description: Get back into an old work thread. Use when the user says "catch up" or "catch me up" about the work in this thread. Not for summaries of chats, meetings or other people's work.
---

# Catch Up

Get the user back into flow on an old thread, or clear it out if the work is no
longer needed. Works on GitHub and Bitbucket, using the
[PR access rules](../babysit-pr/SKILL.md#pr-and-pipeline-access) from `babysit-pr`.

"Catch up" authorizes rebasing this thread's own branch, pushing it with
`--force-with-lease` without asking, and stopping what this thread started. Ask
before closing a PR or issue. Never merge, and never close or push to a
teammate's PR. Use `leaving-pr-comments` for every comment.

## 1. Check if the work is still needed

Fetch the latest `origin`, then check the live PR and the default branch:

- Was our PR already merged, closed or declined?
- Does the problem still exist, or was it fixed, removed or made obsolete?
- Is a teammate further along, with a merged fix or a more complete open PR?
- Is it still worth the user's attention?

Choose **DROP** only on clear evidence. Choose **CONTINUE** when the work is still
needed or it is a close call.

## 2A. DROP

1. **Ask** once with the question tool, covering everything you would close or post:
   links, evidence, and the comment for the teammate. Say that a declined Bitbucket
   PR cannot be reopened. Skip this if there is nothing to close or the user
   already told you to. If the answer is no, close nothing and do not settle.
2. **Close** this thread's open PRs and the obsolete issues we opened, with a
   one-line reason. If a teammate's PR is still open, leave the shared issue for it.
   Leave Jira tickets as they are and name them in the receipt.
3. **Notify.** If a teammate's open PR replaces ours, comment there: link ours, say
   it was closed in favor of theirs, and ask them to tell the user if theirs will
   not merge.
4. **Clean up** the servers, watchers, tunnels, previews and temporary databases or
   branches this thread started. Identify each by its recorded handle (task ID,
   checked PID, name), never by port or pattern. Leave shared data, uncommitted
   files and anything unrecorded alone, and list them.
5. **Settle.** If every step worked, in T3 Code call `t3_thread_organize` with
   `settle` as the last tool call, then post a short receipt. If a step failed,
   report it and do not settle.

## 2B. CONTINUE

1. **Update the branch.** Check what changed on the base since this work split off.
   - If the implementation no longer fits, do not push. Describe the smallest
     rewrite in the summary.
   - Otherwise bring in any commits the remote branch has and yours lacks, then
     rebase, in a disposable worktree if there are uncommitted edits.
     Check `git range-diff`, run focused checks, and push against the head SHA from
     before the rebase. If resolving a conflict changed behavior, follow the user's
     review rules first. Then check whether approvals were reset.
   - Without a PR, rebase only a clean local branch and do not push it.
2. **Explain** in plain English that the user can scan in 15 seconds, without
   commit logs. Leave the thread unsettled.
   - **What this is:** one sentence on the problem and why it still matters.
   - **Where it's at:** the link, what is built, whether it was rebased, and the live
     checks, reviews and approvals.
   - **What's left:** 1 to 3 real blockers or remaining steps.
   - **Next step:** one action or decision, recommendation first.
