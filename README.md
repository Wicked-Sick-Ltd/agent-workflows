# agent-workflows

Grok Build skills for fan-out engineering, an adversarial review council, a claim fact-check, and two generic agent skills. Five skills in total.

- [`/ultracode`](skills/ultracode/SKILL.md): turns one large task (a migration, a codebase-wide audit or bug sweep, a multi-repo change) into a planned workflow. It scopes and splits the work into slices that don't overlap, runs read-only reader workers, then one writer per slice, then independent verification. It's a deliberate exception to "one agent per repo", so slices own exclusive file sets. Same-repository slices still land as one pull request.
- [`/ultrareview`](skills/ultrareview/SKILL.md): an adversarial review of a PR, a set of PRs or a whole codebase. Five independent reviewers (correctness, security, tests, operability, devil's advocate) write findings with evidence, a defender tries to refute the serious ones, and a judge keeps only the findings that survive and gives a verdict of ship, ship after fixes or don't ship. Read-only by default.
- [`/directory-submission-pack`](skills/directory-submission-pack/SKILL.md): run before submitting, listing or updating a bot, app or plugin on a public directory. Route each item to the directories that fit, and check the listing copy before anything goes public.
- [`/say-it-then-do-it`](skills/say-it-then-do-it/SKILL.md): when you tell the owner, or a channel or chat, you'll do something, record the commitment and close it as done and shown, or handed back with a reason.
- [`/red-team-review`](skills/red-team-review/SKILL.md): prove a claim or plan wrong before it ships. A prosecutor and a defender run as separate agents, a judge marks each statement HOLDS, FAILS or UNPROVEN, then a pre-mortem ranks what would break. The reviewer never wrote the thing and never fixes it.

`ultracode`, `ultrareview` and `red-team-review` run each worker as an isolated agent (a cloud agent or sub-agent if your setup has one), or as fresh-context passes. On a single machine, use a `git worktree` per slice or role.

Those skills keep your existing permissions and merge rules. Fanning out never widens permissions, and your repository's normal PR and merge process still applies. `directory-submission-pack` and `say-it-then-do-it` are instruction-only and don't widen those rules either.

Instructions only. This plugin doesn't install bots or grant them access.

## Requirements

Grok Build. Optional: cloud or sub-agents. On a single machine, git worktrees cover the parallel skills.

## Install on Grok

Add this repository as a marketplace, then install the plugin:

```sh
grok plugin marketplace add Wicked-Sick-Ltd/agent-workflows
grok plugin install agent-workflows --trust
```

From a local checkout:

```sh
grok plugin install /path/to/agent-workflows --trust
```

Install enables the plugin. Start a new session if it is already open, then
run `grok inspect` and confirm `ultracode`, `ultrareview`,
`directory-submission-pack`, `say-it-then-do-it` and `red-team-review` are
loaded from `plugin:agent-workflows`. If the plugin is installed but not
loaded, run `grok plugin enable agent-workflows`. If another plugin already
owns a short name, Grok lists these as `/agent-workflows:ultracode`,
`/agent-workflows:ultrareview`, `/agent-workflows:directory-submission-pack`,
`/agent-workflows:say-it-then-do-it` and `/agent-workflows:red-team-review`.

This repository registers the plugin in `.claude-plugin/marketplace.json`.
Grok reads that catalogue.

Host manifests for Cursor (`.cursor-plugin/plugin.json`), Codex (`.codex-plugin/plugin.json`) and Copilot (`.github/plugin/plugin.json` and `.plugin/plugin.json`) sit next to the Claude manifest. Each one points `skills` at `./skills/`.

## Licence

MIT. See [LICENSE](LICENSE).

## Credits

Built by Craig Fletcher at Wicked Sick Ltd (https://wickedsick.com) with the Grok Bot fleet.

## Glossary

Glossary entries for these skills will be linked here once they are live.
