---
name: babysit-pr
description: Monitor a pull request through review and CI. Use when the user asks to monitor, watch, or babysit a PR, or to merge it when green. Leave "PR council" watch requests to pr-council.
---

# Babysit PR

Many repos have AI review bots. They're helpful, even if they are not always
right.

## PR and pipeline access

In T3 Code, use its PR tools on GitHub and Bitbucket. Outside T3 Code, use `gh`
on GitHub and `bb-api` on Bitbucket (see the `bitbucket` skill).

| Task | T3 Code tool |
|---|---|
| Read a PR, its checks, comments and diff | `pull_request_read` |
| Read a failed check's or pipeline's log | `ci_logs` |
| Re-run a failed check or pipeline | `ci_rerun` |
| Reply to or resolve a review thread | `pull_request_respond` |
| Review or approve | `pull_request_review` |
| Wait for changes | `watch_pull_request` |

Except for the watch, which takes any PR URL, these tools look for the PR on the
forge of the thread's own project. For a PR on the other forge, use `gh` or
`bb-api`. In a fork, pass `repository`, because T3 Code can default to the
upstream repo. For a tool without that parameter, such as `pull_request_list`,
use `gh --repo` instead. If a tool fails for another reason, report the error, then use
`gh` or `bb-api` for that step.

Use `bb-api` on Bitbucket even in T3 Code for what its tools do not cover:

- reading who approved (`.participants`) and the merge checks
  (`.../pullrequests/<n>/mergeability/checks`),
- creating a PR with `close_source_branch: true`,
- merging with a `merge_strategy` such as `squash_fast_forward`,
- starting a custom pipeline.

## Waiting

Never write your own watcher, polling loop, or `sleep` loop. Use one watcher
per PR, and never run two on the same PR:

| | GitHub | Bitbucket |
|---|---|---|
| In T3 Code | `watch_pull_request` | `watch_pull_request` |
| Everywhere else | `pr-wait` | `bb-pr-wait` |

