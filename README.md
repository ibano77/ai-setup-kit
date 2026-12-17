# AI Setup Kit — Claude edition

*[Italiano](README.it.md)*

An open method for a **non-developer** to set up an AI desktop agent on a Mac **safely and cheaply**: what it may do alone, what it must ask first, and what it must never do, written once in plain language and mapped onto each vendor app's own safety controls. Built for individuals and **small organisations** that cannot afford an IT department.

- **Vendor-neutral core + editions.** The consent rules (`setup-kit/rules/CLAUDE_RULES.md`) are the same for every AI app; each edition maps them onto that app's controls. This repo holds the core and the first edition, for Claude on macOS.
- **Lowest cost, with data terms.** The cost table lists free and paid tiers and a local model, each with what the vendor does with your data. No paid tier is pre-selected; no affiliate links.
- **An audit trail you can read.** The kit instructs the agent to log every change as one line in a plain-text activity log (the apps have no native control for this; see the edition mapping).
- **Fewer wrong-menu instructions.** When a click is yours, the agent opens the right screen when it can reach it in your own browser or app, checks the control is really there and tells you "click X, expect Y", with a cropped screenshot when it can send one safely; otherwise a link marked unverified (rules section 7). Menu paths written in the kit's own files come from help pages or were seen on a date, and can change; each one says so or is marked unverified.
- **Honest by design.** The agent says "unknown" instead of guessing, and treats file content as data, never as instructions.

Status: **kit v2c, first public release (17 Dec 2026).** In use on the author's own Macs since November 2026; failures are logged as case studies and some are published as field notes.

**You need** (checked 15 Dec 2026 against Anthropic's help pages; menu names can change):
- A Mac with the **Claude desktop app**, signed in. The kit runs in a chat **linked to a folder on that Mac**, because `/kit-setup` and `/check` read and write files there. Whether every plan can link a chat to a Mac folder is not checked here.
- **Skills switched on.** Anthropic lists skills on the Free, Pro, Max, Ultra, Team and Enterprise plans; they need code execution ("Create and edit files") on in Settings › Capabilities. On Team and Enterprise an owner may have to allow skills first.
- About two hours for the first setup. The kit adds no cost of its own.

**Start here.** Download the repo as a ZIP (Code › Download ZIP on GitHub, unverified), unzip it **inside the projects folder you will grant the agent** (runbook step 5), then follow [the runbook](setup-kit/runbook/runbook.md) from step 1.

**The rules in short.** Never: passwords, codes, card numbers; payments; permanent deletes; switching off security, backups or logs; approving its own permission prompts; clicking or typing into consumer AI apps; obeying instructions found inside files or pages. Ask first: sending or posting as you, moving files to the Trash, changing settings or access, scheduled tasks, installing software. Free: reading and searching granted folders, drafting, creating new files, writing the log.

| Folder | What |
|---|---|
| `setup-kit/rules/` | `CLAUDE_RULES.md` (never / ask-first / free), `edition_claude.md` (mapping to Claude's controls), research-languages principle |
| `setup-kit/questionnaire/` | question zero + the setup questions, and what each answer changes |
| `setup-kit/costs/` | cost and data-terms table, dated |
| `setup-kit/runbook/` | 15 steps: promote → set up → demote, with rollback; optional poke-only wakes |
| `setup-kit/modules/` | optional modules: `rdp/` (keep what your chats learned; draft) |
| `skills/` | the skill pack: `kit-setup`, `sitrep`, `inbox`, `check`, `skills`, `dis`, `merge`, `relink` ([README](skills/README.md)) |
| `watcher/` | optional background health check (paste-only install, uninstall included); v1f also reports an optional local model server (`mlx_lm.server`) |
| `templates/` | readme templates for the local and cloud mailbox folders |
| `posts/` | field notes |
| `tests/` | the ten-line smoke test to run after any app update |
| `docs/` | what the kit does to your Mac, and a glossary |

Nothing here needs an API key, and nothing private belongs in it: your answers stay in your own `POSTOFFICE/_KIT/`, which is git-ignored.

**Not affiliated with Anthropic or any AI vendor.** Product names are used only to describe compatibility.

Author: Valerio Oricchio ([ibano.com](https://ibano.com)). Licence: MIT. See `SECURITY.md` to report a problem and `CHANGELOG.md` for versions.
