---
name: sitrep
description: Use when the user types /sitrep (optionally "all", a channel name or a window like 7d): read-only snapshot of where work stands — open GO items, items waiting on the user, failing or suspended scheduled tasks, inbox counts — for this channel or, from {{HUB_CHANNEL}}/{{CLOUD_AGENT}} main, all channels. Not for machine health (/check) or processing messages (/inbox).
---
# /sitrep — where do things stand? (kit v1c, 2026-11-14; renamed from /status — a built-in command on the desktop app)
> Kit rules: this skill runs under the kit core rules (pasted once at `/kit-setup`). If they are not in this chat, say so, point the user to `/kit-setup`, and act at L1 (ask first) until they are.
## Setup values (filled by /kit-setup — edit here only)
- USER_CODE: {{USER_CODE}}            # your role code, e.g. AB
- PARTNER_CODES: {{PARTNER_CODES}}    # other people's Claude you exchange files with, e.g. XY (none is fine); <PARTNER_CODE> below = one of these
- PARTNER_SHARED_DRIVE: {{PARTNER_SHARED_DRIVE}}  # cloud folder shared with partners (none is fine)
- CLOUD_AGENT: {{CLOUD_AGENT}}        # name of your cloud-only Claude agent/app (none is fine)
- TIMEZONE: {{TIMEZONE}}
- PROJECTS_ROOT: {{PROJECTS_ROOT}}    # e.g. ~/Documents/00 - CLAUDE PROJECTS (must be inside a folder granted to Claude)
- POSTOFFICE: {{POSTOFFICE}}          # local channel-mail folder name, default POSTOFFICE
- BRIDGE: {{BRIDGE}}                  # cloud channel-mail folder (path inside your cloud drive), default BRIDGE
- HUB_CHANNEL: {{HUB_CHANNEL}}        # the chat that runs the weekly review
- HUB_NOTES: {{HUB_NOTES}}            # the hub's notes doc or file (or "none" → {{POSTOFFICE}}/_KIT/notes.md)
- QA_CHANNEL: {{QA_CHANNEL}}          # your open-talk / Q&A chat
- PRIVATE_CHANNELS: {{PRIVATE_CHANNELS}}  # local-only channels, codes
- MACHINES: {{MACHINES}}              # name = macOS user, e.g. desk = alice, laptop = alice2
- CHANNELS: see the Known targets table in /dis (one row per channel, filled by /kit-setup)
Read-only except one log line on scheduled runs. Moves nothing, sends nothing.

## Syntax
- `/sitrep` — this channel.
- `/sitrep all` — every channel (default in {{HUB_CHANNEL}} and {{CLOUD_AGENT}} main).
- `/sitrep <CHANNEL>` — one named channel (names as in the /dis table).
- `/sitrep 7d` / `24h` — only items touched or due within the window. Filters combine: `/sitrep all 24h`.

## Sources (read in this order; skip any unreachable one and say so in one line)
1. Channel notes: the channel's notes doc (hub: {{HUB_NOTES}}) or its 000_ACTIVITY_LOG.txt.
2. Hub notes ({{HUB_NOTES}}: channel index, devices, consolidation notes) when readable from this chat; elsewhere say "hub notes not visible here" and use source 1.
3. Scheduled tasks: list_triggers, read-only. Keep: enabled, last_run.status, next_run_at, suspension_reason, bound_device. For `all`, {{CLOUD_AGENT}} routines too .
4. Inbox counts: {{POSTOFFICE}}/<CHANNEL>/IN, `<channel folder>/00 INBOX/`, BRIDGE TO-<channel>. Read file headers only (first 8 lines) to get `status:`; never the body. Count NEW and the oldest age. Processing is /inbox.
5. Pending drafts = files named *-v1a.md or newer in the channel's drafts folder/doc whose row in its backlog is not "reviewed"/"published"; if the channel has no backlog, omit the row.

## Output
Header: "<n> need you · <n> over 48 h · <n> tasks failing · <n> inbox NEW".
Table | Item | Channel | Waiting on | Age | Next | — rows in this order: items waiting on {{USER_CODE}} > 24 h (oldest first) · open GO menus (code + one-line ask) · tasks with last_run FAILED or a suspension_reason · pending drafts · inbox NEW (count + oldest). Cap 12 rows; then "+<n> more — /sitrep <CHANNEL> for detail".
Then ONE AskUserQuestion: the top 3 decisions as options (1a)(1b)(1c) + "Something else". Never typed GO codes.

## Privacy
- 🔒 channels ({{PRIVATE_CHANNELS}}): title code and age only, never content, when typed by {{USER_CODE}} in a local chat.
- On {{CLOUD_AGENT}} or any scheduled run: omit private channels entirely, not even a count.

## Rules
- Never change a task, file or doc. If something looks wrong (a task failing 3 runs, a chat on the wrong Mac), say so and offer the fix as a picker option that hands to /inbox, /linkmove or a GO in the owning chat.
- Scheduled form: {{CLOUD_AGENT}} morning routine = `/sitrep all 24h`, posting only when a row exists.
- Log one line to the channel's activity log only on scheduled runs, never when {{USER_CODE}} typed it.
