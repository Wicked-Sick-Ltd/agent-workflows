---
name: ultrareview
description: >-
  Use when the owner types "ultrareview" or asks for an adversarial review, a
  review council, or a red-team review of a PR, a set of PRs, or a whole
  codebase. Runs one read-only isolated reviewer per council role. A judge
  keeps only findings that survive a rebuttal. Read-only unless the owner asks
  for fixes.
---
# ultrareview: adversarial review council

Companion to `ultracode`. Instead of one reviewer, a council of independent reviewers with different roles attacks the change, and a judge keeps only findings that survive a rebuttal. Default is read-only: it reports, it doesn't fix or merge.

In Grok Build, invoke `/ultrareview`. If another plugin already owns that short name, Grok lists it as `/agent-workflows:ultrareview`.

## Trigger and scope
- `ultrareview: <PR url | PR list | repo[@ref] | path>`, or `/ultrareview` with that target.
- PR mode: the diff plus enough surrounding code to judge it.
- Codebase mode: split the repo into areas (by package, service or route group); each reviewer role covers each area, or areas are assigned in parallel batches.
- Default council size 5 (one per role below). For codebase mode, up to 8 workers in parallel, 16 max; warn the owner about cost above 8.

## How to spawn reviewers
Each reviewer, the defender and the judge is a separate isolated agent or fresh-context pass. One worker per role. Don't duplicate a review already in progress.

- Isolated cloud agents need no worktree. Record each worker's id.
- On a shared machine, add a detached worktree per reviewer so a local branch is not checked out in more than one worktree: `git worktree add --detach ../review-<run-id>-<role> <ref>`. `<run-id>` is unique to this review. Record each path in the run file. When the review ends, `git worktree remove` only those recorded paths.
- Reviewers never push, comment on the PR, or resolve threads during the review.

## Council roles (each writes findings independently)
1. **Correctness:** logic errors, edge cases, off-by-ones, race conditions, error handling, and whether the change actually does what the PR says.
2. **Security:** auth and authz, injection, secrets, SSRF, deserialisation, PII exposure, dependency risk, and unsafe defaults. Map findings to CWE where possible.
3. **Tests:** do the tests exercise the change and would they fail without it? What cases are missing? Flag tests that only assert mocks.
4. **Operability and blast radius:** migrations, rollback, config and env changes, performance, observability, and what breaks in production if this is wrong.
5. **Devil's advocate:** argues the change shouldn't land as is: wrong approach, scope creep, simpler alternative, or a hidden behaviour change.
Optional roles as needed: API contract and compatibility, accessibility and UX, data and privacy (GDPR), cost.

Each finding needs: file and line, severity (blocker, major, minor or nit), evidence (a code quote or a reproduction), why it matters, and a suggested fix. No evidence means no finding.

## Rebuttal round
- Send every blocker and major to one defender, which tries to disprove it with evidence from the code, tests or docs.
- A finding survives if the defender can't refute it with evidence.

## Judge
- One judge (not a reviewer or the defender) dedupes, applies the rebuttals and outputs the verdict: **ship**, **ship after fixes** (list them) or **don't ship** (why).
- Rank the surviving findings by severity, with confidence (high, medium or low).

## Output
- Summary verdict in 3-5 lines plus the ranked findings table (severity, area, file:line, one-line issue, fix).
- Killed findings get a short appendix line each (what was claimed and why it was refuted), so the owner can see the council worked.
- In PR mode, post the result as one review comment on the PR only if the owner asks. Otherwise return it in chat.
- If the owner wants fixes, hand the surviving findings to `ultracode` Stage 2 (one writer per area) or to the PR's existing agent. Never let a council reviewer fix its own finding.

## Guardrails
- Read-only by default: no pushes, merges, thread resolution or deploys.
- Never put secrets, user identifiers or PII in findings. Reference them by location only.
- Same holds as everything else: held repos and PRs can be reviewed but not changed. Fanning reviewers out never widens holds or merge rules.

## Grok Build execution

Use this skill in xAI Grok Build (`grok`). Read repository `AGENTS.md` first. Use connected tools when available; do not invent tool names.
