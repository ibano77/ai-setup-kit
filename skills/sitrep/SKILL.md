---
name: sitrep
description: "Use when the user types /sitrep (optionally 'all', a channel name or a window like 7d): read-only picture of where work stands, for this channel or, from the main chat or the cloud agent, for all channels: open decisions, items waiting on the user, scheduled tasks that failed, messages not read yet. Not for machine health (/check) or processing messages (/inbox)."
---
# /sitrep: where do things stand? (kit v3, 28 Dec 2026)
> Kit rules: this skill runs under the kit core rules (the text pasted in the Quick start, or at `/kit-setup`). If they are not in this chat, say so, point the user to the Quick start, step 3, and act at L1 (ask first) until they are.
## Setup values (filled by /kit-setup; edit here only)
`none` = the user has none of these: skip that place or option. The privacy rules below always stay in force.
- USER_CODE: {{USER_CODE}}            # your role code, e.g. AB
- PARTNER_CODES: {{PARTNER_CODES}}    # other people's Claude you swap files with; <PARTNER_CODE> below = one of these
- PARTNER_SHARED_DRIVE: {{PARTNER_SHARED_DRIVE}}  # cloud folder shared with partners
- CLOUD_AGENT: {{CLOUD_AGENT}}        # name of your cloud-only Claude agent
- TIMEZONE: {{TIMEZONE}}
- PROJECTS_ROOT: {{PROJECTS_ROOT}}    # the one folder granted to Claude
- POSTOFFICE: {{POSTOFFICE}}          # local message folder, inside PROJECTS_ROOT
- BRIDGE: {{BRIDGE}}                  # message folder in your cloud drive
- HUB_CHANNEL: {{HUB_CHANNEL}}        # the chat that runs the weekly review
- HUB_NOTES: {{HUB_NOTES}}            # the hub's notes file
- QA_CHANNEL: {{QA_CHANNEL}}          # your open-questions chat
- PRIVATE_CHANNELS: {{PRIVATE_CHANNELS}}  # codes; never copied to the cloud
- MACHINES: {{MACHINES}}              # name = macOS user, e.g. desk = alice
- CHANNELS: read `{{POSTOFFICE}}/_KIT/channels.md` (one row per channel, written by /kit-setup). If it has one channel, that is this chat's channel. If it cannot be read, say so and ask; never guess a channel.
Read-only, except one log line on scheduled runs. Moves nothing, sends nothing.

## Syntax
- `/sitrep`: this channel.
- `/sitrep all`: every channel (default in the hub chat, {{HUB_CHANNEL}}, and in the cloud agent).
- `/sitrep <CHANNEL>`: one channel, named as in the channel table.
- `/sitrep 7d` or `24h`: only items touched or due in that window. They combine: `/sitrep all 24h`.

## Sources (in this order; skip what you cannot reach and say so in one line)
1. The channel's log: `{{POSTOFFICE}}/<CHANNEL>/000_ACTIVITY_LOG.txt`; in the hub also {{HUB_NOTES}}.
2. Hub notes ({{HUB_NOTES}}: list of channels, machines, reviews), when this chat can read them; otherwise say "hub notes not visible here".
3. Scheduled tasks: list_triggers, read-only. Keep: enabled, last_run.status, next_run_at, suspension_reason, bound_device. For `all`, the cloud agent's routines too.
4. Messages: `{{POSTOFFICE}}/<CHANNEL>/IN` and, if there is a cloud folder, `{{BRIDGE}}/TO-{{USER_CODE}}`. Read only line 1 of each file (`head -n 1`), for `status:`; never the body. Count NEW and the age of the oldest. Processing them is /inbox.
5. Pending drafts: files named `*-v1a.md` or newer in the channel's drafts folder whose row in its backlog is not "reviewed" or "published". No backlog: leave this row out.

## Output
Nothing open: one line, "nothing is waiting for you here", plus any source you could not reach. Say it only if the channel's log was read. No empty table. Otherwise:
- Header: "<n> need you · <n> over 48 h · <n> tasks failing · <n> messages NEW".
- Table | Item | Channel | Waiting on | Age | Next |, in this order: items waiting on the user for over 24 h (oldest first) · open decisions (code + one-line ask) · tasks with last_run FAILED or a suspension_reason · pending drafts · NEW messages (count + oldest). At most 12 rows; then "+<n> more: /sitrep <CHANNEL> for detail".
- ONE AskUserQuestion: the top 3 decisions as options (1a)(1b)(1c) + "Something else". Never codes for the user to type.

## Privacy
- Private channels (PRIVATE_CHANNELS above): code and age only, never content, and only when the user typed the command in a local chat.
- In the cloud agent, and on any scheduled run: leave private channels out entirely, not even a count.

## Rules
- Never change a task, file or doc. If something looks wrong (a task that failed 3 runs, a chat on the wrong Mac), say so and offer the fix as an option that hands over to /inbox, /relink or the owning chat.
- Scheduled form: a cloud agent's morning routine runs `/sitrep all 24h` and posts only when there is a row.
- One log line in the channel's log on scheduled runs only, never when the user typed it.
