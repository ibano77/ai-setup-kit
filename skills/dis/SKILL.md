---
name: "dis"
description: "Use when the user types /dis or /DIS (optionally with a target and count): package the recent conversation and hand it to the right project, chat channel or {{CLOUD_AGENT}} via INBOX/BRIDGE."
---

# /dis — Disseminate this conversation to its proper channel (kit v1b, 2026-11-14)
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

the user uses /dis when what was just discussed belongs to another channel (project or chat). Goal: an instant transfer of the know-how, with no retyping. This complements the hub sweep, which gathers everything slowly; /dis is the quick feed.

## Syntax
- `/dis`: Claude proposes the target. The default scope is the last 10 exchanges plus the /dis message itself.
- `/dis <TARGET>`: e.g. `/dis <CHANNEL>` using a Target code from the table below.
- `/dis <TARGET> <N>`: the last N exchanges instead of 10.
- `/dis ?`: list the known targets with one line each, then ask.
- Add `note: <text>` for an instruction to the receiving channel.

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
1. **Scope:** take the last N exchanges (default 10) plus the /dis message. Keep the user's words verbatim. Keep Claude's replies verbatim, trimming only tool noise.
2. **Verify the destination before writing.** List the target's local folder first. A folder is a **dead stub** — do not file in it — if it contains a `000_READ ME - THIS FOLDER HAS MOVED.*` file, or if it is empty of working subfolders. Ask the user for the current root instead of guessing, and report the stub so it can be deleted.
3. **Packet:** build `<YYYYMMDD-HHMM>_<FROM>-to-<TARGET>_DIS-<slug>.md` with:
   - line 1, the /inbox routing header: `from: <CHANNEL> · to: <TARGET> · sent: <ISO {{TIMEZONE}}> · type: DIS · priority: P2 · privacy: public-safe|private · status: NEW · reply-to: <CHANNEL>`;
   - header: N exchanges · the user's note · the path it was filed to;
   - BRIEF (5–10 lines): what was discussed, decisions (✅), open items (☐), ideas (💡), and what the receiving channel should do first;
   - TRANSCRIPT: the exchanges verbatim, in order;
   - a "For the receiving channel" line: "Read this packet, confirm what you take over, list your top 3 next actions, and log it in your own notes."
4. **Redact as you package.** A packet is a durable file, so never copy into it: API keys, tokens or passwords (name the secret and say rotate it, never reproduce the value); personal or sensitive file listings (summarise the structure, omit filenames); long text already stored elsewhere in the project (cite the source file instead of duplicating it). Note each omission inline so the packet is honest about what it left out.
5. **Deliver, every route available, in this order:**
   a. **Local, primary:** write the packet to `{{POSTOFFICE}}/<TARGET>/IN/` and one line to `{{POSTOFFICE}}/000_ACTIVITY_LOG.txt`; then a copy to `<target local folder>/00 INBOX/` (create if missing; append a line to its `000_ACTIVITY_LOG.txt` — append, never overwrite). Private targets ({{PRIVATE_CHANNELS}}) get the packet by these two routes ONLY. Targets with no local folder ({{CLOUD_AGENT}}, partners): skip a, use the BRIDGE route in d.
   b. **Claude-side doc:** if the current session can write to the target's project (same project), write it there. Otherwise skip; Claude cannot write into other projects.
   c. **Paste-ready block, always shown for review:** a compact version (the BRIEF plus a pointer to the full packet path) in a code block, ending with `DONE` + `REPORT → <source chat>`.
   d. **Then ONE picker (AskUserQuestion):** (1a) *Sent to INBOX — type `inbox` in <TARGET>* (recommended; Claude files the packet in the target's `00 INBOX/`, or in Drive BRIDGE for {{CLOUD_AGENT}}/<PARTNER_CODE>, and the destination picks it up with /inbox); (1b) *I'll copy-paste it myself*; (1c) *Both*; (1d) Something else. For {{CLOUD_AGENT}} and <PARTNER_CODE>, 1a is the only automatic route; the destination still needs a human or routine to run `inbox`.
6. **Log:** add a pointer line to the source channel's notes (in the {{HUB_CHANNEL}} channel: {{HUB_NOTES}}): "→ /dis to <TARGET>: <one-line gist> · packet <path>". {{HUB_CHANNEL}}'s next sweep checks that the target channel picked it up.
7. **Confirm** in one short message: the target, N, the packet path, and the paste block. Nothing more.

## Rules
- Never send messages in other chats on the user's behalf. Filing a packet in an INBOX/BRIDGE is not sending: it waits there until /inbox reads it.
- Private targets ({{PRIVATE_CHANNELS}}): local `00 INBOX` only, never Drive, never {{CLOUD_AGENT}} or <PARTNER_CODE>.
- Never move a PRIVATE_CHANNELS channel or other private content into Claude memory, shared project docs or notifications. It goes to the local INBOX only. General, non-private tooling findings from the same conversation may go to memory — say in the packet which parts went where.
- If the user pastes the paste-ready block back into the source chat, that is an echo, not a new request: the transfer is already filed. Do not re-run and create a duplicate packet.
- If the conversation contains material for more than one target, propose a split ("/dis A 1-4, /dis B 5-10") and ask.
- Style: short and decision-ready; clickable options over walls of text.