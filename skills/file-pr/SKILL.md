---
name: file-pr
description: File a concise pull request. Use when the user asks to file, open, or create a PR.
---

# File PR

Check whether a PR for this branch already exists, and that the diff against the
base branch (usually `origin/main`) matches the goal. When the user's instructions
require a review loop before a PR, get its approval first.

Find the forge with `git remote get-url origin`.

- **GitHub:** use `pull_request_create` in T3 Code, otherwise `gh pr create`. In a
  fork always use `gh pr create --repo <owner>/<repo>`, because
  `pull_request_create` cannot name a repo and could open the PR upstream.
- **Bitbucket:** use `bb-api POST .../pullrequests` with `close_source_branch: true`,
  which T3 Code cannot set. Find an existing PR with
  `pullrequests?q=source.branch.name="<branch>"`.

In T3 Code, link a PR you created without `pull_request_create` with
`link_pull_request`.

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

End the description with the attribution line the user's instructions or harness
specify, otherwise `Created with <model> in <harness>.` Use the model name the
harness reports, include subagent models that wrote code, and never guess one.

Check the title, description, quotes and attachments for secrets and private
details.

Open a real PR, not a draft, so review bots and pipelines run. If `gh pr create`
hits the GraphQL rate limit, use
`gh api repos/<owner>/<repo>/pulls -f title=... -f head=... -f base=... -F body=@<file>`.

Then move the Jira ticket if the user's instructions say so, and continue with
`babysit-pr` if the user asked for it. Post a follow-up comment only when it serves
the request, using `leaving-pr-comments`.
