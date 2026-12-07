---
name: red-team-review
description: >-
  Use before shipping a claim, public copy, pricing, legal or investor
  statement, launch, cutover or big merge, before any public reply that
  describes one of our published skills or processes, or when the owner asks for
  an adversarial review, devil's advocate, fact-check or pre-mortem.
---
# Red-team review: adversarial fact-check + pre-mortem

Goal: prove a claim or plan wrong before the world does. The reviewer never wrote the thing under review and never fixes it.

## 1. Frame (2 minutes)
- Write the claim(s) or plan as numbered, testable statements. Vague claims get rewritten until they can be checked, or flagged as unfalsifiable.
- Note the stakes: who sees it, what breaks if it's wrong, and whether it's reversible.

## 2. Adversarial debate (two independent agents or passes)
- **Prosecutor:** assume each statement is FALSE. Build the strongest case: counter-evidence, edge cases, stale data, wrong assumptions, misread sources, overpromising wording.
- **Defender:** assume it is TRUE and gather primary evidence (code, live behaviour, official docs, first-party data). Opinion and the author's own earlier docs don't count as proof.
- Run them separately so neither anchors on the other. Use agents that didn't author the work.
- **Judge:** for each statement, give one verdict:
  - HOLDS: primary evidence supports it and the prosecutor's best point is answered.
  - FAILS: there's counter-evidence. Give the correction.
  - UNPROVEN: no primary evidence either way. Soften it, remove it, or get the evidence.

## How to spawn the prosecutor and the defender
In Grok Build, invoke `/red-team-review`. If another plugin already owns that short name, Grok lists it as `/agent-workflows:red-team-review`.

The prosecutor and the defender are separate workers, launched together, so neither sees the other's output. Each is a separate isolated agent (cloud agent, sub-agent or fresh session). Don't start a review someone else already has running. One worker per role. The judge is a third worker, started only after both have finished. It did not author the work and it did not play prosecutor or defender.

- If separate agents are unavailable, run the prosecutor and the defender as two passes in fresh contexts that cannot see each other, then judge. Use this when you do not have cloud or sub-agents.
- Isolated cloud agents need no worktree. Record each worker's id. Do not pass one role's output into the other's brief.
- On a shared machine, when the evidence is a git checkout, add a detached worktree per role so they never share a working directory: `git worktree add --detach ../red-team-<run-id>-<role> <ref>`. `<run-id>` is unique to this review and `<role>` is `prosecutor`, `defender` or `judge`. Record each path in the run file. When the review ends, `git worktree remove` only those recorded paths.
- Workers do not fix the thing under review. They do not push, comment on a pull request, or resolve threads during the review.

## 3. Pre-mortem
- Assume it's 30 days later and this went badly wrong. List the 5-10 most plausible failure stories (technical, factual, legal, brand, customer, cost).
- Rank them by likelihood times impact. For the top 3, give a fix now, a guard or monitor that would catch it early, and a rollback.

## 4. Report (short)
- A verdict table: statement, verdict, evidence link, fix.
- The top pre-mortem risks, each with its guard.
- An overall result: SHIP, SHIP WITH FIXES or HOLD.
- Nothing ships on HOLD. FAILS items go back to the author, not to the reviewer.
- That overall result is a recommendation to the author. This skill reports and does not merge, push or deploy. It does not change hold or approval rules. Your normal PR and merge process still governs how it lands.

## 5. Round cap and human escalation
- Round 1 is the single debate in section 2: prosecutor and defender run once and the judge rules. Don't re-run the debate to argue a verdict.
- FAILS and UNPROVEN items go back to the author. When the author has fixed them, run one re-review (round 2) of only the changed statements, with the same judge rules.
- If anything still FAILS or is UNPROVEN after round 2, stop. A human decides: the owner, or whoever owns that claim or plan. Send them the verdict table and both rounds' evidence.
- Never run a round 3. Extra rounds mostly turn up nitpicks.

## 6. Public replies about our own skills and processes
Added 7 Dec 2026 (owner approved) after a public reply described a round cap the published skill didn't have yet.
- Before a public post or reply describes how one of our published skills, processes or products works, open the current published version (the repo copy if the skill is published from a repo) and check each claim in the reply against it.
- Every claim must be in the published text as it stands now, not in a plan, a local draft or what we intend to add.
- If a claim isn't there yet, either update and publish the skill first and then send the reply, or cut the claim from the reply.
- Note the skill version or commit you checked against in the draft's notes.
- This is a light check, not a full debate: no prosecutor or defender is needed unless the reply also makes claims about money, legal matters, security or customers.

## Guardrails
- Cite sources for every verdict, and never invent evidence. Unknown means UNPROVEN.
- Reviewing doesn't widen permissions: the same hold and approval rules apply.
- Scale the effort to the stakes. A typo fix doesn't need a debate; public claims, money, legal, security and irreversible changes do.
- For code, pair this with ultrareview. For multi-slice work, run it as the verify stage of ultracode.

## Grok Build execution

Use this skill in xAI Grok Build (`grok`). Read repository `AGENTS.md` first. Use connected tools when available; do not invent tool names.
