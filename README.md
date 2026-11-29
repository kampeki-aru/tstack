# tstack

The agent skills I use every day, cleaned up so anyone can use them. They work
in Claude Code and Codex. Some use [T3 Code](https://github.com/pingdotgg/t3code)
features when they are available and fall back to native tools when they are
not.

## This fork

A personal copy of [t3dotgg/tstack](https://github.com/t3dotgg/tstack), tracked as
`upstream`. Changes from upstream:

- Bitbucket Cloud support next to GitHub: the skills read
  `git remote get-url origin` and use `bb-api` (from the `bitbucket` skill) on
  Bitbucket. `babysit-pr` adds `scripts/bb-pr-wait`, a Bitbucket watcher that
  also waits for approvals and a base branch that moved.
- `sol-loop` also triggers on "GPT loop" and "review loop", loops until Sol
  approves instead of a fixed round budget, and runs before every PR or push
  when the user's instructions require it.
- `full-stop` also triggers on "half send".
- Required approvals and repo post-merge steps are part of `full-send`.

Install by symlink, so `git pull` updates them in place:

```bash
mkdir -p ~/.claude/skills ~/.agents/skills
for s in babysit-pr file-pr full-send full-stop leaving-pr-comments modernize sol-loop takeover; do
  ln -sfn "$PWD/skills/$s" ~/.claude/skills/$s
  ln -sfn "$PWD/skills/$s" ~/.agents/skills/$s
done
```

Remove an earlier copied install of these skills first, or `ln` puts the link
inside the old folder. `council` is kept but not installed: it needs three
model providers.

## Skills

| Skill | Say | What it does |
|---|---|---|
| `full-send` | "full send" | Takes a change to a merged PR with nobody watching: proves it, reviews it, files it, babysits it, merges it. |
| `full-stop` | "full stop", "half send" | Same as `full-send`, but stops when the PR is ready for you to merge. |
| `council` | "council" | Gets review from three models from different providers, and loops until they agree. |
| `sol-loop` | "sol loop", "GPT loop" | Reviews a change with GPT Sol in a loop until both agents agree. |
| `file-pr` | "file a PR" | Files a short PR that leads with the problem, not an inventory of changes. |
| `takeover` | "take over" | Finishes someone else's PR, branch, or agent thread, and keeps their credit. |
| `babysit-pr` | "babysit" | Watches a PR through CI and review bots, and fixes the real findings. |
| `modernize` | "modernize" | Rebases an old PR and decides if it should still exist. |
| `leaving-pr-comments` | (automatic) | Formats comments that an agent posts on your behalf. |

Some skills call others. Install the ones they need too:

- `full-send` uses `sol-loop`, `file-pr`, and `babysit-pr`.
- `full-stop` uses `full-send`.
- `takeover` uses `modernize`, `file-pr`, `babysit-pr`, and `leaving-pr-comments`.
- `file-pr`, `babysit-pr`, and `modernize` use `leaving-pr-comments`.

## Install

```bash
git clone https://github.com/t3dotgg/tstack
cp -R tstack/skills/* ~/.claude/skills/   # Claude Code
cp -R tstack/skills/* ~/.codex/skills/    # Codex
```

## Requirements

- An authenticated [GitHub CLI](https://cli.github.com) (`gh`).
- `python3` for `babysit-pr`'s `pr-wait` script.
- `council` and `sol-loop` need subagents on other providers' models. T3 Code
  does this with `delegate_task`. Otherwise you need a harness that can run
  those models.

## Make them yours

These are starting points. Edit them. Put personal settings, like which models
sit on your council, in your `CLAUDE.md` or `AGENTS.md`, so you can update the
skills without losing them.

## License

[MIT](LICENSE)
