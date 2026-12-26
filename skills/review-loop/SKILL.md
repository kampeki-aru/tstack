---
name: review-loop
description: Run iterative code review. Use for "review loop", "GPT loop", "Claude loop", or a loop named after a model family such as "Astra loop", "Sol loop", "Opus loop", "Fable loop" or "Sonnet loop", and for required reviews before filing or updating a PR. Select the reviewer through tstack-orchestration.
---

# Review loop

A second model reviews your change until it approves, before or after a PR. Read
[tstack-orchestration](../tstack-orchestration/SKILL.md) to pick the reviewer, and
keep the same model and effort for all rounds.

- There is no round limit. Round 1 is full; later rounds check only changed code
  and open findings.
- A round with only nits is an approval. Declined nits, removed low-value tests,
  and comment, doc or format fixes need no new round.
- One reviewer at a time. It must not start subagents.
- Make the smallest fixes and push back on scope creep. If review fixes make the
  change meaningfully bigger, stop and ask the user.

## 1. Scope

Check `git status --short`. Keep unrelated changes out, and ask if they overlap.
After `git fetch origin`, the base is `git merge-base HEAD origin/<base branch>`,
or `HEAD` for uncommitted work only. For a PR, read its base and head with
`pull_request_read`, `gh pr view` or `bb-api`, and confirm that `HEAD` is the PR head
or only ahead by this change. Run the relevant checks first, and do not send code
this change breaks.

## 2. Start the reviewer

In T3 start a new `delegate_task` each round (`role: "review"`, `mode: "async"`), and
do not use `t3_thread_send` or a new top-level thread. Elsewhere use a native
subagent that supports the chosen model and effort. If nothing supports it,
report that instead of substituting.

Do not edit the reviewed files or poll while it runs. A timeout, error or missing
reply is not approval: cancel it and start that round again.

```
Review only. Do not edit, commit, push, comment on PRs, or start subagents.
Repo: <abs path> Base: <sha> Intent: <1-2 sentences> Out of scope: <scope>
Checks: <results; note missing or already failing ones>
See: git diff <base> [-- <paths>]; git status --short (read untracked files).
Read surrounding code. Find real bugs, broken callers, or mismatches with intent.
Skip style unless it hides a bug. Favor the smallest change. Flag code, guards or
low-value tests the intent does not need (say delete, trim or fold). Ask for a
test only if the repo's rules require it, or you name the realistic regression and
why existing checks miss it.
blocker = intent is broken. should = real bug callers will hit. nit = the rest,
including rare cases, other paths, small perf and extra compatibility.
Reply:
VERDICT: APPROVE or CHANGES
S1 [blocker|should|nit] <file>:<line> <issue>. Fix: <suggestion>
```

## 3. Answer findings

Check each finding and its severity yourself. A rare case, another path or a bare
"add a test" is a nit, whatever its label.

- **Agree:** make the smallest fix and prove it. Prefer deleting or narrowing code.
  Commit a new test only if it meets the bar in
  [full-send](../full-send/SKILL.md#proof).
- **Disagree:** answer with evidence (`file:line`, test or output).
- **Nit or out of scope:** decline in one line and list it as a follow-up.

Then run the checks again.

## 4. Next round

Run one only if a blocker or `should` is open, or behavior changed since the last
review. Send the original brief, what you fixed, disputed or declined with
evidence, and the diff since the last round. Ask it to check only open findings
and changed code, and to mark each old ID `resolved` or `still open: <reason>`.

If an item is still disputed after two replies, show both sides in 2-3 lines each
and let the user decide.

## 5. Finish

Approved means the reviewer replied APPROVE, or raised only nits, on the current
diff, apart from the small edits that need no new round. Your own fixes do not
count until the reviewer confirms them. Push only after that, and only if the user
asked. When you push to a PR, add above the
attribution line:

`Review loop: <N> rounds with <model>. Verdict: approved`

Report the rounds, model, diff size before and after, what changed, what you
declined and why, and whether you pushed.
