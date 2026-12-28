---
name: merge
description: "Use when the user types /merge followed by a target channel: move this whole chat into that channel (one masked state-transfer file in its POSTOFFICE mailbox) so the source chat can be archived."
---
# /merge: retire this chat into another channel (kit v3, 28 Dec 2026)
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

Claude has no merge of its own. A chat may be able to search past chats, but it does not reliably see all of another one. So /merge runs FROM INSIDE THE CHAT BEING RETIRED, which holds its own history. Typed in the destination chat: tell the user to run it in the source chat.

## Syntax
- `/merge <TARGET>`: a target from the channel table.
- `/merge ?`: list the targets, then ask. Writes nothing.
- `note: <text>`: an instruction for the receiving channel.

## Known targets
Read `{{POSTOFFICE}}/_KIT/channels.md`: one row per channel, with its mailbox and its cloud route. `/kit-setup` writes that file; re-run it to add a channel. No file, or an unknown or unclear target: say so and ask once, with options. Never guess the destination of private material.

## Procedure
1. **Scope:** the whole conversation, summarised where long. If early parts of the chat are no longer visible to you, say so in the packet.
2. **Check the destination (read only).** Local target: `{{POSTOFFICE}}/<TARGET>/` must exist. If it is missing, or holds a `000_READ ME - THIS FOLDER HAS MOVED.*` file, do not file there: say so and ask for the right one. A new, empty folder is fine.
3. **Mask before anything is written or shown as a block.** Never copy into the packet, not even inside a quote:
   - passwords, one-time codes, keys, tokens, card or bank numbers: write `[secret removed: <what it was>]` and tell the user to change it;
   - people's names, home or e-mail addresses, phone numbers: write the role code, or `[person 1]`, `[address]`;
   - lists of personal or sensitive files: describe the structure, leave the file names out;
   - long text already saved elsewhere: name the file instead.
   Mark each gap where it happens, so the packet is honest about what it left out.
4. **Packet** `<YYYYMMDD-HHMM>_<SOURCE>-to-<TARGET>_MERGE-<slug>.md`: line 1 is the header (from · to · sent {{TIMEZONE}} · type MERGE · priority P2 · privacy · status NEW · reply-to), then:
   - purpose of the source chat (1 line) and its final status;
   - decisions taken (✅) and decisions still open;
   - open to-dos with owner (role code) and due date;
   - files this chat produced: paths only;
   - scheduled tasks this chat created (list_triggers, match by name or prompt): name, schedule, id. Tasks never move between projects; if one belongs in the target, propose re-creating it there and switching the old one off, each on the user's yes. **Say in that question that a task Claude creates starts in Auto and acts without asking**; the user sets it to Manual (Scheduled › the task › Edit) before its first run, and until then it is NOT READY;
   - ideas (💡) and items that belong elsewhere;
   - TRANSCRIPT appendix: the user's messages as written, Claude's condensed, both masked as in step 3;
   - last line: "Read this packet, confirm what you take over, list your top 3 next actions, log it. When the user says yes in /inbox, this file moves to DONE with 'MERGE received'."
5. **Deliver:**
   - Local target: write the one file to `{{POSTOFFICE}}/<TARGET>/IN/` and one line to `{{POSTOFFICE}}/000_ACTIVITY_LOG.txt`.
   - The cloud agent or a partner: no local mailbox. File it in the BRIDGE folder of the channel table only if the packet is `privacy: public-safe` (nothing about clients, patients or other people, not even under a code, and nothing from a private channel; in doubt it is `private`). **Leave the TRANSCRIPT out, show the whole file as it will be written**, and wait for a yes that names that folder and who can read it. Otherwise give the block to paste and file nothing.
   - In both cases show what was masked (kind and count, never the value) and a block to paste in the target chat: BRIEF + packet path + "type `/inbox`".
6. **Retire checklist** (the user's clicks; never do them yourself):
   ☐ the target chat confirms receipt (file in DONE, "MERGE received" logged);
   ☐ rename the source chat `MERGED → TARGET YYYY-MM-DD`;
   ☐ archive the source chat (its "…" menu; not checked on screen). Delete later only if the user wants.
7. **Log** a pointer in the source channel's log `{{POSTOFFICE}}/<SOURCE>/000_ACTIVITY_LOG.txt` (in the hub chat: {{HUB_NOTES}}) and propose the line for the hub's notes: "merge → TARGET (done date)".
8. **Confirm** in one short message: source → target, a link to the packet, tasks affected, the checklist.

## Rules
- Never post in other chats for the user. Never archive, rename or delete a chat or a scheduled task: those clicks are the user's (core rule 1.3). Switching a task off needs the user's explicit yes.
- Private channels (PRIVATE_CHANNELS above) and other private content: the local mailbox only. Never a cloud folder, memory, shared docs or notifications.
- Only the last few exchanges to hand over? Use /dis.
- Short and ready to decide, with option codes (1a)(1b).
