---
name: babysit-pr
description: Monitor a pull request through review and CI. Use when the user asks to monitor, watch, or babysit a PR, or to merge it when green. Leave "PR council" watch requests to pr-council.
---

# Babysit PR

Many repos have AI review bots. They're helpful, even if they are not always
right.

## Waiting

Never write your own watcher, polling loop, or `sleep` loop. Use one watcher
per PR: on GitHub, `watch_pull_request` in T3 Code and `pr-wait` everywhere
else; on Bitbucket, `bb-pr-wait` everywhere (see below). Never run two on the
same PR. Every watcher on a GitHub account shares one rate limit.

Find the forge with `git remote get-url origin`.

On Windows, run either script as `python -X utf8 <absolute path>`. `bb-pr-wait` runs
`bb-api` through the Git Bash that ships with Git for Windows.

### In T3 Code: `watch_pull_request`

Handle the existing checks and comments first. Then call
`watch_pull_request` and end your turn. T3 Code wakes you with a message when
a check fails, the required checks pass, someone comments or reviews, or the
branch conflicts.

- **Only the thread that owns the PR watches it.** If you are a delegated
  child task (a reviewer, a `review-loop` round, any `delegate_task` child), never call
  `watch_pull_request`. The parent owns the PR. Do not watch PRs you are not
  working on.
- **A wake is news, not a merge decision.** Check the merge gate yourself.
- **Unwatch when you hand off.** A watched thread stays in Working and out of
  the user's inbox. When you stop (ready, blocked, or asking the user a question),
  call `unwatch_pull_request` first. A merge or close ends the watch on its
  own.
- **"Stopped watching, could not read it"** usually means GitHub's rate limit
  is used up. Run `gh api rate_limit --jq .resources.graphql` before you
  watch again. If `remaining` is near 0, wait for `reset` with one background
  command, then watch again. Never watch again in a tight loop.

### On Bitbucket: `bb-pr-wait`

T3 Code's watcher does not report approvals or a base branch that moved, and
its wakes can lag on Bitbucket, so use `scripts/bb-pr-wait` from this skill's
directory even in T3 Code. It needs `bb-api` (see the `bitbucket` skill).

```bash
bb-pr-wait <pr> [--repo workspace/slug] [--until ready|green|any-change] [--approvals N]
```

Same exit codes as `pr-wait` below. `ready` (default): every required
Bitbucket merge check passes (draft state, conflicts, builds, configured
approvals, custom checks), the PR has at least `--approvals` approvals from
people other than its author (default 1; set it from the repo's or the user's
instructions), no change request, and it is not behind its destination.
`green`: commit statuses only, though a conflict still exits 1.

In Claude Code, run it with the Monitor tool so each line wakes you. Elsewhere,
run `bb-pr-wait <pr> --until any-change` in the foreground, handle what it
reports, and run it again until it reports `[ready]`. Restart it after every push
and after handling an exit.

### Everywhere else: `pr-wait`

Wait with `scripts/pr-wait` from this skill's directory (use its absolute
path).

```bash
pr-wait <pr> [--repo owner/name] [--until ready|green|any-change]
```

It prints one line per real event. It exits 0 when the `--until` condition is
met or the PR merges, 1 when it needs you (a required check failed, conflicts,
unresolved threads, PR closed), and 2 on bad input.

- `ready` (default): required checks green, Greptile or Macroscope reviewed the
  head, and no unresolved threads. Use this to babysit.
- `green`: required checks only. Use it when the repo has no Greptile or
  Macroscope.
- `any-change`: exit on the first event.

In Claude Code, run it with the Monitor tool (`timeout_ms: 3600000`), so each
line wakes you. Without a monitor, run it as one long command. It ends on its
own.

Start it again after you push, after you handle an exit 1, and after a resume.
It remembers what it already reported, so nothing that arrived in between is
lost. If it says another pid already watches the PR, do not start a second one.
Kill the old one only if its events do not reach you.

With a watcher that wakes you (`watch_pull_request`, or a script under
Monitor): when an event needs no action, end your turn without a message. Never post or say "still waiting".

## Rate limits

On Bitbucket, `bb-api` exits non-zero on `429`: back off and retry.

### GitHub

`gh pr create`, `gh pr view`, and `gh pr checks` use GraphQL. When GraphQL is
used up, the REST limit is separate and usually still has room. Use
`gh api repos/<owner>/<repo>/pulls/<n>` to read a PR, and
`gh api repos/<owner>/<repo>/commits/<sha>/check-runs` for checks.

## Reviews

Only act on checks and comments newer than the latest push.

Before every push to the PR, run the `review-loop` skill on the new commits when
the user's instructions require a review loop, and push only after approval.
Verify every bot finding against the source before changing code.
Fix real findings and CI failures, distinguish repository failures from
infrastructure flakes, and reply with a written reason when dismissing false positives.

If the repo has `.macroscope/check-run-agents/*.md`, read those rules before you
reply to a Macroscope finding. Its findings cite them.

On Bitbucket, AI reviewers often run as a pipeline step and post through the
pipeline's account (a summary comment plus inline findings). Reply in the
finding's thread (`"parent":{"id":<id>}`), then resolve it with
`bb-api POST .../pullrequests/<n>/comments/<id>/resolve`. Such reviewers may
run only once per PR; if the repo's instructions name a pipeline that re-runs
the review, use it after substantial fixes.

CodeRabbit is advisory. Treat its findings like any other finding, but never
wait for it and never hold a merge for it.

If a review bot leaves feedback you believe is not worth addressing, reply with
a written reason and resolve the comment. Use the `leaving-pr-comments` skill
for every comment posted on the user's behalf.

Screenshots and videos help as well, when you have a way to upload them.

Keep the PR at the size the user's goal needs. Review loops tend to grow a
PR one cheap-looking fix at a time. Fix real bugs in the intended case.
Decline the rest with a written reason, and list them as follow-ups:
unneeded tests, guards for edge cases that do not matter, extra integration
or compatibility, and small performance costs. Prefer the fix that deletes or
narrows code.

## Base branch and merging

Keep an eye on changes to `main` and rebase when needed. `pr-wait` reports when
new base commits touch this PR's files, and when the PR becomes BEHIND or DIRTY.
`watch_pull_request` reports conflicts only, so check for BEHIND yourself
before you call the PR ready.
If an overlapping PR makes this one obsolete, stop monitoring, report it to the
user, and ask before closing the PR unless closure was explicitly authorized.

If nothing has changed, stay quiet rather than posting filler comments. Stop
when `pr-wait` exits 0, or in T3 Code when the merge gate passes on the latest
head. Merge only when the user explicitly requested it;
otherwise report that the PR is ready. Count required approvals as part of
ready when the repo or the user's instructions require them. On Bitbucket,
merge with `bb-api POST .../pullrequests/<n>/merge` and the `merge_strategy`
the repo uses (check its instructions and recent merged PRs). Right before a merge, run `git fetch` and
check the PR again. Never merge when it is BEHIND or DIRTY, or when base commits
that landed after the last green run touch this PR's files. Rebase, push, and
wait for green again.
