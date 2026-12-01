---
name: ultracode
description: >-
  Use when the owner types "ultracode" (or asks to fan out / run a workflow) on
  a large engineering task: migrations, codebase-wide audits or bug sweeps,
  multi-repo changes, or plans worth attacking from several angles. Runs it as a
  planned understand, change, verify workflow using parallel isolated workers
  instead of one agent turn by turn. Not for one-line fixes.
---
# ultracode: fan-out engineering workflow

One big ask becomes a planned workflow of parallel workers with dedicated skeptics and a verify stage. The lead agent plans, splits, briefs and reviews; the workers do the coding.

In Grok Build, invoke `/ultracode`. If another plugin already owns that short name, Grok lists it as `/agent-workflows:ultracode`.

## When
- Trigger: the owner writes `ultracode: <task>`, or "fan out", "run a workflow", "throw agents at it", or invokes `/ultracode`.
- Good fits: work too big for one context that splits cleanly (per repo, package, route group, file set); claims that deserve agents whose only job is to disagree; work where a missed step is expensive.
- Not for routine one-PR fixes. Say so and run it normally.
- Fanning out is a deliberate exception to one-agent-per-repo; state the split so agents never edit the same files.

## Stage 0: Scope (lead agent, a few minutes)
1. Restate the goal, success criteria and holds (no-merge repos, auth/payments/infra/PII, live-site rules) in 3-5 lines.
2. Check for duplicates first (open PRs, other agents already working on the same repo or branch). Don't start a worker for a slice someone is already on.
3. Pick the partition: by repo, then by directory or module inside a repo. Every slice gets an exclusive file set. Shared files (CI workflows, lockfiles, root config) go to exactly one slice or a final integration slice.
4. Cap: default up to 8 parallel workers (16 hard max). Estimate cost and tell the owner in one line before launching more than 8.

## How to spawn workers
Each parallel worker is an isolated agent (cloud agent, sub-agent or separate session, whatever your setup provides). One worker per slice.

- Cloud agents with their own VM and branch need no worktree. Record each worker's id in the run file.
- Shared machine (any checkout more than one worker uses): one `git worktree add ../<task-slug>-<run-id>-<slice> -b <task-slug>/<run-id>/<slice> <base>` per slice, so workers never share a working directory. `<run-id>` is unique to this run, so the path and branch do not collide with another run or with a branch already checked out. Record each slice's worktree path in the run file. When the run ends, `git worktree remove` only those recorded paths.
- Run heavy builds and tests on isolated or cloud workers, not on a shared machine.

## Stage 1: Understand (parallel readers, read-only)
- Launch read-only reader workers, one per slice: map the code, list the concrete changes needed, flag risks. No commits.
- Merge their reports into one change plan with a per-slice task list. If readers disagree on the approach, run one skeptic worker to compare and pick, with reasons.
- For audits or research, this stage is most of the job: add 1-2 skeptic workers whose only brief is to try to refute each finding. Keep only findings that survive.

## Stage 2: Change (parallel writers)
- One writer per slice, each with: its exclusive file set, the shared brief, the repo's contribution and PR rules, and no merge or deploy unless the owner allows it. The writer commits and pushes its slice branch. It does not open a pull request.
- Each slice uses branch `<task-slug>/<run-id>/<slice>` off the same base.
- Same repository: keep those slice branches, then merge them into one integration branch and open one ready (not draft) pull request from it. Automation opens at most one pull request per repository per run. A task that spans repositories gets one pull request in each repository. Wake-up rule on that pull request: act only on new failures or threads.
- If two slices must touch a shared file, sequence them: the integration slice goes last and brings the base in by merge (no force-push).

## Stage 3: Verify (independent)
- For large or risky changes, run `ultrareview` on the PRs instead of a single reviewer.
- For each PR, an independent reviewer that did not write it checks it: diff against the plan, tests actually exercise the change, no scope creep, and no secrets or PII.
- A final verify worker checks the combined result: each repository's pull request contains every slice for that repository, CI is green on that pull request, and the success criteria from Stage 0 are met with evidence.
- Anything that fails goes back to its slice's writer, never to a new worker.

## Stage 4: Report
- One short message: what was done, the PR list (linked), what's merged and what's held for the owner, and anything the skeptics killed or left open.
- In shared channels, post only merges, blocks and findings. No progress chatter.

## Guardrails
- Same permission and hold rules as any single agent; fanning out never widens them. Your normal PR and merge process still applies.
- Never two writers on overlapping files.
- Stop all workers in the workflow together if the owner says stop.
- Keep a run file (slices, worker ids, pull requests and status) in the workspace so the run can resume after a restart.

## Grok Build execution

Use this skill in xAI Grok Build (`grok`). Read repository `AGENTS.md` first. Use connected tools when available; do not invent tool names.
