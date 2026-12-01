---
name: say-it-then-do-it
description: >-
  Use whenever you tell the owner, or a channel or chat, you will do something
  (merge once CI is green, fix, post, follow up, check back), so that every
  commitment is either done, or handed back with a reason, and never left for
  the owner to pick up.
---
# Say it, then do it

A promise to the owner is a task. It ends in exactly one of two ways: **done, and shown** or **can't, and here's why**. Never leave it silently.

## When you make a commitment
1. Write it down straight away in your task queue or ledger: what you'll do, the trigger (such as "CI green" or "after the deploy"), who it's for, and where you said it.
2. If the trigger is in the future, set up a way to come back to it: a watch, reminder or scheduled follow-up. A promise without a follow-up mechanism doesn't count.
3. Only promise what you're allowed to do. Check what you're permitted to do first. If the action needs the owner's own go, say "I'll get it ready for you to merge", not "I'll merge it".

## When the trigger fires
- Do the action, check that it worked (for a merge, the commit is on the default branch; for a post, the URL is live), and report it in one line with the link.
- If you can't do it (blocked, missing permissions, failing checks, a policy hold), tell the owner within the same cycle. Say what blocked you, what you tried and the one thing that would unblock it. Don't leave it for them to discover.

## Before you end any turn or scheduled run
- Scan your open commitments. For each one whose trigger has fired: do it now, or report the blocker.
- If the owner or someone else has already done it, mark it closed and note who did it. Don't redo it or claim it.

## Never
- Say "I will" without recording it and setting up a follow-up.
- Let a commitment pass its trigger without acting or reporting.
- Report "done" before you've checked it.

## Grok Build execution

Use this skill in xAI Grok Build (`grok`). Read repository `AGENTS.md` first. Use connected tools when available; do not invent tool names.
