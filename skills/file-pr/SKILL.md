---
name: file-pr
description: File a concise pull request. Use when the user asks to file, open, or create a PR.
---

# File PR

Before filing, check whether a PR for this branch already exists. Review the
diff locally against the base branch (usually `origin/main`) to make sure its
contents match the goal. When the user's instructions require a review loop
before a PR, run the `review-loop` skill first and file only after approval.

Find the forge with `git remote get-url origin`.

- **GitHub:** in T3 Code create the PR with `pull_request_create`, which also
  links it to the thread. Outside T3 Code use `gh pr create`. In a fork, always
  use `gh pr create --repo <owner>/<repo>` with the repo the user means, then
  `link_pull_request` in T3 Code: `pull_request_create` cannot name a repo and
  could open the PR upstream.
- **Bitbucket:** use `bb-api` (see the `bitbucket` skill), because T3 Code cannot
  set `close_source_branch`. Look up an existing PR with
  `pullrequests?q=source.branch.name="<branch>"`, and create one with
  `bb-api POST .../pullrequests` and `close_source_branch: true`. In T3 Code,
  then link it with `link_pull_request`.

PR titles usually become commit messages, so follow the repository's title
conventions. Look at recently merged PRs and Git history for examples. Prefer a
concise, human-readable title that explains why the change matters:

BAD

> ❌ perf(server): negotiate permessage-deflate on the websocket

GOOD

> ✅ perf(server): cut websocket frame size by 70%+ with gzipping

Open the description with a simple explanation of the problem based on the
user's original prompt, then briefly explain the solution. Do not lead with an
implementation inventory:

BAD

> ❌ Removed implicit workspace carry-over from every "new thread" entry point (cmd+n / cmd+shift+o, sidebar v1/v2 buttons, command palette). New threads inherit only the project from context; branch, worktree, and env mode always come from the configured defaults. Deleted buildContextualThreadOptions, startNewThreadInProjectFromContext, and the v1 sidebar's seed-context machinery.

GOOD

> ✅ My "new worktree" default was ignored when starting new threads on existing worktrees. Super unintuitive. Now your preferences always apply.

End the description with the attribution line the user's instructions or
harness specify. Otherwise use the public model name and harness that made the
changes, for example `Created with <model> in <harness>.` Include subagent
models that wrote part of the change. Use the model name the harness reports.
If model identity is unavailable, name the harness without guessing a model.

Before submission, check the title, description, quotes, and attachments for
secrets and private details.

Open a real PR rather than a draft so review bots run (Bitbucket pipeline
reviewers usually skip drafts too). If `gh pr create` fails
because the GraphQL rate limit is used up, open it through REST with
`gh api repos/<owner>/<repo>/pulls -f title=... -f head=... -f base=... -F body=@<file>`. If the user also asked
to babysit it, continue with the `babysit-pr` skill.

If the user's instructions move a tracker ticket when a PR is filed, do it
right after filing.

Do not post a follow-up PR comment unless it serves the user's request. When a
comment is needed, use the `leaving-pr-comments` skill.
