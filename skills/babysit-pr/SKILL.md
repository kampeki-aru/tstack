---
name: babysit-pr
description: Monitor a pull request through review and CI. Use when the user asks to monitor, watch, or babysit a PR, or to merge it when green. Leave "PR council" watch requests to pr-council.
---

# Babysit PR

## PR and pipeline access

In T3 Code use its tools on GitHub and Bitbucket: `pull_request_read`,
`ci_logs`, `ci_rerun`, `pull_request_respond`, `pull_request_review` and
`watch_pull_request`. Elsewhere use `gh` on GitHub and `bb-api` on Bitbucket
(see the `bitbucket` skill).

- Except for the watch, T3's tools only reach the forge of the thread's own
  project. Use `gh` or `bb-api` for the other one.
- In a fork, pass `repository` and check the PR's URL. Without a
  `gh repo set-default`, T3 uses the upstream repo.
- If a tool fails, report the error, then use `gh` or `bb-api` for that step.
- On Bitbucket always use `bb-api` to read who approved (`.participants`) and the
  merge checks (`.../pullrequests/<n>/mergeability/checks`), create a PR with
  `close_source_branch: true`, merge with a `merge_strategy`, or start a custom
  pipeline.

## Waiting

Never write your own polling or `sleep` loop. Use one watcher per PR, only in the
thread that owns it, never in a delegated child.

**In T3 Code**, on both forges: handle current checks and comments first, call
`watch_pull_request` with the PR's URL, and end your turn. Add `until: "merged"`
if you also wait for approval or will merge it yourself.

- On every wake, read the live PR and check the whole
  [merge gate](#base-branch-and-merging). "Checks passed" can arrive before a
  late check is posted.
- These never wake you, so check them yourself: the base branch moving without a
  conflict, an approval being reset or withdrawn, a change request cleared
  without an approval, and a push to a Bitbucket PR without checks.
- News on a quiet Bitbucket PR can take about 10 minutes.
- If the watch stops, handle the comments that stopped it, or fix T3's access
  under Settings → Source control & issues, then watch again.
- Call `unwatch_pull_request` before you hand off or ask the user a question.

**Outside T3 Code**, use the script described in
[wait-scripts.md](wait-scripts.md). It is also the backup when T3's watch does
not work, but get the user's go-ahead first.

If an event needs no action, end your turn silently. Never post "still waiting".

## Reviews and CI

- Act only on checks and comments newer than the latest push. Check every bot
  finding against the code first, and separate real failures from flakes.
- Fix real bugs in the intended case and prove each fix. Commit a new test only
  if it meets the bar in [full-send](../full-send/SKILL.md#proof). Prefer deleting
  or narrowing code.
- Decline false positives and low-value requests with a written reason, resolve
  the thread, and list them as follow-ups. Use `leaving-pr-comments`.
- If review fixes make the PR meaningfully bigger, stop and ask the user.
- When the user's instructions require a review loop, run `review-loop` on new
  commits before each push.
- Read `.macroscope/check-run-agents/*.md`, if present, before replying to
  Macroscope. CodeRabbit is advisory: never wait for it.
- On Bitbucket, AI reviews often come from a pipeline that runs once per PR.
  Without T3, reply with `"parent":{"id":<id>}` and resolve with
  `bb-api POST .../comments/<id>/resolve -d '{}'`. After substantial fixes,
  re-run the review if the repo's instructions name a pipeline for it.

## Base branch and merging

The PR is ready when all of this is true on the latest commit: required checks
are green, review bots have finished (except CodeRabbit), findings are fixed or
answered, no change request is open, required approvals are in, and it is
mergeable and up to date with its base.

- Run `git fetch` before you call it ready or merge. Rebase if it is behind or
  conflicts, or if new base commits touch its files. Then wait for green again.
- Read the approvals again after every push. Some repos reset them.
- Merge only if the user asked, with the method the repo uses. On Bitbucket use
  `bb-api POST .../pullrequests/<n>/merge` with its `merge_strategy`, because T3
  cannot send `squash_fast_forward`. Otherwise report that it is ready.
- Move the Jira ticket after the merge if the user's instructions say so.
- If another PR makes this one obsolete, stop watching, report it, and ask
  before closing.
