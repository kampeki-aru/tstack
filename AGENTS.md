# tstack

This repository supplies skills to both Claude Code and Codex. See `README.md`
for installation, triggers and skill dependencies. The installed skill directories
can be links to this checkout, so local edits can affect both clients immediately.

- Edit the source in `skills/<name>/SKILL.md`. Keep model and effort choices in
  `skills/tstack-orchestration/SKILL.md` and refer to its roles from other skills.
- Keep `review-loop` for iterative review of the author's changes and
  `pr-council` for independent review of an existing PR. Keep the three PR
  council modes distinct from the separate `council` skill.
- When changing a trigger or dependency, check the calling skills, the skill's
  metadata and the README together. Keep machine-specific paths and personal
  preferences out of shared examples.

Run `python3 -B -m unittest discover -s tests -v` and `git diff --check`.
For watcher changes cover both GitHub and Bitbucket with offline fixtures.
