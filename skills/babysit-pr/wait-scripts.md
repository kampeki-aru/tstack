# Wait scripts

For PRs outside T3 Code, or as a backup when its watch does not work. Run the
scripts from this skill's `scripts` directory by absolute path.

```bash
pr-wait <pr> [--repo owner/name] [--until ready|green|any-change]                          # GitHub
bb-pr-wait <pr> [--repo workspace/slug] [--until ready|green|any-change] [--approvals N]   # Bitbucket
```

Each prints one line per event. Exit 0: the condition is met or the PR merged.
Exit 1: it needs you. Exit 2: bad input.

- `ready` (default): on GitHub, required checks are green, Greptile or Macroscope
  reviewed the head, and no thread is unresolved. On Bitbucket, all
  commit statuses are green, required merge checks pass, the PR has `--approvals`
  approvals from others, no change request is open, and it is not behind. Set
  `--approvals` to what the repo or user requires, including 0 (default 1).
- `green`: checks only. Use it on GitHub repos without Greptile or Macroscope.
- `any-change`: exit on the first event.

With `--until any-change`, `--reviewed-head <sha>` also reports a push made after that commit, even without
checks. `pr-council` uses it.

## Running one

- In Claude Code, run it with Monitor and `timeout_ms: 1800000` (the maximum),
  and restart it when that expires. Without a monitor, run one long command. If
  your harness limits command time, repeat `--until any-change` and check the
  [ready conditions](SKILL.md#base-branch-and-merging) yourself after each run.
  GitHub's script never prints `[ready]` in that mode.
- Restart it after a push, an exit 1, or a resume. It remembers what it reported
  for 6 hours.
- If another pid already watches the PR, do not start a second one. Kill the old
  one only if its events do not reach you.
- On Windows, run `python -X utf8 <absolute path>`.

## Switching to or from T3 Code

T3 Code and the scripts cannot see each other's watches. Switch to a script only
when `watch_pull_request` is missing, refuses the PR or still cannot read it, or
when an event more than 15 minutes old never woke you. Silence or a rate limit
alone is no reason. Ask the user first.

- **To a script:** call `unwatch_pull_request`, start the script with `--repo`,
  then read the PR once. A first run does not report existing comments.
- **To T3 Code:** stop the script, confirm its process is gone, read the PR once,
  then call `watch_pull_request`.

## Rate limits

All tools on one account share its limit. On Bitbucket, back off on `429`. On
GitHub, when GraphQL runs out, REST usually still works:
`gh api repos/<owner>/<repo>/pulls/<n>` and `.../commits/<sha>/check-runs`.
