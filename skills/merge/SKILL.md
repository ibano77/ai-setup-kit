---
name: "merge"
description: "Use when the user types /merge followed by a target channel: move this whole chat into that channel (state transfer via {{POSTOFFICE}}) so the source chat can be archived."
---

# /merge — retire this chat into another channel (kit v1b, 2026-11-14)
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

Claude has no native merge, and one chat cannot reliably read another (Cowork pages show only the last turns). So /merge always runs FROM INSIDE THE SOURCE CHAT (the one being retired), which alone holds its full history. If the user types /merge in the destination chat, tell the user to run it in the source chat instead.

## Syntax
- `/merge TARGET` — e.g. `/merge <CHANNEL>` using a Target code from the table below.
- `/merge ?` — list targets, then ask.
- `note: text` — instruction for the receiving channel.

## Known targets (filled by /kit-setup; kept in {{POSTOFFICE}}/_KIT/channels.md by /kit-setup)
| Target | claude.ai project / chat (sidebar title) | Local folder under PROJECTS_ROOT | Cloud route |
|---|---|---|---|
| {{HUB_CHANNEL}} | hub | … | — |
| {{QA_CHANNEL}} | Q&A | … | — |
| {{CLOUD_AGENT}} | cloud agent (cannot see the Mac) | — | {{BRIDGE}}/TO-{{CLOUD_AGENT}} |
| <PARTNER_CODE> | partner's Claude | — | {{PARTNER_SHARED_DRIVE}}/BRIDGE/TO-<PARTNER_CODE> |
| <PRIVATE> 🔒 | private channel | … | none (local only) |
Unknown or ambiguous target: ask once with options. Never guess the destination of private material.

## Procedure
1. **Scope:** the whole conversation (summarised where long).
2. **Packet** `<YYYYMMDD-HHMM>_<SOURCE>-to-<TARGET>_MERGE-<slug>.md` with the {{POSTOFFICE}} header (from · to · sent {{TIMEZONE}} · type MERGE · priority P2 · privacy · status NEW · reply-to) and a STATE TRANSFER:
   - purpose of the source chat (1 line) and its final status;
   - decisions taken (✅, the user's words where short) and still-pending GO menus;
   - open to-dos with owner and due date;
   - files/paths this chat produced (local folders, project docs, artifacts) — paths only;
   - scheduled tasks this chat created (list_triggers, match by name/prompt): name, schedule, id. Tasks never move between projects; if one belongs in the target, propose re-creating it there and disabling the old one (the user's GO);
   - ideas 💡 and misdirected items;
   - TRANSCRIPT appendix: the user's messages verbatim, Claude's condensed;
   - closing line: "Read this packet, confirm what you take over, list your top 3 next actions, log it, move this file to DONE with 'MERGE received'."
3. **Deliver:**
   a. `{{POSTOFFICE}}/<TARGET>/IN/` + one line in `{{POSTOFFICE}}/000_ACTIVITY_LOG.txt`;
   b. copy to the target local folder's `00 INBOX/` (create if missing; log in that folder's `000_ACTIVITY_LOG.txt`). Private targets: these two routes only;
   c. paste-ready block for the target chat: BRIEF + packet path + `inbox — process {{POSTOFFICE}}/<TARGET>/IN per README`.
4. **Retire checklist** (the user's clicks; never do them yourself):
   ☐ target confirms receipt (MERGE file moved to DONE, "MERGE received" logged);
   ☐ rename the source chat `MERGED → TARGET YYYY-MM-DD`;
   ☐ archive the source chat ("…" → Archive, path unverified); delete later only if the user wants.
5. **Log** a pointer in the source channel's notes ({{HUB_CHANNEL}} channel: {{HUB_NOTES}}) and propose the {{HUB_CHANNEL}} index line "merge → TARGET (done date)".
6. **Confirm** in one short message: source → target, packet path, tasks affected, retire checklist.

## Rules
- Never post in other chats on the user's behalf; never archive, rename or delete a chat or scheduled task without the user's explicit GO.
- a PRIVATE_CHANNELS channel and other private content: {{POSTOFFICE}} + local INBOX only; never memory, shared docs or notifications.
- For a partial hand-off (last N exchanges) use /dis instead.
- Style: short, decision-ready, option codes (1a)(1b).