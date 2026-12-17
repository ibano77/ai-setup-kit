---
name: relink
description: Use when the user types /relink (alias /linkmove), with or without a Mac name, or asks to move a chat/task to the Mac they are using now: inventory blockers, park their texts, the user deletes them in the app (the skill never deletes), relink, propose new folder grants.
---

# /relink — move this chat and its tasks to the Mac you are using now (kit v2a, 2026-11-14; was /linkmove TARGET — the target is always the machine you are sitting at, because "Link to this computer" exists only in the app running there)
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
Usage: `/relink` (alias `/linkmove`), typed in the chat on the Mac you are sitting at; that Mac is the target. Machine names come from MACHINES (and the hub devices doc, if you keep one).
Why: a chat stays pinned to its first computer while any reminder/scheduled task made from it is bound there (tracked as an open Claude Code issue on GitHub as of Nov 2026). Disabling did not unblock it on 2026-11-14; deleting did. Old folder grants that point to deleted or missing paths come back as "ghost" folders; this skill clears them.

## Steps
1. **Where am I.** get_device_info: current Mac, connectedFolders. If already on TARGET, say so and go to step 7 only.
2. **Inventory.** (a) Blockers: list_triggers (page through all, include disabled); keep tasks of this chat (persistent_session_id = this session) or bound to the current Mac and created here; ALSO list any task whose prompt references a blocker's id (it will misfire once the blocker is deleted). (b) Folders: classify every connectedFolder as LIVE (device_list_dir works), GHOST (path missing/deleted/renamed), or MAC-ONLY (external volume, path only on this Mac). Show both tables.
3. **Save first.** Write each blocker's full prompt + due date and the folder table under "Parked items" in {{HUB_NOTES}} (devices section) if writable from here, else in `{{POSTOFFICE}}/_KIT/devices.md`.
4. **The user deletes the blockers** (core rule 1.3: Claude never deletes permanently). Show the list, where each text is saved, and that deletion in the app is permanent; the user deletes them in the app's scheduled-task list, then says done. Without it, stop.
5. **Sever.** Tell {{USER_CODE}} the folder grants of the old Mac stop applying when the chat relinks; GHOST and MAC-ONLY folders are not carried over. If the app keeps a folder list in the task's Context panel, ask {{USER_CODE}} to remove the GHOST entries there (one line each, exact path).
6. **Relink ({{USER_CODE}}'s one click).** On TARGET: open this chat › laptop icon at the top › "Link to this computer" (path unverified; read the live screen per rules section 7 when you can reach it). Then get_device_info; if it still shows the old Mac, say so plainly, check for remaining blockers (step 2a) and stop.
7. **Suggest new re-links.** Map each LIVE folder to TARGET by name: swap the home path (/Users/<old user> → /Users/<new user>); iCloud Documents folders keep their relative path; drop GHOST and MAC-ONLY. Check each candidate exists with device_list_dir's skeleton listing. Present the proposed list as a multi-select AskUserQuestion (recommended = only the folders this chat actually used; leave the rest unticked), then ONE device_request_folder_access with the chosen set and a one-line reason. Verify each with device_list_dir.
8. **Re-create reminders.** For each parked item still needed: needs the old Mac's files → keep parked, note it for a chat linked to that Mac; else propose re-creating it as a clickable GO.
9. **Log + report.** Update {{HUB_NOTES}} (devices section) or {{POSTOFFICE}}/_KIT/devices.md (chat → Mac, date, folders granted, ghosts removed, items parked). One-line report, then DONE.

## Rules
- Never open or list the contents of the private-tier folders listed in PRIVATE_CHANNELS (private tier); granting the folder is fine.
- Never delete without the step-4 GO; never assume the link worked without the step-6 check.
- All choices as clickable options (1a)(1b), recommended first.