---
name: catch-up
description: Get back into an old work thread. Use when the user says "catch up" or "catch me up" about the work in this thread. Not for summaries of chats, meetings or other people's work.
---

# Catch Up

Get the user back into flow on an old thread with minimal effort, or clear it
out if the work is no longer needed.

A "catch up" request authorizes rebasing this thread's own branch, pushing it
with `--force-with-lease`, and stopping what this thread started. Do not ask
before that push. It does not authorize closing a PR or issue: ask first, as
described in 2A. Never merge, and never close or push to a teammate's PR.

This works on GitHub and Bitbucket. Follow the PR access rules in
[babysit-pr](../babysit-pr/SKILL.md#pr-and-pipeline-access), and use
`leaving-pr-comments` for every comment.

## 1. Check if the work is still needed

Fetch the latest `origin`, then check the live PR and the current default
branch:

- Was our PR already merged, closed or declined?
- Does the problem still exist on the default branch, or was it fixed, removed
  or made obsolete by a newer design?
- Is a teammate already further along, with a merged fix or a more complete
  open PR?
- Is it still worth the user's attention?

Choose **DROP** only when the evidence is clear. Choose **CONTINUE** when the
work is still needed or it is a close call.

## 2A. DROP: ask, close, notify, clean up, settle

1. **Ask before closing.** Use the harness's question tool once for everything
   to be closed or posted: the PR and issue links, the evidence that they are
   no longer needed, and the comment for the teammate, if any. On Bitbucket,
   say that a declined PR cannot be reopened. Skip the question if there is
   nothing to close, or the user already told you to close it. If the user
   says no, close nothing and leave the thread unsettled.
2. **Close.** Close this thread's open PRs and the obsolete issues we opened,
   with a one-line reason. On Bitbucket that means declining the PR. If a
   teammate's PR is still open, leave the shared issue open for it. Leave
   tracker tickets such as Jira as they are and name them in the receipt.
3. **Notify.** If ours was closed in favor of a teammate's open PR, comment
   there: link ours, say it was closed in favor of theirs, and ask them to tell
   the user if theirs will not merge.
4. **Clean up.** Stop what this thread started: dev servers, watchers, tunnels,
   previews, temporary databases and branches. Identify each by its recorded
   handle (task ID, PID after checking its command line, database or branch
   name), never by port, process name or pattern. Leave shared data, uncommitted
   files and anything without a recorded handle alone, and list them. In T3
   Code, call `unwatch_pull_request` if a watch is on.
5. **Settle.** If every step succeeded, post a brief receipt. In T3 Code, call
   `t3_thread_organize` with `settle` as your last tool call before it. If a
   step failed, report it and leave the thread unsettled.

## 2B. CONTINUE: update and explain

1. **Update the branch.**
   - Read what changed on the base branch since this work split off: APIs,
     rules the code relies on, and deleted or moved paths. A clean rebase does
     not prove that the change still fits.
   - If the goal still holds but the implementation no longer fits, do not
     push. Describe the smallest rewrite in the summary.
   - Otherwise rebase onto the latest base. Use a disposable worktree if the
     active one has uncommitted edits. Check the result with `git range-diff`,
     run the focused checks for the touched area, and push with
     `--force-with-lease` against the head SHA from before the rebase.
   - If resolving a conflict changed behavior, follow the user's review rules
     before pushing.
   - Without a PR, rebase only a clean local branch and do not push it. Leave
     uncommitted edits alone.
   - After a push, read the approvals again. Some repos reset them.
2. **Explain.** Leave the thread unsettled. Write in plain English that the user
   can scan in 15 seconds, without commit logs or a tour of the diff:
   - **What this is:** one sentence on the problem and why it still matters.
   - **Where it's at:** the PR or issue link, what is built, whether it was
     rebased, and the live checks, reviews and approvals.
   - **What's left:** 1 to 3 bullets with real blockers or remaining work.
   - **Next step:** one action or one decision, with your recommendation first.
