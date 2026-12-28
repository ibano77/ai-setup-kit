---
name: dis
description: "Use when the user types /dis or /DIS (optionally with a target and count): package the last exchanges of this conversation and, after a yes, hand them to the right channel, or to a cloud agent or partner, as one file in its mailbox."
---
# /dis: hand this conversation to the channel it belongs to (kit v3, 28 Dec 2026)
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

Use it when what was just discussed belongs to another channel (another chat or project). It passes on the know-how with no retyping.

## Syntax
- `/dis`: Claude proposes the target. Scope: the last 10 exchanges plus the /dis message.
- `/dis <TARGET>`: a target from the channel table. `/dis <TARGET> <N>`: the last N exchanges.
- `/dis ?`: list the targets, one line each, then ask. Writes nothing.
- `note: <text>`: an instruction for the receiving channel.

## Known targets
Read `{{POSTOFFICE}}/_KIT/channels.md`: one row per channel, with its mailbox and its cloud route. `/kit-setup` writes that file; re-run it to add a channel. No file, or an unknown or unclear target: say so and ask once, with options. Never guess the destination of private material.

## Procedure
1. **Scope:** the last N exchanges plus the /dis message. Keep the user's words and Claude's replies as written, except for step 3; trim tool noise.
2. **Check the destination (read only).** Local target: `{{POSTOFFICE}}/<TARGET>/` must exist. If it is missing, or holds a `000_READ ME - THIS FOLDER HAS MOVED.*` file, do not file there: say so and ask for the right one. A new, empty folder is fine.
3. **Mask before anything is written or shown as a block.** Never copy into the packet, not even inside a quote:
   - passwords, one-time codes, keys, tokens, card or bank numbers: write `[secret removed: <what it was>]` and tell the user to change it;
   - people's names, home or e-mail addresses, phone numbers: write the role code, or `[person 1]`, `[address]`;
   - lists of personal or sensitive files: describe the structure, leave the file names out;
   - long text already saved elsewhere: name the file instead.
   Mark each gap where it happens, so the packet is honest about what it left out.
4. **Prepare the packet, in the chat only:** `<YYYYMMDD-HHMM>_<FROM>-to-<TARGET>_DIS-<slug>.md` with:
   - line 1, the header: `from: <CHANNEL> · to: <TARGET> · sent: <ISO {{TIMEZONE}}> · type: DIS · priority: P2 · privacy: public-safe|private · status: NEW · reply-to: <CHANNEL>`;
   - N exchanges · the user's note;
   - BRIEF (5 to 10 lines): what was discussed, decisions (✅), open items (☐), ideas (💡), what to do first;
   - TRANSCRIPT: the exchanges in order, masked;
   - last line: "Read this packet, confirm what you take over, list your top 3 next actions, and log it in your own notes."
5. **Show, then ask. Nothing is written before the answer.** Show the target, N, the full path, what was masked (kind and count, never the value) and the BRIEF as a block to paste, ending with `DONE` + `REPORT → <source chat>`. Then ONE picker (AskUserQuestion):
   - (1a) *File it in `{{POSTOFFICE}}/<TARGET>/IN/`* (recommended). For the cloud agent or a partner the path is the BRIDGE folder in the channel table: **leave the TRANSCRIPT out and show the whole file as it will be written**; add exchanges only if the user asks, and show them too. Name who can read that folder. This option appears only if the packet is `privacy: public-safe`: nothing about clients, patients or other people, not even under a code, and nothing from a private channel. In doubt it is `private`.
   - (1b) *File nothing: I'll paste the block myself.*
   - (1c) *Change something first.*
6. **After 1a:** write the one file, plus one line in `{{POSTOFFICE}}/000_ACTIVITY_LOG.txt`, plus a pointer in the source channel's log `{{POSTOFFICE}}/<SOURCE>/000_ACTIVITY_LOG.txt` (in the hub chat: {{HUB_NOTES}}): "→ /dis to <TARGET>: <one-line gist> · packet <path>". Append, never overwrite.
7. **Confirm** in one short message: target, N, a link to the packet, "type `/inbox` in <TARGET> to pick it up". Nothing more.

## Rules
- Never send messages in other chats for the user. A packet in a mailbox waits there until /inbox reads it. A BRIDGE folder can be read by others.
- Private targets, and packets from a private channel (PRIVATE_CHANNELS above): a local mailbox only. Never a cloud folder, the cloud agent, a partner, Claude memory, shared project docs or notifications.
- A pasted-back block in the source chat is an echo, not a new request: do not file a second packet.
- Material for more than one target: propose a split ("/dis A 1-4, /dis B 5-10") and ask.
- Short and ready to decide: options to click, not walls of text.
