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
  Bitbucket. In T3 Code, `babysit-pr` uses the built-in PR watch on both
  forges. Elsewhere it uses `scripts/pr-wait` on GitHub and
  `scripts/bb-pr-wait` on Bitbucket, which are also the backup in T3 Code.
- [Tstack orchestration](skills/tstack-orchestration/SKILL.md) sets the review
  and worker defaults across projects. Edit its role table to change a model.
- `review-loop` runs before filing a PR or pushing changes to an open PR.
  "Review loop" uses the default reviewer (GPT for now), "GPT loop" and "Claude
  loop" use the model set for each in that table, and "Astra loop", "Sol loop",
  "Opus loop", "Fable loop" or "Sonnet loop" use the latest model of that family.
- The skills are shortened like upstream's, but keep the review step, required
  approvals, Bitbucket and Jira.
- `full-stop` also triggers on "half send".
- `catch-up` asks before it closes a PR and works on Bitbucket.
- Required approvals and repo post-merge steps are part of `full-send`.

## Install

Clone this fork and link the skills so a pull updates both clients. On Windows
use directory junctions in the same two locations under your home directory.
When upgrading, remove the old `sol-loop` links after verifying the new links.
Keep the checkout and unrelated personal settings intact.

```bash
git clone https://github.com/kampeki-aru/tstack.git
cd tstack
mkdir -p ~/.claude/skills ~/.agents/skills
for s in babysit-pr catch-up file-pr full-send full-stop leaving-pr-comments modernize pr-council review-loop takeover tstack-orchestration; do
  ln -sfn "$PWD/skills/$s" ~/.claude/skills/$s
  ln -sfn "$PWD/skills/$s" ~/.agents/skills/$s
done
```

Remove an earlier copied install of these skills first, or `ln` puts the link
inside the old folder. `council` is kept but not installed: it needs three
model providers.

Keep personal rules in `~/.codex/AGENTS.md`, and make `~/.claude/CLAUDE.md` a single
line, `@~/.codex/AGENTS.md`, so Claude Code reads the same file. Direct the agent
there to read `tstack-orchestration` before choosing a model or starting a
review. Keep role settings in that skill only.

## Skills

| Skill | Say | What it does |
|---|---|---|
| `full-send` | "full send" | Takes a change to a merged PR with nobody watching: proves it, reviews it, files it, babysits it, merges it. |
| `full-stop` | "full stop", "half send" | Same as `full-send`, but stops when the PR is ready for you to merge. |
| `council` | "council" | Gets review from three models from different providers, and loops until they agree. |
| [`pr-council`](skills/pr-council/SKILL.md) | "PR council" | Combines two independent reviews of an existing PR and posts verified findings. See approval options below. |
| `tstack-orchestration` | automatic | Selects reviewers and workers, including browser, computer-use and 3D agents. |
| `review-loop` | "review loop", "GPT loop", "Claude loop", "Astra loop", ... | Reviews and rechecks changes until approved. |
| `file-pr` | "file a PR" | Files a short PR that leads with the problem, not an inventory of changes. |
| `takeover` | "take over" | Finishes someone else's PR, branch, or agent thread, and keeps their credit. |
| `babysit-pr` | "babysit" | Watches a PR through CI and review bots, and fixes the real findings. |
| `modernize` | "modernize" | Rebases an old PR and decides if it should still exist. |
| `catch-up` | "catch up", "catch me up" | Gets you back into an old thread: updates the branch and says where it stands, or asks to close work that is no longer needed and cleans up. |
| `leaving-pr-comments` | (automatic) | Writes comments in your voice without adding a model credit or signature. |

Some skills call others. Install the ones they need too:

- `review-loop` and `council` read `tstack-orchestration`.
- `pr-council` uses `tstack-orchestration`, `leaving-pr-comments`, and the access rules and watchers from `babysit-pr`.
- `file-pr` and `babysit-pr` use `review-loop`.
- `full-send` uses `review-loop`, `file-pr`, and `babysit-pr`.
- `full-stop` uses `full-send`.
- `takeover` uses `modernize`, `file-pr`, `babysit-pr`, and `leaving-pr-comments`.
- `catch-up` uses the access rules from `babysit-pr`.
- `file-pr`, `babysit-pr`, `modernize`, and `catch-up` use `leaving-pr-comments`.

## Reviewing someone else's PR

Give the PR URL with one of these phrases. Each uses the two-provider pair
from tstack-orchestration (currently Opus and Astra), checks the findings
and posts each issue once. The author handles fixes. No mode merges the PR.

| Request | If clear | If a high-priority issue or blocker remains |
|---|---|---|
| `PR council <url>` | Report only | Comment and stop |
| `PR council approve <url>` | Approve | Comment and stop |
| `PR council watch <url>` | Approve | Watch for updates, verify fixes and approve once clear |

Minor comments alone allow approval. To monitor without voting, say
`PR council watch but don't approve <url>`.

## Requirements

- An authenticated [GitHub CLI](https://cli.github.com) (`gh`).
- `python3` for `babysit-pr`'s `pr-wait` and `bb-pr-wait` scripts.
- `pr-council`, `council` and `review-loop` need access to their configured reviewers. T3 Code
  does this with `delegate_task`. Otherwise you need a harness that can run
  those models.

## License

[MIT](LICENSE)