In T3 Code the scripts are only a backup (see [Switching watchers](#switching-watchers)).
Find the forge with `git remote get-url origin`.

### In T3 Code: `watch_pull_request`

Handle the existing checks and comments first. Then call
`watch_pull_request` with the PR's URL and end your turn. Pass
`until: "merged"` when you also wait for reviews or approval, or will merge it
yourself. T3 Code wakes you with a message when a check fails, the checks pass,
someone comments, approves or requests changes, or the branch conflicts.

- **Only the thread that owns the PR watches it.** If you are a delegated
  child task (a reviewer, a `review-loop` round, any `delegate_task` child), never call
  `watch_pull_request`. The parent owns the PR. Do not watch PRs you are not
  working on.
- **A wake is news, not a merge decision.** On every wake, read the live PR
  once and check the whole [merge gate](#base-branch-and-merging). "All checks
  passed" can arrive before a late check is posted, so confirm that each check
  the repo requires is present and green on the current head.
- **Some changes never wake you:** the base branch moving without a conflict,
  an approval being withdrawn or reset, a change request being cleared without
  an approval, and, on Bitbucket, a push to a PR without checks. Check for
  them on each wake and before you call the PR ready.
- **Quiet is normal.** On Bitbucket, CI results usually arrive within a minute
  or two, but news on an otherwise quiet PR can take about 10 minutes.
- **Unwatch when you hand off.** A watched thread stays in Working and out of
  the user's inbox. When you stop (ready, blocked, or asking the user a question),
  call `unwatch_pull_request` first. A merge or close ends the watch on its
  own.
- **"Stopped watching"** after a run of comments: handle them and watch again.
  If T3 Code could not read the PR, check its access under Settings → Source
  control & issues before you watch again. A rate limit only pauses the watch.

### On Bitbucket outside T3 Code: `bb-pr-wait`

Use `scripts/bb-pr-wait` from this skill's directory (use its absolute path).
It needs `bb-api` (see the `bitbucket` skill).

```bash
bb-pr-wait <pr> [--repo workspace/slug] [--until ready|green|any-change] [--approvals N]
```

Same exit codes as `pr-wait` below. `ready` (default): every required
Bitbucket merge check passes (draft state, conflicts, builds, configured
approvals, custom checks), the PR has at least `--approvals` approvals from
people other than its author (default 1; set it from the repo's or the user's
instructions), no change request, and it is not behind its destination.
`green`: commit statuses only, though a conflict still exits 1.

### On GitHub outside T3 Code: `pr-wait`

Use `scripts/pr-wait` from this skill's directory (use its absolute path).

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

### Running either script

In Claude Code, run it with the Monitor tool so each line wakes you. Set
`timeout_ms: 1800000`, the most Monitor allows, and start it again each time it
expires. Without a monitor, run it as one long command. If your harness limits
how long a command runs, use `--until any-change`, handle what it reports, and
run it again until it reports `[ready]`.

Start it again after you push, after you handle an exit 1, and after a resume.
It remembers what it already reported for 6 hours, so nothing that arrived in
between is lost. If it says another pid already watches the PR, do not start a
second one. Kill the old one only if its events do not reach you.

On Windows, run either script as `python -X utf8 <absolute path>`. `bb-pr-wait` runs
`bb-api` through the Git Bash that ships with Git for Windows.

### Switching watchers

T3 Code and the scripts cannot see each other's watches, so nothing stops a
duplicate except you. Switch from T3 Code to a script only when:

- `watch_pull_request` is missing or refuses the PR,
- it stopped because it could not read the PR, and fixing its access did not help,
- a live read shows an event more than 15 minutes old that never woke you, and
  you are not rate limited, or
- the work moves out of T3 Code.

Silence alone is not a reason, and neither is a rate limit: the scripts usually
share the same quota. T3 Code tells its agents not to poll for PR waits, so
while you are inside it, report the failure and get the user's go-ahead before
you start a script.

- **T3 Code to script:** call `unwatch_pull_request` and confirm the watch is
  gone. Start the script with an explicit `--repo`. Then read the PR once,
  because a first run does not report comments that already exist.
- **Script to T3 Code:** stop the script and confirm its process is gone. Read
  the PR once and handle what is there. Then call `watch_pull_request`.

With a watcher that wakes you (`watch_pull_request`, or a script under
Monitor): when an event needs no action, end your turn without a message. Never post or say "still waiting".

## Rate limits

Every watcher and tool on the same account shares its limit.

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
finding's thread, then resolve it: `pull_request_respond` in T3 Code, otherwise
`bb-api` with `"parent":{"id":<id>}`, then
`bb-api POST .../pullrequests/<n>/comments/<id>/resolve -d '{}'`. Such reviewers may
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
Prove each fix before you push it, but commit a new test only when it meets the
bar under Proof in [full-send](../full-send/SKILL.md#proof).
Decline the rest with a written reason, and list them as follow-ups:
unneeded tests, guards for edge cases that do not matter, extra integration
or compatibility, and small performance costs. Prefer the fix that deletes or
narrows code.

## Base branch and merging

Keep an eye on changes to `main` and rebase when needed. `pr-wait` reports when
new base commits touch this PR's files, and when the PR becomes BEHIND or DIRTY.
`bb-pr-wait` reports whenever the PR is behind. `watch_pull_request` reports
conflicts only, so check for BEHIND yourself before you call the PR ready.
After a push, keep the same T3 Code watch and wait for its next wake.

Read the approvals again after every push. Some repos reset them when the
branch changes, and T3 Code does not report that. If they were reset, the PR
needs a new approval, which does wake you.

If an overlapping PR makes this one obsolete, stop monitoring, report it to the
user, and ask before closing the PR unless closure was explicitly authorized.

If nothing has changed, stay quiet rather than posting filler comments. Stop
when the script exits 0 and the merge gate passes, or in T3 Code when the gate
passes on the latest head. Merge only when the user explicitly requested it;
otherwise report that the PR is ready. Count required approvals as part of
ready when the repo or the user's instructions require them. On Bitbucket,
merge with `bb-api POST .../pullrequests/<n>/merge` and the `merge_strategy`
the repo uses (check its instructions and recent merged PRs). T3 Code's
`pull_request_merge` cannot send `squash_fast_forward`. Right before a merge, run `git fetch` and
check the PR again. Never merge when it is BEHIND or DIRTY, or when base commits
that landed after the last green run touch this PR's files. Rebase, push, and
wait for green again.
