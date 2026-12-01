---
name: directory-submission-pack
description: >-
  Use before submitting, listing or updating any bot, app or plugin on a public
  directory or marketplace, to route each item to the directories that fit and
  check its listing copy before anything goes public.
---
# Directory submission pack

Run this before anything goes on a public listing. Nothing is submitted until every check passes or the owner waives one in their own words.

## 1. Route each item
Build a table with one row per item: name, type (bot, app or plugin), repo URL and destination(s).
- Route each item to the directories that fit (for example grok-bot.directory for bots and apps, the x.ai plugin form and the Cursor plugin directory for plugins).
- If an item fits more than one type, list it under each destination that applies.
- Before adding a new entry, check whether the item is already listed. If it is, update the existing entry.

## 2. Copy checks (for every item)
- The copy doesn't name a single AI agent or vendor (for example "Copilot" or "Claude") unless the item really is specific to it. Search the title, description, README and screenshots.
- The licence is shown and matches the repo's LICENSE file.
- The GitHub repo link is present, public and resolves (no 404).
- There are no internal names, hostnames, private repo names, customer names, secrets, or anything on the owner's do-not-publish list.
- Links, the install command and screenshots all work.

## 3. Tracking checklist
- Keep one tick-box checklist per batch in the owner's tracker (for example Notion, Linear or a spreadsheet). Check that it exists before creating it, and tell the owner if you create it.
- Each row records: item, type, destination(s), repo link, licence, copy-check pass, submitted at, and listing URL once it's live.
- Hand the owner the checklist without being asked.

## 4. Pace submissions
- Space submissions out: at most 3 every 5 minutes on any one destination or GitHub-backed form, with longer gaps if you get rate-limited. If you get throttled, back off and resume. Don't retry in a burst.
- Log each submission as you make it.

## 5. Close out
- Confirm each listing is live, or record its pending state, and add the listing URLs to the checklist.
- Report what's live, what's pending and anything that failed, in a single message.
- If you said you'd merge or fix something as part of the submission, follow the say-it-then-do-it skill.

## Grok Build execution

Use this skill in xAI Grok Build (`grok`). Read repository `AGENTS.md` first. Use connected tools when available; do not invent tool names.
